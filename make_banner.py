"""Build the transparent top banner frames (light and dark): plain name text plus a line-drawn robot arm."""
import math
import os

OUT = "/tmp/reel"

DISP = "Barlow"

INK_LIGHT = "#1F2328"
RED_LIGHT = "#D81B1B"
INK_DARK = "#F4F0EC"
RED_DARK = "#FF2E2E"


def write_frames(name, frames):
    d = os.path.join(OUT, name)
    os.makedirs(d, exist_ok=True)
    for old in os.listdir(d):
        os.remove(os.path.join(d, old))
    for i, f in enumerate(frames):
        with open(os.path.join(d, f"{i:03d}.svg"), "w", encoding="utf-8") as fh:
            fh.write(f)
    print(name, len(frames), "frames")


def smooth_path(points):
    parts = [f"M {points[0][0]:.1f} {points[0][1]:.1f}"]
    for i in range(1, len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]
        parts.append(f"Q {x1:.1f} {y1:.1f} {(x1 + x2) / 2:.1f} {(y1 + y2) / 2:.1f}")
    parts.append(f"L {points[-1][0]:.1f} {points[-1][1]:.1f}")
    return " ".join(parts)


def pol(cx, cy, ang_deg, dist):
    a = math.radians(ang_deg)
    return cx + dist * math.cos(a), cy + dist * math.sin(a)


