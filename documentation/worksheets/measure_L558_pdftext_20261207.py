"""Text out of a PDF with Python's own zlib: each Flate stream's TJ and Tj
strings, in order. Rough, for reading figures; reads only argv[1], writes
only argv[2]."""
import re
import sys
import zlib

BS = bytes([92])
data = open(sys.argv[1], 'rb').read()
TOKEN = re.compile(rb'\[(.*?)\]\s*TJ|\(((?:\\.|[^\\)])*)\)\s*Tj|(T\*|Td|TD|ET)', re.S)
PIECE = re.compile(rb'\(((?:\\.|[^\\)])*)\)|(-?\d+\.?\d*)')
out = []
for m in re.finditer(rb'stream\r?\n', data):
    s = m.end()
    e = data.find(b'endstream', s)
    try:
        dec = zlib.decompress(data[s:e])
    except Exception:
        continue
    if b'TJ' not in dec and b'Tj' not in dec:
        continue
    parts = []
    for tm in TOKEN.finditer(dec):
        if tm.group(1) is not None:
            seg = b''
            for p in PIECE.finditer(tm.group(1)):
                if p.group(1) is not None:
                    seg += p.group(1)
                elif p.group(2) and float(p.group(2)) < -200:
                    seg += b' '
            parts.append(seg)
        elif tm.group(2) is not None:
            parts.append(tm.group(2))
        else:
            parts.append(b'\n')
    t = b''.join(parts)
    t = re.sub(rb'\\(\d{3})', lambda x: bytes([int(x.group(1), 8)]), t)
    t = t.replace(BS + b'(', b'(').replace(BS + b')', b')').replace(BS + BS, BS)
    out.append(t.decode('latin-1'))
text = '\n'.join(out)
open(sys.argv[2], 'w', encoding='utf-8').write(text)
print(len(out), 'streams', len(text), 'chars')
