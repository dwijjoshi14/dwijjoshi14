"""Generate SVG frames for the animated profile assets (banner, window, pixel sprite, divider)."""
import math
import os

RED = "#FF2E2E"
RED_DEEP = "#D81B1B"
RED_DARK = "#7D0C0C"
WHITE = "#F4F0EC"
MUTED = "#A49A9B"
BLUE = "#58A6FF"
BLUE_DEEP = "#1F6FEB"
INK = "#08070A"
INK2 = "#0D0B12"
PANEL = "#0A1322"

DISP = "Barlow"
COND = "Barlow Condensed"
MONO = "Share Tech Mono"

OUT = "/tmp/reel"


def write_frames(name, frames):
    d = os.path.join(OUT, name)
    os.makedirs(d, exist_ok=True)
    for old in os.listdir(d):
        os.remove(os.path.join(d, old))
    for i, f in enumerate(frames):
        with open(os.path.join(d, f"{i:03d}.svg"), "w", encoding="utf-8") as fh:
            fh.write(f)
    print(name, len(frames), "frames")


def gear_path(cx, cy, r_root, r_out, teeth, rot=0.0):
    step = 2 * math.pi / teeth
    pts = []
    for i in range(teeth):
        base = i * step + rot - math.pi / 2
        for frac, rad in [(0.00, r_root), (0.20, r_root), (0.32, r_out), (0.68, r_out), (0.80, r_root)]:
            a = base + step * frac
            pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    return "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"


def polyline_point(pts, u):
    segs = []
    total = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        l = math.hypot(x1 - x0, y1 - y0)
        segs.append((x0, y0, x1, y1, l))
        total += l
    d = (u % 1.0) * total
    acc = 0.0
    for x0, y0, x1, y1, l in segs:
        if d <= acc + l or (x0, y0, x1, y1, l) == segs[-1]:
            k = 0.0 if l == 0 else (d - acc) / l
            return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        acc += l
    return pts[-1]


