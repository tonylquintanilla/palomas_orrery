"""check_L560_bennu_esa_distance_20261128.py

Role: check
Domain: provenance (L-560, a digit is earned)

Bennu's distance from the Sun today and how well it is known, worked out
from ESA's published orbit and covariance (the independent route Tony
accepted, Nov 28, 2026, 16:09), with the rough third route from JPL's
database beside it. Standard library only. Prints every input it uses.

Inputs, as read through the web tool on Nov 28, 2026 (not fetched here):
- ESA NEOCC, https://neo.ssa.esa.int/search-for-asteroids?tab=summary&des=101955
  orbit computed 2026-07-30 09:40 UTC, elements at epoch MJD 61200.0,
  1-sigma; the 7x7 "Covariance Matrix" (a, e, i, node, peri, M, A2) on
  the same page. Units as the page's own element table: a in au, angles
  in degrees, A2 in 1e-15 au/d^2 (sqrt of the diagonal reproduces the
  page's listed sigmas).
- JPL SBDB, https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=101955&cov=mat&full-prec=1
  orbit 118 (soln 2021-01-07, "See Farnocchia et al. 2021"), epoch
  JD 2455562.5, 1-sigma.
- Today's minute: the served cache's as_of_today for bennu,
  t = JD 2461372.500694444 (gallery 2f3e7725); the page's minute used
  here is JD 2461372.959, about 11 hours later; 172.5 days after ESA's
  epoch either way to the first decimal.

Method: two-body (Sun only) Kepler motion of (a, e, M); the distance from
the Sun r = a(1 - e cos E); its partial derivatives taken numerically;
sigma_r = sqrt(J C J^T) with ESA's a-e-M block (i, node, peri do not
change r). A2 (the Yarkovsky term) is left out: over 172 days its
uncertainty moves Bennu about a metre along the orbit. The planets are left out of the mapping.

Written November 28, 2026 with Anthropic's Claude Opus 5.5.
"""
import math

GAUSS_K = 0.01720209895          # Gaussian gravitational constant, rad/day (IAU)
AU_KM = 149597870.7              # IAU 2012 Resolution B2

T_TODAY = 2461372.959            # JD, the page's minute used for the reading


def kepler(a, e, m_deg, dt):
    """Distance from the Sun (au) and true anomaly (rad) dt days on."""
    n = GAUSS_K / a ** 1.5
    m = math.radians(m_deg) + n * dt
    big_e = m
    for _ in range(60):
        big_e -= (big_e - e * math.sin(big_e) - m) / (1 - e * math.cos(big_e))
    nu = 2 * math.atan2(math.sqrt(1 + e) * math.sin(big_e / 2),
                        math.sqrt(1 - e) * math.cos(big_e / 2))
    return a * (1 - e * math.cos(big_e)), nu


def partials(func, x, steps):
    out = []
    for i in range(len(x)):
        hi, lo = list(x), list(x)
        hi[i] += steps[i]
        lo[i] -= steps[i]
        out.append((func(hi) - func(lo)) / (2 * steps[i]))
    return out


def quad(j, c):
    return sum(j[i] * c[i][k] * j[k] for i in range(len(j)) for k in range(len(j)))


def esa_route():
    a, e, m = 1.125951, 0.203682, 72.45176
    epoch_jd = 2400000.5 + 61200.0
    cov = [[4.38261E-20, 2.37778E-18, -4.89847E-16],
           [2.37778E-18, 4.10778E-16, -5.46552E-14],
           [-4.89847E-16, -5.46552E-14, 8.66056E-12]]
    dt = T_TODAY - epoch_jd
    r, _ = kepler(a, e, m, dt)
    steps = [1e-8, 1e-8, 1e-6]
    jr = partials(lambda x: kepler(x[0], x[1], x[2], dt)[0], [a, e, m], steps)
    jn = partials(lambda x: kepler(x[0], x[1], x[2], dt)[1], [a, e, m], steps)
    s_r = math.sqrt(quad(jr, cov)) * AU_KM
    s_along = math.sqrt(quad(jn, cov)) * r * AU_KM
    print("ESA NEOCC, epoch MJD 61200.0 (JD %.1f), a %.6f au, e %.6f, M %.5f deg"
          % (epoch_jd, a, e, m))
    print("  sigma a %.4e au, sigma e %.4e, sigma M %.4e deg (sqrt of the diagonal)"
          % (math.sqrt(cov[0][0]), math.sqrt(cov[1][1]), math.sqrt(cov[2][2])))
    print("  carried %.1f days; two-body r %s km (from ESA's rounded elements)"
          % (dt, format(round(r * AU_KM), ",")))
    print("  distance from the Sun: 1-sigma %.1f km, 3-sigma %.1f km" % (s_r, 3 * s_r))
    print("  along the orbit:       1-sigma %.2f km, 3-sigma %.2f km"
          % (s_along, 3 * s_along))


def jpl_route():
    a, e, m = 1.126391025894812, 0.2037450762416414, 101.703952002457
    s_a, s_e, s_m = 1.9673E-10, 6.9748E-11, 4.2749E-8
    epoch_jd = 2455562.5
    dt = T_TODAY - epoch_jd
    r, _ = kepler(a, e, m, dt)
    n = GAUSS_K / a ** 1.5
    d_m = 1.5 * (s_a / a) * n * dt          # rad: growth of the mean-anomaly error
    along = (d_m + math.radians(s_m)) * r * AU_KM
    jr = partials(lambda x: kepler(x[0], x[1], x[2], dt)[0], [a, e, m],
                  [1e-8, 1e-8, 1e-6])
    upper_r = (abs(jr[0]) * s_a + abs(jr[1]) * s_e + abs(jr[2]) * s_m) * AU_KM
    print("JPL SBDB orbit 118, epoch JD %.1f, carried %.1f days (%.2f yr)"
          % (epoch_jd, dt, dt / 365.25))
    print("  sigma a %.4e au = %.1f m" % (s_a, s_a * AU_KM * 1000))
    print("  along the orbit, r x [(3/2)(sigma_a/a) n t + sigma_M0]:"
          " 1-sigma %.2f km, 3-sigma %.2f km" % (along, 3 * along))
    print("  distance from the Sun, |dr/da| sa + |dr/de| se + |dr/dM| sM:"
          " 1-sigma %.2f km, 3-sigma %.2f km" % (upper_r, 3 * upper_r))
    print("  two-body r %s km: 16 years without the planets, so these are"
          " order-of-magnitude figures" % format(round(r * AU_KM), ","))


if __name__ == "__main__":
    esa_route()
    jpl_route()
