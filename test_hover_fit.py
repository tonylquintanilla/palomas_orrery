"""
test_hover_fit.py - A tall hover box ends on the screen, in a real browser.

WHAT IT CHECKS (L-608)

save_utils._inject_hover_fit adds a script to every page with a 3D scene,
which lifts a hover box whose bottom would be cut off. This writes four small
pages through save_utils._write_html, the function every orrery page goes
through, opens each in a hidden browser, puts the pointer on a point and
measures the box Plotly drew:

    a tall box on a low point              ends whole
    THE SAME PAGE WITH THE SCRIPT OUT      is cut off, or this check fails:
                                           the planted fault
    a box that fits                        stands where Plotly put it, the
                                           same with the script and without
    a box taller than the window           keeps its top on the screen

The script itself must name no web address, so that a page saved offline has
all of it.

It uses Chrome, Edge or Chromium, whichever is on this computer, and no
network: Plotly is written into each page, and the page reports to this
script over 127.0.0.1. WHERE THERE IS NO BROWSER, or none that answers, it
says DID NOT RUN and exits 2, which is not a pass.

The last line starts "HOVER FIT:", which the maintenance run quotes.

Run (VS Code Run button, or):
    python test_hover_fit.py

Role: devtool
Domain: dev_tools

Module created: December 23, 2026 with Anthropic's Claude Opus 5.6 (L-608).
"""
import http.server
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading

import plotly.graph_objs as go

import save_utils

WINDOW = (1200, 760)
SECONDS = 60            # for one browser to report on every page
PLACES = (r'Google\Chrome\Application\chrome.exe',
          r'Microsoft\Edge\Application\msedge.exe')
NAMES = ('google-chrome', 'google-chrome-stable', 'chromium',
         'chromium-browser', 'microsoft-edge', 'chrome', 'msedge')
MAC = ('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
       '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge')
# (page, lines in its box, the point's height in the scene, script in)
PAGES = (('tall', 32, -0.55, True), ('tall, script out', 32, -0.55, False),
         ('fits', 6, 0.0, True), ('fits, script out', 6, 0.0, False),
         ('too tall', 70, 0.0, True))

# Added to each page by this test alone: finds the point on the screen, puts
# the pointer there, and reports the box.
PROBE = """
<script>
(async function() {
  var wait = function(ms) { return new Promise(function(r) { setTimeout(r, ms); }); };
  var gd = document.querySelector('.plotly-graph-div'), said = null;
  for (var n = 0; n < 200 && !said; n++) {
    await wait(100);
    var full = gd._fullLayout, scene = full && full.scene && full.scene._scene;
    var gl = scene && scene.glplot, cam = gl && gl.cameraParams;
    if (!cam || !cam.view || !scene.dataScale) continue;
    var t = gd._fullData[0], s = scene.dataScale;
    var v = [t.x[0] * s[0], t.y[0] * s[1], t.z[0] * s[2], 1];
    [cam.model, cam.view, cam.projection].forEach(function(m) {
      v = [0, 1, 2, 3].map(function(i) {
        return m[i] * v[0] + m[4 + i] * v[1] + m[8 + i] * v[2] + m[12 + i] * v[3]; });
    });
    var r = scene.container.getBoundingClientRect();
    var x = r.left + (v[0] / v[3] + 1) / 2 * r.width;
    var y = r.top + (1 - v[1] / v[3]) / 2 * r.height;
    [x - 30, x].forEach(function(px) {
      ['mousemove', 'pointermove'].forEach(function(kind) {
        gl.canvas.dispatchEvent(new MouseEvent(kind, {clientX: px, clientY: y,
          bubbles: true, view: window}));
      });
    });
    await wait(250);
    var box = document.querySelector('g.hovertext');
    if (!box) continue;
    var b = box.getBoundingClientRect(), e = box.ownerSVGElement.getBoundingClientRect();
    said = {top: b.top, bottom: b.bottom, height: b.height, point: y,
            roof: Math.max(0, e.top), floor: Math.min(innerHeight, e.bottom)};
  }
  await fetch('/said/__PAGE__', {method: 'POST', body: JSON.stringify(said)});
  if (__NEXT__ !== null) location.href = __NEXT__;
})();
</script>
"""


def browser():
    for base in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA'):
        for place in PLACES:
            path = os.path.join(os.environ.get(base, ''), place)
            if os.environ.get(base) and os.path.isfile(path):
                return path
    for path in MAC:
        if os.path.isfile(path):
            return path
    for name in NAMES:
        if shutil.which(name):
            return shutil.which(name)
    return None