# ---------------------------------------------------------------- banner
def banner_frames(n=48):
    W, H = 1200, 340
    frames = []

    # constellation, mostly right half and behind the arm
    nodes = [
        (742, 52, "b"), (772, 86, "w"), (724, 122, "b"), (758, 154, "b"), (736, 198, "b"),
        (800, 216, "w"), (782, 254, "r"), (822, 298, "b"), (832, 182, "b"), (806, 40, "b"),
        (1194, 212, "w"), (1182, 300, "b"), (1128, 334, "w"), (994, 40, "w"), (1160, 178, "b"),
    ]
    edges = [
        (0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (3, 4), (3, 8), (4, 5), (5, 6), (6, 7),
        (5, 7), (8, 7), (0, 9), (9, 13), (5, 14), (14, 10), (10, 11), (11, 12), (7, 12),
    ]
    edge_pulses = [(0, 1, 0.0, RED), (6, 7, 0.45, BLUE), (1, 3, 0.25, WHITE), (5, 14, 0.7, RED)]

    trace1 = [(0, 330), (250, 330), (268, 312), (438, 312), (456, 294), (512, 294)]
    trace2 = [(0, 344), (180, 344), (196, 328), (300, 328)]

    def frame(t):
        tw = 2 * math.pi * t
        const = []
        # edges
        for a, b in edges:
            x0, y0, _ = nodes[a]
            x1, y1, _ = nodes[b]
            const.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{BLUE}" stroke-opacity="0.15" stroke-width="1"/>')
        for a, b, ph, col in edge_pulses:
            x0, y0, _ = nodes[a]
            x1, y1, _ = nodes[b]
            u = (t + ph) % 1.0
            px, py = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            const.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="{col}" fill-opacity="0.12"/>')
            const.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.2" fill="{col}" fill-opacity="0.9"/>')
        # nodes twinkle at different phases
        for i, (x, y, c) in enumerate(nodes):
            s = 0.5 + 0.5 * math.sin(2 * math.pi * (2 * t) + i * 1.37)
            col = {"b": BLUE, "w": WHITE, "r": RED}[c]
            op = 0.28 + 0.62 * s
            rad = 1.3 + 1.3 * s
            const.append(f'<circle cx="{x}" cy="{y}" r="{rad + 4:.1f}" fill="{col}" fill-opacity="{0.10 * s:.2f}"/>')
            const.append(f'<circle cx="{x}" cy="{y}" r="{rad:.1f}" fill="{col}" fill-opacity="{op:.2f}"/>')

        # traveling pulses on circuit traces
        p1 = polyline_point(trace1, t)
        p1b = polyline_point(trace1, t + 0.5)
        pulses = (
            f'<circle cx="{p1[0]:.1f}" cy="{p1[1]:.1f}" r="7" fill="{RED}" fill-opacity="0.16"/>'
            f'<circle cx="{p1[0]:.1f}" cy="{p1[1]:.1f}" r="2.4" fill="{RED}"/>'
            f'<circle cx="{p1b[0]:.1f}" cy="{p1b[1]:.1f}" r="6" fill="{BLUE}" fill-opacity="0.14"/>'
            f'<circle cx="{p1b[0]:.1f}" cy="{p1b[1]:.1f}" r="2.1" fill="{BLUE}"/>'
        )

        # system window
        wx, wy, ww, wh = 838, 24, 316, 122
        border_op = 0.55 + 0.25 * (0.5 + 0.5 * math.sin(tw))
        wave = []
        for k in range(49):
            x = 856 + k * (160 / 48)
            y = 95 + 11 * math.sin((k / 48) * 2 * math.pi * 3 - tw * 2)
            wave.append(f'{"M" if k == 0 else "L"}{x:.1f} {y:.1f}')
        gear_rot = (2 * math.pi / 8) * t
        gear = gear_path(1090, 88, 15.5, 21.5, 8, gear_rot)
        win = f'''
  <g>
    <rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="9" fill="{PANEL}" fill-opacity="0.94" stroke="{BLUE}" stroke-opacity="{border_op:.2f}" stroke-width="1.5"/>
    <line x1="{wx + 1}" y1="{wy + 26}" x2="{wx + ww - 1}" y2="{wy + 26}" stroke="{BLUE}" stroke-opacity="0.30" stroke-width="1"/>
    <circle cx="{wx + 16}" cy="{wy + 13}" r="3.2" fill="{RED}"/>
    <circle cx="{wx + 28}" cy="{wy + 13}" r="3.2" fill="{WHITE}" fill-opacity="0.55"/>
    <circle cx="{wx + 40}" cy="{wy + 13}" r="3.2" fill="{BLUE}" fill-opacity="0.9"/>
    <text x="{wx + 54}" y="{wy + 17}" font-family="{MONO}" font-size="10.5" letter-spacing="1.6" fill="{BLUE}" fill-opacity="0.95">system // live</text>
    <text x="{wx + ww - 14}" y="{wy + 17}" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="1.2" fill="{MUTED}" fill-opacity="0.8">TMU</text>
    <line x1="856" y1="95" x2="1016" y2="95" stroke="{WHITE}" stroke-opacity="0.16" stroke-width="1" stroke-dasharray="2 5"/>
    <path d="{' '.join(wave)}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>
    <circle cx="856" cy="95" r="2" fill="{BLUE}"/><circle cx="1016" cy="95" r="2" fill="{BLUE}"/>
    <text x="856" y="131" font-family="{MONO}" font-size="10.5" letter-spacing="1.3" fill="{MUTED}" fill-opacity="0.9">embedded &#183; control &#183; fpga</text>
    <path d="{gear}" fill="none" stroke="{RED}" stroke-opacity="0.9" stroke-width="1.7" stroke-linejoin="round"/>
    <circle cx="1090" cy="88" r="8.5" fill="none" stroke="{WHITE}" stroke-opacity="0.28" stroke-width="1.2"/>
    <circle cx="1090" cy="88" r="3" fill="{BLUE}"/>
    <circle cx="1090" cy="88" r="27" fill="none" stroke="{BLUE}" stroke-opacity="0.25" stroke-width="1" stroke-dasharray="1 6"/>
  </g>'''

        # robotic arm
        S = (903.0, 278.0)
        a1 = math.radians(-52 + 4.0 * math.sin(tw))
        L1 = 92.0
        E = (S[0] + L1 * math.cos(a1), S[1] + L1 * math.sin(a1))
        a2 = math.radians(18 + 7.0 * math.sin(tw + 0.6))
        L2 = 104.0
        Wp = (E[0] + L2 * math.cos(a2), E[1] + L2 * math.sin(a2))
        dx, dy = math.cos(a2), math.sin(a2)
        nx, ny = -dy, dx
        f1a = (Wp[0] + dx * 6 + nx * 6, Wp[1] + dy * 6 + ny * 6)
        f1b = (Wp[0] + dx * 27 + nx * 11, Wp[1] + dy * 27 + ny * 11)
        f2a = (Wp[0] + dx * 6 - nx * 6, Wp[1] + dy * 6 - ny * 6)
        f2b = (Wp[0] + dx * 27 - nx * 11, Wp[1] + dy * 27 - ny * 11)
        arm = f'''
  <g>
    <path d="M878 310 L886 290 L920 290 L928 310 Z" fill="#0E1018" stroke="{WHITE}" stroke-width="1.8" stroke-linejoin="round"/>
    <rect x="862" y="310" width="82" height="8" fill="#0E1018" stroke="{WHITE}" stroke-width="1.8" stroke-linejoin="round"/>
    <rect x="856" y="321" width="94" height="2.6" fill="{RED}"/>
    <path d="M1116 270 C1150 244 1164 205 1156 166" fill="none" stroke="{BLUE}" stroke-width="2" stroke-linecap="round" stroke-dasharray="1 7" stroke-opacity="0.9"/>
    <path d="M1148 177 L1156 164 L1166 175" fill="none" stroke="{BLUE}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
    <line x1="{S[0]}" y1="{S[1]}" x2="{E[0]:.1f}" y2="{E[1]:.1f}" stroke="{WHITE}" stroke-width="8" stroke-linecap="round"/>
    <line x1="{E[0]:.1f}" y1="{E[1]:.1f}" x2="{Wp[0]:.1f}" y2="{Wp[1]:.1f}" stroke="{WHITE}" stroke-width="8" stroke-linecap="round"/>
    <path d="M{f1a[0]:.1f} {f1a[1]:.1f} L{f1b[0]:.1f} {f1b[1]:.1f}" fill="none" stroke="{WHITE}" stroke-width="4.6" stroke-linecap="round"/>
    <path d="M{f2a[0]:.1f} {f2a[1]:.1f} L{f2b[0]:.1f} {f2b[1]:.1f}" fill="none" stroke="{WHITE}" stroke-width="4.6" stroke-linecap="round"/>
    <circle cx="{S[0]}" cy="{S[1]}" r="15" fill="{INK}" stroke="{RED}" stroke-width="5"/>
    <circle cx="{S[0]}" cy="{S[1]}" r="4.6" fill="{BLUE}"/>
    <circle cx="{E[0]:.1f}" cy="{E[1]:.1f}" r="12.5" fill="{INK}" stroke="{RED}" stroke-width="5"/>
    <circle cx="{E[0]:.1f}" cy="{E[1]:.1f}" r="4" fill="{BLUE}"/>
    <circle cx="{Wp[0]:.1f}" cy="{Wp[1]:.1f}" r="10" fill="{INK}" stroke="{RED}" stroke-width="4.4"/>
    <circle cx="{Wp[0]:.1f}" cy="{Wp[1]:.1f}" r="3.3" fill="{BLUE}"/>
    <text x="1000" y="313" font-family="{MONO}" font-size="10.5" letter-spacing="1.8" fill="{WHITE}" fill-opacity="0.38">FIG. 01</text>
    <text x="1000" y="332" font-family="{MONO}" font-size="11" letter-spacing="1.6" fill="{BLUE}" fill-opacity="0.88">I2C &#183; PWM &#183; CAN</text>
  </g>'''

        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0F0C16"/><stop offset="0.55" stop-color="{INK}"/><stop offset="1" stop-color="#070B13"/>
    </linearGradient>
    <radialGradient id="rg" cx="0.08" cy="1.05" r="0.75">
      <stop offset="0" stop-color="{RED_DEEP}" stop-opacity="0.30"/><stop offset="0.45" stop-color="{RED_DEEP}" stop-opacity="0.07"/><stop offset="1" stop-color="{RED_DEEP}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bg2" cx="0.86" cy="0.16" r="0.55">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0.17"/><stop offset="0.55" stop-color="{BLUE}" stop-opacity="0.04"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="{WHITE}" stroke-opacity="0.035" stroke-width="1"/>
    </pattern>
    <linearGradient id="topRule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{RED}" stop-opacity="0"/>
      <stop offset="0.08" stop-color="{RED}" stop-opacity="1"/>
      <stop offset="0.62" stop-color="{RED_DEEP}" stop-opacity="1"/>
      <stop offset="1" stop-color="{BLUE}" stop-opacity="0.85"/>
    </linearGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <rect width="{W}" height="{H}" fill="url(#rg)"/>
  <rect width="{W}" height="{H}" fill="url(#bg2)"/>
  <rect x="0" y="0" width="{W}" height="2.5" fill="url(#topRule)"/>
  <rect x="0" y="{H - 1}" width="{W}" height="1" fill="{WHITE}" fill-opacity="0.09"/>

  <g fill="none" stroke="{WHITE}" stroke-opacity="0.18" stroke-width="1.5">
    <path d="M18 44 V18 H44"/><path d="M1156 18 H1182 V44"/>
    <path d="M18 296 V322 H44"/><path d="M1156 322 H1182 V296"/>
  </g>

  <g>{''.join(const)}</g>

  <g fill="none" stroke-linejoin="round" stroke-linecap="round">
    <path d="M0 330 H250 L268 312 H438 L456 294 H512" stroke="{BLUE}" stroke-opacity="0.42" stroke-width="1.4"/>
    <circle cx="512" cy="294" r="3.4" fill="{BLUE}" fill-opacity="0.6"/>
    <path d="M0 344 H180 L196 328 H300" stroke="{WHITE}" stroke-opacity="0.16" stroke-width="1.2"/>
    <circle cx="300" cy="328" r="3" fill="{INK}" stroke="{WHITE}" stroke-opacity="0.35" stroke-width="1.2"/>
  </g>
  {pulses}

  {win}
  {arm}

  <rect x="64" y="51" width="8" height="8" fill="{RED}"/>
  <text x="82" y="60" font-family="{MONO}" font-size="12.5" letter-spacing="2.2" fill="{WHITE}" fill-opacity="0.84">MECHATRONICS ENGINEERING &#183; TORONTO METROPOLITAN UNIVERSITY</text>

  <text x="64" y="176" font-family="{COND}" font-size="126" font-weight="700" letter-spacing="1.5" fill="{WHITE}">DWIJ <tspan fill="{RED}">JOSHI</tspan></text>

  <rect x="64" y="206" width="5" height="32" fill="{RED}"/>
  <text x="84" y="231" font-family="{DISP}" font-size="27" font-weight="600" fill="{WHITE}">I build embedded firmware and control systems.</text>

  <text x="64" y="292" font-family="{MONO}" font-size="12.5" letter-spacing="1.1" fill="{MUTED}">TORONTO, ON<tspan fill="{RED}">  &#183;  </tspan>OPEN TO SUMMER 2027 (MAY&#8211;AUG)<tspan fill="{RED}">  &#183;  </tspan><tspan fill="{BLUE}">DWIJOSHI14.GITHUB.IO</tspan></text>
</svg>'''

    for i in range(n):
        frames.append(frame(i / n))
    write_frames("banner", frames)


# ---------------------------------------------------------------- profile window
def window_frames(n=30):
    W, H = 880, 214
    frames = []
    rows = [
        ("PROGRAM", "BEng Mechatronics Engineering (Co-op), Toronto Metropolitan University"),
        ("DATES", "Sep 2024 &#8211; Apr 2029"),
        ("LOCATION", "Toronto, ON"),
        ("FOCUS", "embedded firmware &#183; motor control &#183; FPGA &#183; control systems"),
        ("LOOKING FOR", "Summer 2027 internship, May to August 2027 only"),
    ]
    nodes = [(742, 58), (812, 76), (774, 104), (838, 124), (736, 142), (800, 168), (844, 56), (760, 190)]
    edges = [(0, 1), (0, 2), (1, 2), (1, 7), (2, 3), (2, 4), (3, 5), (4, 5), (5, 6), (1, 6), (2, 5)]
    ys = [70, 95, 120, 145, 170]

    def frame(t):
        tw = 2 * math.pi * t
        const = []
        for a, b in edges:
            const.append(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="{BLUE}" stroke-opacity="0.14" stroke-width="1"/>')
        for i, (x, y) in enumerate(nodes):
            s = 0.5 + 0.5 * math.sin(2 * tw + i * 1.21)
            op = 0.25 + 0.6 * s
            r = 1.2 + 1.2 * s
            col = RED if i == 3 else (WHITE if i in (1, 5) else BLUE)
            const.append(f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{col}" fill-opacity="{op:.2f}"/>')

        text_rows = []
        for i, ((label, value), y) in enumerate(zip(rows, ys)):
            text_rows.append(
                f'<text x="34" y="{y}" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="{MUTED}" fill-opacity="0.85">{label}</text>'
                f'<text x="150" y="{y}" font-family="{DISP}" font-size="16" font-weight="600" fill="{WHITE}">{value}</text>'
            )
        # blinking cursor after the last row value
        cursor_on = (t % 1.0) < 0.5
        cursor = f'<rect x="583" y="{ys[-1] - 14}" width="8" height="17" fill="{RED}" opacity="{0.95 if cursor_on else 0.12}"/>'
        # faint scanline drifting down
        scan_y = 42 + (t % 1.0) * 150
        scan = f'<rect x="8" y="{scan_y:.1f}" width="{W - 16}" height="34" fill="{BLUE}" opacity="0.035"/>'
        gear = gear_path(790, 128, 15, 21, 8, (2 * math.pi / 8) * t)

        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <linearGradient id="wbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0E0B15"/><stop offset="0.6" stop-color="#0A0810"/><stop offset="1" stop-color="#070C15"/>
    </linearGradient>
    <radialGradient id="wblue" cx="0.86" cy="0.2" r="0.6">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0.14"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="wred" cx="0.06" cy="0.96" r="0.55">
      <stop offset="0" stop-color="{RED_DEEP}" stop-opacity="0.20"/><stop offset="1" stop-color="{RED_DEEP}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="wgrid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="{WHITE}" stroke-opacity="0.03" stroke-width="1"/>
    </pattern>
    <clipPath id="wclip"><rect x="0" y="0" width="{W}" height="{H}"/></clipPath>
  </defs>
  <g clip-path="url(#wclip)">
  <rect width="{W}" height="{H}" fill="url(#wbg)"/>
  <rect width="{W}" height="{H}" fill="url(#wgrid)"/>
  <rect width="{W}" height="{H}" fill="url(#wblue)"/>
  <rect width="{W}" height="{H}" fill="url(#wred)"/>
  {scan}

  <!-- chamfered system frame -->
  <path d="M7 1 H873 L879 7 V207 L873 213 H7 L1 207 V7 Z" fill="none" stroke="{BLUE}" stroke-opacity="0.62" stroke-width="1.5"/>
  <path d="M1 22 V7 L7 1 H24" fill="none" stroke="{RED}" stroke-width="2.2"/>
  <path d="M856 213 H873 L879 207 V190" fill="none" stroke="{RED}" stroke-width="2.2"/>
  <line x1="2" y1="40" x2="878" y2="40" stroke="{BLUE}" stroke-opacity="0.26" stroke-width="1"/>

  <circle cx="22" cy="21" r="4" fill="{RED}"/>
  <circle cx="36" cy="21" r="4" fill="{WHITE}" fill-opacity="0.55"/>
  <circle cx="50" cy="21" r="4" fill="{BLUE}" fill-opacity="0.9"/>
  <text x="68" y="25" font-family="{MONO}" font-size="11.5" letter-spacing="2" fill="{BLUE}" fill-opacity="0.95">DWIJ.JOSHI // PROFILE</text>
  <text x="862" y="25" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="1.6" fill="{MUTED}" fill-opacity="0.8">SYS.01</text>

  {''.join(text_rows)}
  {cursor}

  <!-- right side: constellation + gear -->
  <g>{''.join(const)}</g>
  <path d="{gear}" fill="none" stroke="{RED}" stroke-opacity="0.85" stroke-width="1.7" stroke-linejoin="round"/>
  <circle cx="790" cy="128" r="8" fill="none" stroke="{WHITE}" stroke-opacity="0.25" stroke-width="1.2"/>
  <circle cx="790" cy="128" r="2.8" fill="{BLUE}"/>

  <line x1="34" y1="190" x2="640" y2="190" stroke="{WHITE}" stroke-opacity="0.09" stroke-width="1"/>
  <rect x="34" y="196" width="6" height="6" fill="{RED}"/>
  <text x="50" y="203" font-family="{MONO}" font-size="10.5" letter-spacing="1.7" fill="{WHITE}" fill-opacity="0.62">MECHATRONICS @ TMU &#183; EMBEDDED &#183; CONTROL &#183; FPGA</text>
  <text x="634" y="203" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="1.4" fill="{BLUE}" fill-opacity="0.8">dwijjoshi14.github.io</text>
  </g>
</svg>'''

    for i in range(n):
        frames.append(frame(i / n))
    write_frames("window", frames)


# ---------------------------------------------------------------- pixel sprite
def pixel_frames(n=30):
    PW, PH, SC = 56, 40, 6
    frames = []
    C_BG = "#08070A"
    C_GROUND = "#15111E"
    C_BENCH = "#283A55"
    C_BENCH2 = "#1B2433"
    C_BEZEL = "#161A24"
    C_SCREEN = "#0C1B2E"
    C_SCREEN2 = "#12294A"
    C_WHITE = WHITE
    C_RED = RED
    C_REDD = RED_DEEP
    C_BLUE = BLUE
    C_BLUED = BLUE_DEEP
    C_STAR = "#2A3B55"

    def build(t):
        g = [[C_BG] * PW for _ in range(PH)]
        tw = 2 * math.pi * t

        def px(x, y, c):
            xi, yi = int(round(x)), int(round(y))
            if 0 <= xi < PW and 0 <= yi < PH:
                g[yi][xi] = c

        def rect(x0, y0, x1, y1, c):
            for yy in range(y0, y1 + 1):
                for xx in range(x0, x1 + 1):
                    px(xx, yy, c)

        def line(x0, y0, x1, y1, c, thick=1):
            x0, y0, x1, y1 = int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))
            dx, dy = abs(x1 - x0), -abs(y1 - y0)
            sx = 1 if x0 < x1 else -1
            sy = 1 if y0 < y1 else -1
            err = dx + dy
            while True:
                if thick <= 1:
                    px(x0, y0, c)
                else:
                    for ox in range(thick):
                        for oy in range(thick):
                            px(x0 + ox - thick // 2, y0 + oy - thick // 2, c)
                if x0 == x1 and y0 == y1:
                    break
                e2 = 2 * err
                if e2 >= dy:
                    err += dy
                    x0 += sx
                if e2 <= dx:
                    err += dx
                    y0 += sy

        # stars / constellation pixels
        stars = [(4, 4, 0.0, C_BLUE), (11, 7, 1.4, C_WHITE), (22, 3, 2.2, C_BLUE), (29, 8, 0.7, C_STAR),
                 (50, 3, 1.9, C_WHITE), (53, 9, 3.0, C_BLUE), (34, 4, 4.1, C_STAR), (6, 9, 5.0, C_STAR),
                 (25, 11, 2.8, C_RED), (31, 12, 0.3, C_STAR)]
        for sx, sy, ph, col in stars:
            on = math.sin(2 * tw + ph) > -0.2
            px(sx, sy, col if on else C_STAR)
            if col == C_RED and on:
                px(sx, sy - 1, C_REDD)
        # faint constellation line pixels
        for (x0, y0, x1, y1) in [(4, 4, 11, 7), (11, 7, 22, 3), (50, 3, 53, 9)]:
            steps = max(abs(x1 - x0), abs(y1 - y0))
            for k in range(1, steps):
                px(x0 + (x1 - x0) * k / steps, y0 + (y1 - y0) * k / steps, C_STAR)

        # floor
        rect(0, 37, 55, 39, C_GROUND)
        rect(3, 36, 52, 36, C_BENCH2)
        rect(2, 33, 53, 35, C_BENCH)
        rect(2, 33, 53, 33, C_BLUED)

        # ---- oscilloscope / monitor (left)
        rect(4, 13, 20, 27, C_BEZEL)
        rect(4, 13, 20, 13, C_BLUED)
        rect(6, 16, 18, 25, C_SCREEN)
        for yy in (17, 21, 24):
            for xx in range(7, 18, 2):
                px(xx, yy, C_SCREEN2)
        # scrolling red sine trace on the screen
        wave = []
        for xx in range(6, 19):
            yy = 20.5 + 2.0 * math.sin((xx - 6) * 0.72 - tw * 2)
            wave.append((xx, yy))
        for i in range(len(wave) - 1):
            line(wave[i][0], wave[i][1], wave[i + 1][0], wave[i + 1][1], C_RED, 2)
        # monitor led blinking
        led_on = math.sin(2 * tw + 0.5) > 0
        px(19, 14, C_RED if led_on else C_REDD)
        # stand + base
        rect(11, 28, 12, 31, C_BENCH2)
        rect(8, 32, 15, 32, C_BENCH2)
        # antenna with blinking pixel
        px(17, 12, C_BLUED); px(17, 11, C_BLUED); px(17, 10, C_BLUED)
        ant_on = math.sin(2 * tw + 2.0) > 0
        px(17, 9, C_RED if ant_on else RED_DARK)
        if ant_on:
            px(16, 9, C_REDD); px(18, 9, C_REDD); px(17, 8, C_REDD)

        # bench cable pixels
        for xx in range(21, 40, 2):
            px(xx, 32, C_BLUED)
        px(22, 31, C_BLUED); px(23, 31, C_BLUED)

        # ---- robot arm (right)
        # base plate
        rect(40, 32, 50, 32, C_BLUED)
        rect(42, 31, 48, 31, C_BENCH2)
        rect(44, 27, 45, 30, C_WHITE)
        # blink on base
        base_on = math.sin(2 * tw + 3.1) > 0
        px(41, 32, C_RED if base_on else C_REDD)
        px(49, 32, C_BLUE)

        S = (44.5, 26.5)
        a1 = -2.25 + 0.22 * math.sin(tw)
        L1 = 13.0
        E = (S[0] + L1 * math.cos(a1), S[1] + L1 * math.sin(a1))
        a2 = -0.55 + 0.32 * math.sin(tw + 0.8)
        L2 = 10.5
        Wp = (E[0] + L2 * math.cos(a2), E[1] + L2 * math.sin(a2))
        # dark under-stroke then white links for contrast
        line(S[0], S[1], E[0], E[1], C_BG, 4)
        line(E[0], E[1], Wp[0], Wp[1], C_BG, 4)
        line(S[0], S[1], E[0], E[1], C_WHITE, 2)
        line(E[0], E[1], Wp[0], Wp[1], C_WHITE, 2)
        # joints
        for (jx, jy, big) in [(E[0], E[1], True), (Wp[0], Wp[1], False)]:
            for oy in range(-3, 4):
                for ox in range(-3, 4):
                    if abs(ox) + abs(oy) <= (2 if big else 1):
                        px(jx + ox, jy + oy, C_RED)
            px(jx, jy, C_BLUE)
        # base joint
        rect(43, 25, 46, 27, C_RED)
        px(44, 26, C_BLUE); px(45, 26, C_BLUE)
        # gripper fingers
        dx, dy = math.cos(a2), math.sin(a2)
        nx, ny = -dy, dx
        for s in (-1, 1):
            x0, y0 = Wp[0] + dx * 1.5 + nx * 1.8 * s, Wp[1] + dy * 1.5 + ny * 1.8 * s
            x1, y1 = Wp[0] + dx * 6 + nx * 3.0 * s, Wp[1] + dy * 6 + ny * 3.0 * s
            line(x0, y0, x1, y1, C_WHITE, 1)
        # little spark near the gripper every loop
        spark = math.sin(2 * tw + 1.2)
        if spark > 0.55:
            sx, sy = int(round(Wp[0] + 5)), int(round(Wp[1] - 3))
            px(sx, sy, C_RED); px(sx - 1, sy, C_REDD); px(sx + 1, sy, C_REDD); px(sx, sy - 1, C_REDD); px(sx, sy + 1, C_REDD)

        # dictionary of used colors -> runs, emit svg
        rows = []
        for yy in range(PH):
            xx = 0
            while xx < PW:
                c = g[yy][xx]
                start = xx
                while xx < PW and g[yy][xx] == c:
                    xx += 1
                if c != C_BG:
                    rows.append(f'<rect x="{start}" y="{yy}" width="{xx - start}" height="1" fill="{c}"/>')
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW} {PH}" width="{PW * SC}" height="{PH * SC}" shape-rendering="crispEdges">
  <rect width="{PW}" height="{PH}" fill="{C_BG}"/>
  {''.join(rows)}
