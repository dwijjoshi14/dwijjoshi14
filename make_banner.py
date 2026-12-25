"""Build the transparent top banner frames (light and dark): centered colored robot arm plus name."""
import math
import os

OUT = "/tmp/reel"

DISP = "Barlow"
TX, TY = 145.0, 174.0      # name text origin
NAME_X0, NAME_W = 154.0, 432.0   # underline start and ink width of "Dwij Joshi" at 100px
ARM_DX, ARM_DY = -50.0, -10.0    # shift of the arm drawing to centre it
S = (1015.0, 211.0)        # shoulder (before ARM_DX)
L1, L2 = 156.0, 180.0      # upper arm, forearm
RS, RE, RW = 28.0, 25.0, 17.0
GROUND = 283.0

PALETTES = {
    "light": {
        "ink": "#1F2328", "red": "#D81B1B", "red_hi": "#FF5A4E", "red_deep": "#8E1010",
        "blue": "#1F6FEB", "blue_off": "#2C4568", "line": "#16141A",
        "cable": "#141118", "ground": "#9C9599", "pulse": "#FFF1EE",
        "steel": ["#FFFFFF", "#EFE9E3", "#B2AAA4", "#E2DCD6", "#9F9792", "#78716D"],
    },
    "dark": {
        "ink": "#F4F0EC", "red": "#FF4038", "red_hi": "#FF7A6C", "red_deep": "#A81414",
        "blue": "#58A6FF", "blue_off": "#2A4A73", "line": "#0B0A0E",
        "cable": "#100E14", "ground": "#575059", "pulse": "#FFF4F0",
        "steel": ["#FFFFFF", "#F2ECE6", "#BDB5AF", "#E8E2DC", "#A8A09B", "#827B77"],
    },
}


def write_frames(name, frames):
    d = os.path.join(OUT, name)
    os.makedirs(d, exist_ok=True)
    for old in os.listdir(d):
        os.remove(os.path.join(d, old))
    for i, f in enumerate(frames):
        with open(os.path.join(d, f"{i:03d}.svg"), "w", encoding="utf-8") as fh:
            fh.write(f)
    print(name, len(frames), "frames")


def pol(cx, cy, ang_deg, dist):
    a = math.radians(ang_deg)
    return cx + dist * math.cos(a), cy + dist * math.sin(a)


def hose_curve(points):
    """Quadratic-midpoint path plus a dense polyline of the same curve."""
    d = [f"M {points[0][0]:.1f} {points[0][1]:.1f}"]
    samples = [(points[0][0], points[0][1])]
    cur = points[0]
    steps = 36
    for i in range(1, len(points) - 1):
        ctrl = points[i]
        nxt = points[i + 1]
        end = ((ctrl[0] + nxt[0]) / 2, (ctrl[1] + nxt[1]) / 2)
        d.append(f"Q {ctrl[0]:.1f} {ctrl[1]:.1f} {end[0]:.1f} {end[1]:.1f}")
        for k in range(1, steps + 1):
            s = k / steps
            a, b, c = (1 - s) ** 2, 2 * (1 - s) * s, s * s
            samples.append((a * cur[0] + b * ctrl[0] + c * end[0], a * cur[1] + b * ctrl[1] + c * end[1]))
        cur = end
    last = points[-1]
    d.append(f"L {last[0]:.1f} {last[1]:.1f}")
    for k in range(1, steps + 1):
        s = k / steps
        samples.append((cur[0] + (last[0] - cur[0]) * s, cur[1] + (last[1] - cur[1]) * s))
    return " ".join(d), samples


def polyline_point(samples, u):
    total = 0.0
    lens = []
    for (x0, y0), (x1, y1) in zip(samples, samples[1:]):
        l = math.hypot(x1 - x0, y1 - y0)
        lens.append(l)
        total += l
    dist = (u % 1.0) * total
    acc = 0.0
    for i, l in enumerate(lens):
        if dist <= acc + l or i == len(lens) - 1:
            k = 0.0 if l == 0 else (dist - acc) / l
            x0, y0 = samples[i]
            x1, y1 = samples[i + 1]
            return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        acc += l
    return samples[-1]


def underline_progress(t):
    if t < 0.42:
        s = t / 0.42
        return 1 - (1 - s) ** 3
    if t < 0.86:
        return 1.0
    s = (t - 0.86) / 0.14
    return 1 - s ** 2