def write_pages(folder):
    real = save_utils._inject_hover_fit
    for i, (_name, lines, height, script) in enumerate(PAGES):
        fig = go.Figure(go.Scatter3d(
            x=[0], y=[height], z=[0], mode='markers', marker=dict(size=8),
            hoverinfo='text',
            text='<br>'.join('line %d of the box' % (n + 1)
                             for n in range(lines))))
        axis = dict(range=[-1, 1], autorange=False)
        fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), scene=dict(
            xaxis=axis, yaxis=axis, zaxis=axis, aspectmode='cube',
            camera=dict(eye=dict(x=0, y=0, z=1), up=dict(x=0, y=1, z=0),
                        projection=dict(type='orthographic'))))
        save_utils._inject_hover_fit = (real if script
                                        else lambda _fig, html: html)
        path = os.path.join(folder, '%d.html' % i)
        try:
            save_utils._write_html(fig, path, offline=True)
        finally:
            save_utils._inject_hover_fit = real
        with open(path, encoding='utf-8') as f:
            page = f.read()
        after = ("'/%d.html'" % (i + 1)) if i + 1 < len(PAGES) else 'null'
        probe = PROBE.replace('__PAGE__', str(i)).replace('__NEXT__', after)
        head, _body, tail = page.rpartition('</body>')
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(head + probe + '</body>' + tail)


def measure(program):
    """{page number: what it said}, from one hidden browser, page by page."""
    said, done = {}, threading.Event()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        pages = os.path.join(folder, 'pages')
        os.mkdir(pages)
        write_pages(pages)

        class Handler(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *a, **k):
                super().__init__(*a, directory=pages, **k)

            def do_POST(self):
                size = int(self.headers['Content-Length'])
                number = int(self.path.rsplit('/', 1)[1])
                said[number] = json.loads(self.rfile.read(size))
                self.send_response(204)
                self.end_headers()
                if number == len(PAGES) - 1:
                    done.set()

            def log_message(self, *a):
                pass

        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        running = subprocess.Popen(
            [program, '--headless=new', '--no-first-run',
             '--disable-extensions', '--use-angle=swiftshader',
             '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist',
             '--user-data-dir=' + os.path.join(folder, 'profile'),
             '--window-size=%d,%d' % WINDOW,
             'http://127.0.0.1:%d/0.html' % server.server_port],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            done.wait(SECONDS)
        finally:
            running.terminate()
            try:
                running.wait(10)
            except subprocess.TimeoutExpired:
                running.kill()
                running.wait(10)
            server.shutdown()
            server.server_close()
    return said


def main():
    fig = go.Figure(go.Scatter3d(x=[0], y=[0], z=[0]))
    script = save_utils._inject_hover_fit(fig, '</body>')
    problems = []
    if 'HOVER FIT' not in script:
        problems.append('a page with a 3D scene gets no script')
    if 'http' in script or "'//" in script or ' src=' in script:
        problems.append('the script names a web address')
    flat = go.Figure(go.Scatter(x=[0], y=[0]))
    if save_utils._inject_hover_fit(flat, '</body>') != '</body>':
        problems.append('a flat chart, with no 3D scene, is given the script')

    program = browser()
    if not program:
        print('HOVER FIT: DID NOT RUN -- no Chrome, Edge or Chromium on this '
              'computer; nothing was measured, and this is not a pass')
        return 2
    said = measure(program)
    silent = [PAGES[i][0] for i in range(len(PAGES)) if not said.get(i)]
    if silent:
        print('HOVER FIT: DID NOT RUN -- %s gave no box within %d seconds for: '
              '%s; this is not a pass'
              % (os.path.basename(program), SECONDS, ', '.join(silent)))
        return 2
    cut = {}
    for i, (name, lines, _h, _s) in enumerate(PAGES):
        s = said[i]
        cut[name] = s['bottom'] - s['floor']
        print('%-18s %2d lines, %4.0f px: point at %.0f, box %.0f to %.0f, the '
              'screen %.0f to %.0f, %s' % (
                  name, lines, s['height'], s['point'], s['top'], s['bottom'],
                  s['roof'], s['floor'],
                  '%.0f px cut off' % cut[name] if cut[name] > 0 else 'whole'))
    at = dict((PAGES[i][0], said[i]) for i in range(len(PAGES)))
    if cut['tall'] > 0:
        problems.append('the tall box is cut off, %.0f px' % cut['tall'])
    if cut['tall, script out'] <= 0:
        problems.append('planted fault not caught: with the script out the '
                        'tall box is whole, so this check proves nothing')
    if cut['fits'] > 0 or abs(at['fits']['top']
                              - at['fits, script out']['top']) > 0.1:
        problems.append('a box that fits was moved')
    if (at['too tall']['height'] <= at['too tall']['floor']
            - at['too tall']['roof']):
        problems.append('the box meant to be too tall is not')
    if at['too tall']['top'] < at['too tall']['roof']:
        problems.append('a box taller than the window lost its top')
    for p in problems:
        print('FAIL: %s' % p)
    if problems:
        print('HOVER FIT: FAIL -- %d problem(s)' % len(problems))
        return 1
    print('HOVER FIT: PASS -- %d pages measured in %s; the tall box whole, and '
          'cut off %.0f px with the script out; a box that fits not moved; one '
          'too tall keeps its top'
          % (len(PAGES), os.path.basename(program), cut['tall, script out']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
