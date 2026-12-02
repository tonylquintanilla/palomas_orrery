<!-- Doc-Kind: hand | Worksheet, Dec 2 2026: how fast the page's worked-out place of Metis slips from JPL's, measured hour by hour over 12 hours, for Tony's ruling on the slip a visitor may see (L-567, several element sets a day; L-558, the folds after Mars). The data as JPL returned it and the script that worked it. No code for the build. -->
# Measure: Metis's slip, hour by hour (L-567, L-558), December 2, 2026

Built on orrery 403c02c5df34fed8501f8314a061ac8f713fcb91 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 4483992a3404d1fb05327767e79004257d95d6b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-02, 09:48 and 10:40 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: DESIGN SESSION (talk-only), Claude Opus 5.5. Measured in the
session before it was told to Tony (Measure, Then Say).

## The answer

From the moment of the orbit the page follows, Metis's worked-out place
slips from JPL's place by (the worst over every starting hour):

    hours from the orbit's moment   slip, degrees of its orbit   km
     1                               0.09                          385
     2                               0.63                        1,774
     3                               1.74                        4,253
     4                               3.11                        7,223
     5                               4.30                        9,716
     6                               4.94                       11,060
     8                               5.14                       11,474
    12                               9.19                       20,660

With an orbit every 6 hours and the page using the nearest, no minute is
more than 3 hours from an orbit: worst 1.74 degrees, inside Tony's limit
of 2.4 (his ruling of 10:27). Every 8 hours reaches 3.11: over it.

## What was measured, and how

JPL's Horizons, asked through the web tool (the shell cannot reach JPL):
Metis (516) from Jupiter (500@599), state vectors, km and km/s, ecliptic
of J2000, every hour 2026-12-02 00:00 to 12:00 TDB. Header lines: Target
"Metis (516) {source: jup365_merged}", centre "Jupiter (599) {source:
jup365_merged}". The tool returned the rows as a table, not quoted.

From each of the 13 rows an orbit was worked out (position and velocity,
with Horizons' Keplerian GM for Metis, 1.2668653190287140E+08 km^3/s^2,
taken from `FINDING_L557_inner_moons_real_miss_20261202.md`), carried as
a fixed ellipse, as the page carries it, to every other row's time, and
compared with JPL's position there: the angle seen from Jupiter, and the
distance between the two places.

TWO CHECKS THAT NO DIGIT WAS ALTERED, AND THAT THIS IS THE PAGE'S WORKING.
- The orbit worked out from the 00:00 row: a 128,878.0 km, e 0.006296,
  period 0.298930 days, equal to every digit to the finding's figures,
  which equal Horizons' own elements for the date.
- Carried 12 hours by two formulas (Kepler's equation; a numerical
  two-body integration), the places agree to under a metre.

## Limits, by name

- Twelve hours of one day. The slip from every starting hour agreed to
  0.01 degrees, so the pattern did not depend on where in the orbit it
  started, on this day.
- Metis only. Adrastea, Amalthea, Thebe and Phobos were not measured;
  the build's Part 1 measures every body.
- The angle is seen from Jupiter's centre; the page's drawn ring is the
  same orbit, so the angle is the one a visitor sees around the ring.

## The data (JD TDB; x, y, z km; vx, vy, vz km/s)