def banner_frames(n=48):
    W, H = 1200, 300
    S = (1015.0, 218.0)          # shoulder
    L1, L2 = 146.0, 168.0        # upper arm, forearm
    RS, RE, RW = 26.0, 23.0, 16.0
    GROUND = 286.0

    def bolt_ring(cx, cy, radius, count, br, phase, ink):
        out = []
        for k in range(count):
            x, y = pol(cx, cy, phase + k * 360.0 / count, radius)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{br}" stroke-width="1.5"/>')
        return "".join(out)

    def frame(t, ink, red):
        tw = 2 * math.pi * t
        a1 = -80.0 + 1.8 * math.sin(tw)
        a2 = 176.0 + 3.2 * math.sin(tw - 0.5)
        a3 = 166.0 + 5.0 * math.sin(tw - 0.9)
        gap = 6.8 + 1.5 * math.sin(2 * tw + 0.4)

        E = pol(S[0], S[1], a1, L1)
        Wp = pol(E[0], E[1], a2, L2)
        d1 = (math.cos(math.radians(a1)), math.sin(math.radians(a1)))
        n1 = (-d1[1], d1[0])      # outer (right) side of the upper arm
        d2 = (math.cos(math.radians(a2)), math.sin(math.radians(a2)))
        n2 = (-d2[1], d2[0])      # upper side of the forearm

        def along(base, d, n, u, v):
            return (base[0] + d[0] * u + n[0] * v, base[1] + d[1] * u + n[1] * v)

        # cable from the waist along the arm, ending on the wrist circle
        hose_pts = [
            (1044.0, 250.0),
            along(S, d1, n1, 30, 24.5),
            along(S, d1, n1, 74, 23.0),
            along(E, d1, n1, -20, 24.0),
            along(E, d2, n2, 26, -19.0),
            along(E, d2, n2, 90, -17.5),
            along(Wp, d2, n2, -22, -15.0),
            (Wp[0] + 1.1, Wp[1] + 15.96),
        ]
        hose_d = smooth_path(hose_pts)

        ticks = []
        for hx in range(952, 1080, 16):
            ticks.append(f'<line x1="{hx}" y1="289" x2="{hx - 6}" y2="294.5" stroke-width="1.2"/>')
        ground = f'''
  <g fill="none" stroke="{ink}" stroke-linecap="round">
    <line x1="910" y1="{GROUND}" x2="1120" y2="{GROUND}" stroke-width="1.3"/>
    {''.join(ticks)}
  </g>'''

        base = f'''
  <g fill="none" stroke="{ink}" stroke-linecap="round" stroke-linejoin="round">
    <rect x="940" y="273" width="150" height="13" rx="2" stroke-width="2.4"/>
    <circle cx="953" cy="279.5" r="2.1" stroke-width="1.4"/>
    <circle cx="1077" cy="279.5" r="2.1" stroke-width="1.4"/>
    <path d="M954 273 L968 259 H1062 L1076 273" stroke-width="2.4"/>
    <line x1="987" y1="266.5" x2="1043" y2="266.5" stroke-width="1.3"/>
    <circle cx="976" cy="268.5" r="1.8" stroke-width="1.3"/>
    <circle cx="1054" cy="268.5" r="1.8" stroke-width="1.3"/>
    <rect x="986" y="244" width="58" height="15" rx="4" stroke-width="2.4"/>
  </g>
  <line x1="990" y1="251.5" x2="1040" y2="251.5" stroke="{red}" stroke-width="2.6" stroke-linecap="round"/>'''

        # upper arm: sides only, ending on the shoulder and elbow circles
        arm1 = f'''
  <g transform="translate({S[0]} {S[1]}) rotate({a1:.2f})">
    <g fill="none" stroke="{ink}" stroke-linecap="round" stroke-linejoin="round">
      <path d="M17.8 -18.87 L127.6 -13.77" stroke-width="2.5"/>
      <path d="M17.8 18.87 L127.6 13.77" stroke-width="2.5"/>
      <rect x="42" y="-7.2" width="36" height="14.4" rx="7.2" stroke-width="1.5"/>
      <rect x="86" y="-5.6" width="24" height="11.2" rx="5.6" stroke-width="1.5"/>
      <line x1="119" y1="-14.2" x2="119" y2="14.2" stroke-width="1.3"/>
      <circle cx="32" cy="-12.9" r="1.8" stroke-width="1.4"/>
      <circle cx="32" cy="12.9" r="1.8" stroke-width="1.4"/>
    </g>
  </g>'''

        # forearm: sides only, ending on the elbow and wrist circles
        arm2 = f'''
  <g transform="translate({E[0]:.2f} {E[1]:.2f}) rotate({a2:.2f})">
    <g fill="none" stroke="{ink}" stroke-linecap="round" stroke-linejoin="round">
      <path d="M17.8 -14.66 L155.8 -10.34" stroke-width="2.5"/>
      <path d="M17.8 14.66 L155.8 10.34" stroke-width="2.5"/>
      <rect x="44" y="-5.4" width="82" height="10.8" rx="5.4" stroke-width="1.5"/>
      <line x1="140" y1="-10.85" x2="140" y2="10.85" stroke-width="1.3"/>
      <circle cx="28" cy="-10.2" r="1.7" stroke-width="1.4"/>
      <circle cx="28" cy="10.2" r="1.7" stroke-width="1.4"/>
    </g>
  </g>'''

        def housing(cx, cy, R, bolts, brot, bolt_r, br, hub, hubw, dot):
            return f'''
  <g transform="translate({cx:.2f} {cy:.2f})" fill="none" stroke="{ink}" stroke-linecap="round">
    <circle r="{R}" stroke-width="2.6"/>
    {bolt_ring(0, 0, bolt_r, bolts, br, brot, ink)}
    <circle r="{hub}" stroke-width="2.2"/>
  </g>
  <circle cx="{cx:.2f}" cy="{cy:.2f}" r="{dot}" fill="{red}"/>'''

        def jaw():
            return f'''
      <polygon points="35.5,13.5 57,13.5 65,10.8 65,{gap:.2f} 35.5,{gap:.2f}" stroke-width="2.2"/>
      <line x1="45" y1="{gap:.2f}" x2="63.5" y2="{gap:.2f}" stroke="{red}" stroke-width="2.8" stroke-linecap="round"/>'''

        grip = f'''
  <g transform="translate({Wp[0]:.2f} {Wp[1]:.2f}) rotate({a3:.2f})">
    <g fill="none" stroke="{ink}" stroke-linecap="round" stroke-linejoin="round">
      <path d="M15.3 -8 L21.5 -8 L21.5 8 L15.3 8" stroke-width="2.2"/>
      <rect x="21.5" y="-12.5" width="14" height="25" rx="2" stroke-width="2.4"/>
      <circle cx="28.5" cy="-8.2" r="1.5" stroke-width="1.3"/>
      <circle cx="28.5" cy="8.2" r="1.5" stroke-width="1.3"/>
      {jaw()}
    </g>
    <g transform="scale(1 -1)">
      <g fill="none" stroke="{ink}" stroke-linecap="round" stroke-linejoin="round">
        {jaw()}
      </g>
    </g>
    <circle cx="28.5" cy="0" r="2.1" fill="{red}"/>
  </g>'''

        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  {ground}
  <path d="{hose_d}" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
  {base}
  {arm1}
  {arm2}
  {housing(S[0], S[1], RS, 8, 22.5, 19.4, 1.9, 8.0, 2.2, 3.4)}
  {housing(E[0], E[1], RE, 8, 22.5, 16.4, 1.9, 7.0, 2.2, 3.0)}
  {housing(Wp[0], Wp[1], RW, 6, 30.0, 10.6, 1.5, 5.0, 2.0, 2.4)}
  {grip}
  <text x="60" y="176" font-family="{DISP}" font-size="86" font-weight="600" fill="{ink}">Dwij Joshi</text>
</svg>'''

    write_frames("banner_light", [frame(i / n, INK_LIGHT, RED_LIGHT) for i in range(n)])
    write_frames("banner_dark", [frame(i / n, INK_DARK, RED_DARK) for i in range(n)])


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    banner_frames(48)