def joint_svg(cx, cy, R, count, rot, ring_r, br, P):
    line, red = P["line"], P["red"]
    bolts = []
    for k in range(count):
        x, y = pol(0, 0, rot + k * 360.0 / count, ring_r)
        bolts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{br}" fill="#9A9296" stroke="{line}" stroke-width="0.8"/>')
    hub_r = R * 0.46
    cap_r = R * 0.30
    return f'''
  <g transform="translate({cx:.2f} {cy:.2f})">
    <circle r="{R}" fill="url(#j1)" stroke="{line}" stroke-width="2.0"/>
    <circle r="{R - 3.6}" fill="none" stroke="#DAD4CE" stroke-width="1.3"/>
    {''.join(bolts)}
    <circle r="{hub_r:.2f}" fill="#141117" stroke="{red}" stroke-width="{R * 0.13:.2f}"/>
    <circle r="{cap_r:.2f}" fill="url(#c1)" stroke="{line}" stroke-width="1.0"/>
    <g transform="rotate({rot:.2f})"><line x1="0" y1="{-cap_r + 1.0:.2f}" x2="0" y2="{-hub_r - 1.0:.2f}" stroke="{line}" stroke-width="1.8" stroke-linecap="round"/></g>
  </g>'''


def frame(t, P):
    tw = 2 * math.pi * t
    ink, red, red_hi, red_deep = P["ink"], P["red"], P["red_hi"], P["red_deep"]
    blue, blue_off, line, ground = P["blue"], P["blue_off"], P["line"], P["ground"]

    a1 = -78.0 + 6.5 * math.sin(tw)
    a2 = 172.0 + 11.0 * math.sin(tw - 0.6)
    a3 = 160.0 + 18.0 * math.sin(tw - 1.0)
    gap = 7.2 + 3.6 * math.sin(2 * tw + 0.5)

    E = pol(S[0], S[1], a1, L1)
    Wp = pol(E[0], E[1], a2, L2)
    d1 = (math.cos(math.radians(a1)), math.sin(math.radians(a1)))
    n1 = (-d1[1], d1[0])      # outer (right) side of the upper arm
    d2 = (math.cos(math.radians(a2)), math.sin(math.radians(a2)))
    n2 = (-d2[1], d2[0])      # upper side of the forearm

    def along(base, d, n, u, v):
        return (base[0] + d[0] * u + n[0] * v, base[1] + d[1] * u + n[1] * v)

    hose_pts = [
        (1047.0, 249.0),
        along(S, d1, n1, 34, 27.0),
        along(S, d1, n1, 84, 25.5),
        along(E, d1, n1, -22, 27.0),
        along(E, d2, n2, 30, -22.0),
        along(E, d2, n2, 100, -19.5),
        along(Wp, d2, n2, -24, -17.5),
        (Wp[0] + 1.1, Wp[1] + 16.96),
    ]
    hose_d, hose_samples = hose_curve(hose_pts)

    # two pulses running from the base to the wrist
    pulse_svg = []
    pulse_us = [(2 * t + 0.05) % 1.0, (2 * t + 0.55) % 1.0]
    for uu in pulse_us:
        for du, rr, col in ((0.060, 1.8, "#A81414"), (0.042, 2.6, "#D81B1B"),
                           (0.024, 3.8, red_hi), (0.0, 5.4, red), (0.0, 3.4, "#FF3B30")):
            if uu - du < 0.0:
                continue
            px, py = polyline_point(hose_samples, uu - du)
            pulse_svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rr}" fill="{col}"/>')
        px, py = polyline_point(hose_samples, uu)
        pulse_svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="1.9" fill="{P["pulse"]}"/>')
    led = P["pulse"] if any(u > 0.88 for u in pulse_us) else red
    blue_on = blue if math.sin(2 * tw) > 0.0 else blue_off

    steel_stops = "".join(
        f'<stop offset="{o}" stop-color="{c}"/>'
        for o, c in zip((0, 0.22, 0.48, 0.62, 0.82, 1), P["steel"])
    )

    ticks = []
    for hx in range(950, 1084, 16):
        ticks.append(f'<line x1="{hx}" y1="{GROUND + 3.5}" x2="{hx - 7}" y2="{GROUND + 9.5}" stroke-width="1.3"/>')

    def jaw():
        return f'''
      <polygon points="28,14.6 50,14.6 58,11.8 58,{gap:.2f} 28,{gap:.2f}" fill="url(#sj)" stroke="{line}" stroke-width="1.5" stroke-linejoin="round"/>
      <line x1="37" y1="{gap:.2f}" x2="56.5" y2="{gap:.2f}" stroke="{red}" stroke-width="3.4" stroke-linecap="round"/>'''

    # underline accent under the name
    p = underline_progress(t)
    x0, x1 = NAME_X0, NAME_X0 + NAME_W
    uy = TY + 27.0
    accent = []
    if p > 0.004:
        xe = x0 + (x1 - x0) * p
        accent.append(f'<line x1="{x0}" y1="{uy}" x2="{xe:.1f}" y2="{uy}" stroke="{red}" stroke-width="8" stroke-linecap="round"/>')
    if 0.004 < p < 0.995:
        tx = x0 + (x1 - x0) * p
        accent.append(f'<rect x="{tx - 3:.1f}" y="{uy - 11}" width="6" height="22" rx="3" fill="{red_hi}"/>')
    accent_svg = "\n  ".join(accent)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300">
  <defs>
    <linearGradient id="s1" x1="0" y1="-21" x2="0" y2="21" gradientUnits="userSpaceOnUse">{steel_stops}</linearGradient>
    <linearGradient id="s2" x1="0" y1="-16" x2="0" y2="16" gradientUnits="userSpaceOnUse">{steel_stops}</linearGradient>
    <linearGradient id="sj" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5F2EE"/><stop offset="0.5" stop-color="#CFC7C1"/><stop offset="1" stop-color="#8B8480"/></linearGradient>
    <linearGradient id="r1" x1="0" y1="-21" x2="0" y2="21" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FF6D61"/><stop offset="0.26" stop-color="#ED2B2B"/><stop offset="0.52" stop-color="#BD1515"/><stop offset="0.7" stop-color="#E03333"/><stop offset="1" stop-color="#850E0E"/></linearGradient>
    <linearGradient id="d1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A424E"/><stop offset="0.45" stop-color="#27222C"/><stop offset="1" stop-color="#100E14"/></linearGradient>
    <linearGradient id="d2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B3540"/><stop offset="0.4" stop-color="#221E27"/><stop offset="1" stop-color="#0F0D13"/></linearGradient>
    <radialGradient id="j1" cx="0.36" cy="0.28" r="0.85"><stop offset="0" stop-color="#514957"/><stop offset="0.45" stop-color="#2A242F"/><stop offset="1" stop-color="#110F15"/></radialGradient>
    <radialGradient id="c1" cx="0.36" cy="0.28" r="0.8"><stop offset="0" stop-color="#FFFFFF"/><stop offset="0.55" stop-color="#DCD6D0"/><stop offset="1" stop-color="#9C948F"/></radialGradient>
  </defs>

  <g transform="translate({ARM_DX} {ARM_DY})">
    <g fill="none" stroke="{ground}" stroke-linecap="round">
      <line x1="890" y1="{GROUND}" x2="1140" y2="{GROUND}" stroke-width="1.4"/>
      {''.join(ticks)}
    </g>

    <path d="{hose_d}" fill="none" stroke="{line}" stroke-width="9.6" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="{hose_d}" fill="none" stroke="#B81616" stroke-width="6.0" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="{hose_d}" fill="none" stroke="#FF6A5E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    <g>{''.join(pulse_svg)}</g>

    <g stroke="{line}" stroke-width="1.8" stroke-linejoin="round">
      <path d="M 947 270 L 961 256 H 1069 L 1083 270 Z" fill="url(#d1)"/>
      <rect x="983" y="239" width="64" height="17" rx="4" fill="url(#d2)"/>
      <rect x="933" y="270" width="164" height="13" rx="2.5" fill="url(#d1)"/>
    </g>
    <rect x="988" y="245.5" width="54" height="4.4" rx="2.2" fill="{red}"/>
    <line x1="985" y1="263.5" x2="1045" y2="263.5" stroke="#7B747C" stroke-width="1.3"/>
    <circle cx="1015" cy="263.5" r="2.7" fill="{blue_on}" stroke="{line}" stroke-width="0.9"/>
    <circle cx="977" cy="263.5" r="2.0" fill="#9A9296" stroke="{line}" stroke-width="0.9"/>
    <circle cx="1053" cy="263.5" r="2.0" fill="#9A9296" stroke="{line}" stroke-width="0.9"/>
    <rect x="952" y="275.2" width="126" height="3.2" fill="{red}"/>
    <circle cx="942" cy="276.6" r="2.2" fill="#9A9296" stroke="{line}" stroke-width="0.9"/>
    <circle cx="1088" cy="276.6" r="2.2" fill="#9A9296" stroke="{line}" stroke-width="0.9"/>

    <g transform="translate({S[0]} {S[1]}) rotate({a1:.2f})">
      <polygon points="10,-21 {L1 - 6:.1f},-15 {L1 - 6:.1f},15 10,21" fill="url(#s1)" stroke="{line}" stroke-width="1.7" stroke-linejoin="round"/>
      <rect x="30" y="-10.8" width="92" height="21.6" rx="6.5" fill="url(#r1)" stroke="{line}" stroke-width="1.5"/>
      <rect x="42" y="-4.6" width="24" height="9.2" rx="4.6" fill="#1B171E" stroke="{line}" stroke-width="1"/>
      <rect x="74" y="-4.6" width="24" height="9.2" rx="4.6" fill="#1B171E" stroke="{line}" stroke-width="1"/>
      <line x1="{L1 - 22:.1f}" y1="-15.0" x2="{L1 - 22:.1f}" y2="15.0" stroke="{line}" stroke-width="1.4"/>
      <circle cx="21" cy="-15.6" r="2.1" fill="#9A9296" stroke="{line}" stroke-width="0.9"/>
      <circle cx="21" cy="15.6" r="2.1" fill="#9A9296" stroke="{line}" stroke-width="0.9"/>
    </g>

    <g transform="translate({E[0]:.2f} {E[1]:.2f}) rotate({a2:.2f})">
      <polygon points="8,-16 {L2 - 4:.1f},-11.5 {L2 - 4:.1f},11.5 8,16" fill="url(#s2)" stroke="{line}" stroke-width="1.7" stroke-linejoin="round"/>
      <rect x="28" y="-8.4" width="116" height="16.8" rx="5.5" fill="url(#r1)" stroke="{line}" stroke-width="1.5"/>
      <rect x="41" y="-3.8" width="90" height="7.6" rx="3.8" fill="#1B171E" stroke="{line}" stroke-width="1"/>
      <line x1="{L2 - 24:.1f}" y1="-11.7" x2="{L2 - 24:.1f}" y2="11.7" stroke="{line}" stroke-width="1.4"/>
      <circle cx="18" cy="-11.4" r="1.9" fill="#9A9296" stroke="{line}" stroke-width="0.9"/>
      <circle cx="18" cy="11.4" r="1.9" fill="#9A9296" stroke="{line}" stroke-width="0.9"/>
    </g>

    {joint_svg(S[0], S[1], RS, 10, a1, 21.4, 2.0, P)}
    {joint_svg(E[0], E[1], RE, 8, a2, 19.0, 1.9, P)}
    {joint_svg(Wp[0], Wp[1], RW, 6, a3, 12.0, 1.35, P)}

    <g transform="translate({Wp[0]:.2f} {Wp[1]:.2f}) rotate({a3:.2f})">
      <rect x="14" y="-13" width="14" height="26" rx="3" fill="url(#d1)" stroke="{line}" stroke-width="1.7"/>
      <rect x="17" y="-12" width="3.4" height="24" fill="{red}"/>
      <circle cx="23.5" cy="0" r="2.4" fill="{led}"/>
      {jaw()}
      <g transform="scale(1 -1)">{jaw()}</g>
    </g>
  </g>

  <text x="{TX}" y="{TY}" font-family="{DISP}" font-size="100" font-weight="600" fill="{ink}">Dwij <tspan fill="{red}">Joshi</tspan></text>
  {accent_svg}
</svg>'''


def banner_frames(n=48):
    for name, P in PALETTES.items():
        write_frames("banner_" + name, [frame(i / n, P) for i in range(n)])


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    banner_frames(48)