2461376.500000000 -1.112723591246378E+05 -6.328677480185693E+04 -3.877129365155550E+03 1.562794653634380E+01 -2.739721419915842E+01 -7.533696941628758E-01
2461376.541666667 -2.109900329051327E+04 -1.261402488025804E+05 -4.817911467495665E+03 3.114059257077705E+01 -5.190674138631693E+00 2.658341349837430E-01
2461376.583333333 8.461903424284284E+04 -9.587319834531630E+04 -2.202497558887517E+03 2.367291561513790E+01 2.089367938147475E+01 1.090587063567681E+00
2461376.625000000 1.277413067025407E+05 5.283500944151485E+03 2.041109844907136E+03 -1.318479791255576E+00 3.155306481944709E+01 1.109556087720160E+00
2461376.666666667 7.633837914774921E+04 1.025352206293415E+05 4.774649611409332E+03 -2.532734221917306E+01 1.887189118475228E+01 3.078771795375967E-01
2461376.708333333 -3.151081427930313E+04 1.240146887968196E+05 3.979424563234912E+03 -3.059487337810269E+01 -7.723859301800385E+00 -7.198509273191283E-01
2461376.750000000 -1.161435399812347E+05 5.400464927972278E+04 2.480390988264917E+02 -1.330166326887416E+01 -2.857888445798347E+01 -1.215179331899520E+00
2461376.791666667 -1.152256732638879E+05 -5.579630155811508E+04 -3.666554874603109E+03 1.377865754207946E+01 -2.836866605497913E+01 -8.150881238079464E-01
2461376.833333333 -2.941996126348219E+04 -1.244740387196056E+05 -4.879475926536579E+03 3.072574969409604E+01 -7.241171566395741E+00 1.863814822102543E-01
2461376.875000000 7.806773522776083E+04 -1.012841327309889E+05 -2.491650863471048E+03 2.500699903119350E+01 1.927538291119844E+01 1.052084398422312E+00
2461376.916666667 1.278127858151572E+05 -3.217505898498699E+03 1.737803824547346E+03 7.802997083812250E-01 3.157030230467218E+01 1.140746388477940E+00
2461376.958333333 8.297677293581342E+04 9.723125239932413E+04 4.681463154002842E+03 -2.402183227201069E+01 2.051083816406920E+01 3.855715448947032E-01
2461377.000000000 -2.322358952919836E+04 1.258119763716086E+05 4.164493987340597E+03 -3.104361463350260E+01 -5.681105664571785E+00 -6.532534312030234E-01

## The script (run as: python3 script.py rows.txt)

```python
import numpy as np, sys
GM=1.2668653190287140E+08
R=np.loadtxt(sys.argv[1])
def elems(r,v):
    rn=np.linalg.norm(r); vn=np.linalg.norm(v)
    a=1/(2/rn - vn**2/GM)
    h=np.cross(r,v); ev=np.cross(v,h)/GM - r/rn
    return a,np.linalg.norm(ev)
def kepler_step(r0,v0,dt):
    # universal-variable-free: via elements (elliptic)
    rn=np.linalg.norm(r0); a,e=elems(r0,v0)
    h=np.cross(r0,v0); ev=np.cross(v0,h)/GM - r0/rn
    n=np.sqrt(GM/a**3)
    P=ev/np.linalg.norm(ev); Q=np.cross(h/np.linalg.norm(h),P)
    cosnu=np.dot(ev,r0)/(e*rn); sinnu=np.dot(np.cross(ev,r0),h)/(e*rn*np.linalg.norm(h))
    nu=np.arctan2(sinnu,cosnu)
    E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2))
    M=E-e*np.sin(E)+n*dt
    E=M
    for _ in range(50): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return a*(np.cos(E)-e)*P + a*np.sqrt(1-e*e)*np.sin(E)*Q
a,e=elems(R[0,1:4],R[0,4:7]); print("control: a %.1f km e %.6f period %.6f d"%(a,e,2*np.pi*np.sqrt(a**3/GM)/86400))
# second formula check: propagate full 12h with a different method (numerical 2-body RK4)
def rk(r,v,dt,steps=20000):
    h=dt/steps
    def f(y): rr=y[:3]; return np.concatenate([y[3:],-GM*rr/np.linalg.norm(rr)**3])
    y=np.concatenate([r,v])
    for _ in range(steps):
        k1=f(y);k2=f(y+h/2*k1);k3=f(y+h/2*k2);k4=f(y+h*k3);y=y+h/6*(k1+2*k2+2*k3+k4)
    return y[:3]
res={}
for i in range(len(R)):
    for j in range(len(R)):
        if i==j: continue
        dt=(R[j,0]-R[i,0])*86400
        p=kepler_step(R[i,1:4],R[i,4:7],dt); t=R[j,1:4]
        ang=np.degrees(np.arccos(np.clip(np.dot(p,t)/np.linalg.norm(p)/np.linalg.norm(t),-1,1)))
        k=round(abs(R[j,0]-R[i,0])*24); res.setdefault(k,[]).append((ang,np.linalg.norm(p-t)))
for k in sorted(res):
    w=max(res[k]); print("%2d h from the orbit's moment: worst %.2f deg (%.0f km), mean %.2f deg, %d cases"%(k,w[0],w[1],np.mean([x[0] for x in res[k]]),len(res[k])))
p2=rk(R[0,1:4],R[0,4:7],(R[12,0]-R[0,0])*86400); p1=kepler_step(R[0,1:4],R[0,4:7],(R[12,0]-R[0,0])*86400)
print("two formulas differ by %.3f km at 12 h"%np.linalg.norm(p1-p2))
```

Worksheet written December 2, 2026 with Anthropic's Claude Opus 5.5, a
design session, talk-only.
