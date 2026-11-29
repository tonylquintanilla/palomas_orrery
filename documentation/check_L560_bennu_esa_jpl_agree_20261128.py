"""check_L560_bennu_esa_jpl_agree_20261128.py -- do ESA's orbit and JPL's
agree for Bennu's distance from the Sun today? (L-560, a digit is earned)

Role: documentation check (not on any build path). Standard library only.
Run: python documentation/check_L560_bennu_esa_jpl_agree_20261128.py

Inputs, as read 2026-11-28, about 18:30 Chicago, through the web tool:
- ESA NEOCC, https://neo.ssa.esa.int/PSDB-portlet/download?file=101955.eq1
  (OEF2.0, ECLM J2000, equinoctial elements, epoch MJD 61200.0 TDT).
- JPL Horizons API, Bennu (JPL#118, {source: ORX_merged_DE424}), centre
  500@10 (the Sun's body centre), ecliptic of J2000:
  vectors at JD 2461200.5 TDB (au, au/day) and at the cache's minute
  JD 2461372.500694 TDB (km), the minute of the served distance.

Method: ESA's elements and JPL's state at the same epoch are each turned
into a two-body orbit around the Sun (Gaussian constant) and carried to
the cache's minute the same way; the DIFFERENCE of the two distances is
the answer. The planets, left out, move both orbits nearly alike, so
they change the difference far less than the difference itself (our
reasoning, not measured); they move each orbit by about 11,000 km,
which the script prints for JPL's.

Written November 2026 with Anthropic's Claude Opus 5.5.
"""
import math

AU_KM = 149597870.7          # IAU 2012 Resolution B2 (constants_new.KM_PER_AU)
GM = 0.01720209895 ** 2      # Gaussian constant squared, au^3/day^2
EPOCH = 2461200.5            # JD, ESA's MJD 61200.0
CACHE_MINUTE = 2461372.500694

ESA_EQU = (1.1259507302149667, 0.18934899141848965, 0.075055956417364567,
           0.001808347052741, 0.052665162746330, 140.828902365193)
JPL_R = (-1.060773470000052, 0.2973104222572990, 0.03525022137468389)
JPL_V = (-7.632470150069474e-03, -1.461429727418587e-02, -1.515935669674371e-03)
JPL_TODAY_KM = (6.599699138388247e6, -1.973029083446388e8, -2.086388492627521e7)


def equinoctial_to_kepler(a, h, k, p, q, lam_deg):
    e = math.hypot(h, k)
    lp = math.atan2(h, k)
    inc = 2 * math.atan(math.hypot(p, q))
    node = math.atan2(p, q)
    return a, e, inc, node, lp - node, math.radians(lam_deg) - lp


def solve_kepler(m, e):
    ea = m
    for _ in range(60):
        ea -= (ea - e * math.sin(ea) - m) / (1 - e * math.cos(ea))
    return ea


def kepler_position(el):
    a, e, inc, node, peri, m = el
    ea = solve_kepler(m, e)
    xo = a * (math.cos(ea) - e)
    yo = a * math.sqrt(1 - e * e) * math.sin(ea)
    co, so, cw, sw = math.cos(node), math.sin(node), math.cos(peri), math.sin(peri)
    ci, si = math.cos(inc), math.sin(inc)
    return ((co * cw - so * sw * ci) * xo + (-co * sw - so * cw * ci) * yo,
            (so * cw + co * sw * ci) * xo + (-so * sw + co * cw * ci) * yo,
            (sw * si) * xo + (cw * si) * yo)


def state_to_kepler(r, v):
    rn = math.sqrt(sum(x * x for x in r))
    v2 = sum(x * x for x in v)
    rv = sum(r[j] * v[j] for j in range(3))
    a = 1 / (2 / rn - v2 / GM)
    hv = (r[1] * v[2] - r[2] * v[1], r[2] * v[0] - r[0] * v[2],
          r[0] * v[1] - r[1] * v[0])
    hn = math.sqrt(sum(x * x for x in hv))
    ev = [((v2 - GM / rn) * r[j] - rv * v[j]) / GM for j in range(3)]
    e = math.sqrt(sum(x * x for x in ev))
    inc = math.acos(hv[2] / hn)
    node = math.atan2(hv[0], -hv[1])
    nv = (-hv[1], hv[0], 0.0)
    cross = (hv[1] * nv[2] - hv[2] * nv[1], hv[2] * nv[0] - hv[0] * nv[2],
             hv[0] * nv[1] - hv[1] * nv[0])
    peri = math.atan2(sum(x * y for x, y in zip(cross, ev)) / hn,
                      sum(x * y for x, y in zip(nv, ev)))
    ea = math.atan2(rv / math.sqrt(GM * a), 1 - rn / a)
    return a, e, inc, node, peri, ea - e * math.sin(ea)


def distance_after(el, days):
    a, e, _, _, _, m = el
    ea = solve_kepler(m + math.sqrt(GM / a ** 3) * days, e)
    return a * (1 - e * math.cos(ea))


def main():
    esa = equinoctial_to_kepler(*ESA_EQU)
    jpl = state_to_kepler(JPL_R, JPL_V)
    for name, el in (("ESA", esa), ("JPL", jpl)):
        print("%s at its epoch: a %.10f au, e %.10f, i %.6f, node %.6f, "
              "peri %.6f, M %.6f deg" % ((name, el[0], el[1]) + tuple(
                  math.degrees(x) % 360 for x in el[2:])))
    r_esa0 = math.sqrt(sum(x * x for x in kepler_position(esa)))
    r_jpl0 = math.sqrt(sum(x * x for x in JPL_R))
    d3 = math.sqrt(sum((x - y) ** 2 for x, y in zip(kepler_position(esa), JPL_R)))
    print("At JD %.1f: distance from the Sun, ESA minus JPL %.2f km; "
          "whole position %.1f km apart" % (EPOCH, (r_esa0 - r_jpl0) * AU_KM,
                                            d3 * AU_KM))
    days = CACHE_MINUTE - EPOCH
    r_esa = distance_after(esa, days) * AU_KM
    r_jpl = distance_after(jpl, days) * AU_KM
    served = math.sqrt(sum(x * x for x in JPL_TODAY_KM))
    print("Carried %.6f days to JD %.6f, both by two-body motion:" % (days, CACHE_MINUTE))
    print("  ESA %.1f km, JPL %.1f km: ESA minus JPL %.2f km" % (r_esa, r_jpl, r_esa - r_jpl))
    print("  JPL's full answer from Horizons at that minute: %.1f km" % served)
    print("  two-body JPL minus Horizons: %.1f km (the planets, left out)" % (r_jpl - served))
    print("The last session's 82,000 km: its carry-forward was to JD 2461372.959;"
          " ESA two-body there %.0f km" % (distance_after(esa, 2461372.959 - EPOCH) * AU_KM))


if __name__ == "__main__":
    main()