</svg>'''

    for i in range(n):
        frames.append(build(i / n))
    write_frames("pixel", frames)


# ---------------------------------------------------------------- divider
def divider_frames(n=30):
    W, H = 1200, 17
    frames = []
    for i in range(n):
        t = i / n
        # pulse segment travels left -> right and wraps off screen
        cx = -120 + t * (W + 240)
        pulse_x0 = max(0, cx - 90)
        pulse_x1 = min(W, cx + 90)
        pulse = ""
        if pulse_x1 > pulse_x0:
            pulse = f'''
  <defs>
    <linearGradient id="pulse" x1="{pulse_x0}" y1="0" x2="{pulse_x1}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{RED}" stop-opacity="0"/>
      <stop offset="0.38" stop-color="{RED}" stop-opacity="0.85"/>
      <stop offset="0.5" stop-color="{WHITE}" stop-opacity="1"/>
      <stop offset="0.62" stop-color="{RED}" stop-opacity="0.85"/>
      <stop offset="1" stop-color="{RED}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="{pulse_x0}" y1="8.5" x2="{pulse_x1}" y2="8.5" stroke="url(#pulse)" stroke-width="3.4"/>'''
        glow = 0.55 + 0.45 * (0.5 + 0.5 * math.sin(2 * math.pi * t))
        frames.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <linearGradient id="dl" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{RED}" stop-opacity="0"/>
      <stop offset="0.06" stop-color="{RED}" stop-opacity="0.95"/>
      <stop offset="0.5" stop-color="{RED}" stop-opacity="1"/>
      <stop offset="0.94" stop-color="{RED}" stop-opacity="0.95"/>
      <stop offset="1" stop-color="{RED}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="#0B0910"/>
  <line x1="0" y1="8.5" x2="{W}" y2="8.5" stroke="url(#dl)" stroke-width="2"/>
  <line x1="556" y1="8.5" x2="584" y2="8.5" stroke="{BLUE}" stroke-opacity="{glow:.2f}" stroke-width="2.2"/>
  <line x1="616" y1="8.5" x2="644" y2="8.5" stroke="{BLUE}" stroke-opacity="{glow:.2f}" stroke-width="2.2"/>
  <rect x="594" y="2.5" width="12" height="12" transform="rotate(45 600 8.5)" fill="#0B0910" stroke="{BLUE}" stroke-width="2.2"/>
  <circle cx="600" cy="8.5" r="2.2" fill="{RED}"/>
  {pulse}
</svg>''')
    write_frames("divider", frames)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    banner_frames(48)
    window_frames(30)
    pixel_frames(30)
    divider_frames(30)
