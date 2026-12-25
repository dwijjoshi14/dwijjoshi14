"""Build the animated top banner frames: name plate plus a mechanical red/white robot arm."""
import math
import os

OUT = "/tmp/reel"

RED = "#FF2E2E"
RED_DEEP = "#D81B1B"
WHITE = "#F4F0EC"
MUTED = "#A49A9B"
DISP = "Barlow"
COND = "Barlow Condensed"
MONO = "Share Tech Mono"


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
    """Curve through a list of (x, y) points using quadratic midpoints."""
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
    W, H = 1200, 340
    frames = []

    # mechanical geometry
    S = (1030.0, 266.0)      # shoulder
    L1, L2 = 120.0, 142.0    # upper arm, forearm
    GROUND = 318.0

    # rotary degree dial behind the arm
    DCX, DCY, DR = 1030.0, 168.0, 128.0

    def bolt_ring(radius, count, br, phase=0.0, fill="#8A8287"):
        out = []
        for k in range(count):
            x, y = pol(0, 0, phase + k * 360.0 / count, radius)
            out.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{br}" fill="{fill}" '
                f'stroke="#0B0A0D" stroke-width="0.7"/>'
            )
        return "".join(out)

    # static dial ticks: every 10 degrees, every third longer
    ticks = []
    for deg in range(0, 360, 30):
        x0, y0 = pol(DCX, DCY, deg, DR - 10)
        x1, y1 = pol(DCX, DCY, deg, DR)
        ticks.append(
            f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" '
            f'stroke="{WHITE}" stroke-opacity="0.16" stroke-width="1.4"/>'
        )
    for deg in range(0, 360, 10):
        if deg % 30 == 0:
            continue
        x0, y0 = pol(DCX, DCY, deg, DR - 5)
        x1, y1 = pol(DCX, DCY, deg, DR)
        ticks.append(
            f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" '
            f'stroke="{WHITE}" stroke-opacity="0.09" stroke-width="1"/>'
        )
    ticks_svg = "".join(ticks)
    arc_r = DR - 5
    arc_len = 2 * math.pi * arc_r
    arc_dash = arc_len / 8.0  # 45 degree arcs, two opposite

    def joint(cx, cy, R, bolts, brot, hub, hubw, cap, bolt_r, br):
        return f'''
  <g transform="translate({cx:.2f} {cy:.2f})">
    <circle r="{R}" fill="url(#joint)" stroke="{WHITE}" stroke-opacity="0.62" stroke-width="1.6"/>
    <circle r="{R - 4.6}" fill="none" stroke="#0B0A0D" stroke-opacity="0.7" stroke-width="1.1"/>
    {bolt_ring(bolt_r, bolts, br, brot)}
    <circle r="{hub}" fill="#131015" stroke="{RED}" stroke-width="{hubw}"/>
    <circle r="{cap}" fill="url(#caps)" stroke="#0B0A0D" stroke-width="0.8"/>
  </g>'''

    def frame(t):
        tw = 2 * math.pi * t
        a1 = -76.0 + 3.2 * math.sin(tw)
        a2 = 194.0 + 6.5 * math.sin(tw - 0.55)
        a3 = 197.0 + 11.0 * math.sin(tw - 1.05)
        gap = 6.4 + 1.9 * math.sin(2 * tw + 0.5)
        dial_rot = 180.0 * t

        E = pol(S[0], S[1], a1, L1)
        Wp = pol(E[0], E[1], a2, L2)
        d1 = (math.cos(math.radians(a1)), math.sin(math.radians(a1)))
        n1 = (-d1[1], d1[0])          # outer side of the upper arm
        d2 = (math.cos(math.radians(a2)), math.sin(math.radians(a2)))
        n2 = (-d2[1], d2[0])          # upper side of the forearm

        def along(base, d, n, u, v):
            return (base[0] + d[0] * u + n[0] * v, base[1] + d[1] * u + n[1] * v)

        # cable dress pack routed from the waist along the arm to the wrist
        hose_pts = [
            (1046.0, 283.0),
            along(S, d1, n1, 26, 20.5),
            along(S, d1, n1, 66, 23.5),
            along(E, d1, n1, -22, 21.5),
            along(E, d2, n2, 27, -19.5),
            along(E, d2, n2, 86, -18.0),
            along(Wp, d2, n2, -22, -13.5),
            along(Wp, d2, n2, -2, -6),
        ]
        hose_d = smooth_path(hose_pts)

        dial = f'''
  <g>
    <circle cx="{DCX}" cy="{DCY}" r="{DR}" fill="none" stroke="{WHITE}" stroke-opacity="0.07" stroke-width="1.2"/>
    <circle cx="{DCX}" cy="{DCY}" r="{DR - 24}" fill="none" stroke="{WHITE}" stroke-opacity="0.045" stroke-width="1"/>
    {ticks_svg}
    <circle cx="{DCX}" cy="{DCY}" r="{arc_r}" fill="none" stroke="{RED}" stroke-opacity="0.5" stroke-width="2.2"
      stroke-dasharray="{arc_dash:.2f} {arc_dash * 3:.2f}" transform="rotate({dial_rot:.2f} {DCX} {DCY})"/>
  </g>'''

        base = f'''
  <ellipse cx="{S[0]}" cy="{GROUND + 2}" rx="84" ry="6" fill="#000000" opacity="0.55"/>
  <path d="M 978 306 L 990 286 L 1070 286 L 1082 306 Z" fill="url(#dark)" stroke="{WHITE}" stroke-opacity="0.5" stroke-width="1.4" stroke-linejoin="round"/>
  <line x1="997" y1="300" x2="1063" y2="300" stroke="{WHITE}" stroke-opacity="0.16" stroke-width="1"/>
  <rect x="1018" y="290.5" width="24" height="4.2" rx="1.2" fill="{RED_DEEP}"/>
  <circle cx="999" cy="296.5" r="2.3" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.8"/>
  <circle cx="1061" cy="296.5" r="2.3" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.8"/>
  <rect x="1005" y="262" width="50" height="26" rx="5" fill="url(#dark)" stroke="{WHITE}" stroke-opacity="0.5" stroke-width="1.3"/>
  <rect x="1007.5" y="271.5" width="45" height="4" rx="1" fill="{RED_DEEP}"/>
  <line x1="1010" y1="281" x2="1050" y2="281" stroke="{WHITE}" stroke-opacity="0.14" stroke-width="1"/>
  <rect x="960" y="305" width="140" height="13" rx="2.5" fill="url(#dark)" stroke="{WHITE}" stroke-opacity="0.5" stroke-width="1.4"/>
  <rect x="964" y="310.5" width="132" height="2.6" fill="{RED_DEEP}"/>
  <circle cx="972" cy="314" r="2.2" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.8"/>
  <circle cx="1088" cy="314" r="2.2" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.8"/>
  <circle cx="990" cy="308" r="1.7" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.7"/>
  <circle cx="1070" cy="308" r="1.7" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.7"/>
  <line x1="880" y1="{GROUND}" x2="1180" y2="{GROUND}" stroke="{WHITE}" stroke-opacity="0.10" stroke-width="1"/>'''

        arm1 = f'''
  <g transform="translate({S[0]} {S[1]}) rotate({a1:.2f})">
    <polygon points="4,-19 114,-13.5 114,13.5 4,19" fill="url(#metal)" stroke="#0B0A0D" stroke-width="1.5" stroke-linejoin="round"/>
    <polygon points="14,-17.7 20,-17.2 20,17.2 14,17.7" fill="{RED_DEEP}"/>
    <rect x="30" y="-8.4" width="64" height="16.8" rx="4" fill="#1B171D" stroke="#0B0A0D" stroke-width="1"/>
    <rect x="39" y="-4.2" width="18" height="8.4" rx="2" fill="#0B0A0D" stroke="{WHITE}" stroke-opacity="0.14" stroke-width="1"/>
    <rect x="66" y="-3.3" width="18" height="6.6" rx="2" fill="#0B0A0D" stroke="{WHITE}" stroke-opacity="0.14" stroke-width="1"/>
    <line x1="100" y1="-12.6" x2="100" y2="12.6" stroke="{WHITE}" stroke-opacity="0.22" stroke-width="1"/>
    <circle cx="24" cy="-13.6" r="2.1" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.8"/>
    <circle cx="24" cy="13.6" r="2.1" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.8"/>
  </g>'''

        arm2 = f'''
  <g transform="translate({E[0]:.2f} {E[1]:.2f}) rotate({a2:.2f})">
    <polygon points="0,-14.5 138,-10.5 138,10.5 0,14.5" fill="url(#metal2)" stroke="#0B0A0D" stroke-width="1.5" stroke-linejoin="round"/>
    <polygon points="19,-13.4 24.5,-12.9 24.5,12.9 19,13.4" fill="{RED_DEEP}"/>
    <rect x="34" y="-6.4" width="82" height="12.8" rx="3.6" fill="#1B171D" stroke="#0B0A0D" stroke-width="1"/>
    <rect x="43" y="-3.2" width="26" height="6.4" rx="1.8" fill="#0B0A0D" stroke="{WHITE}" stroke-opacity="0.14" stroke-width="1"/>
    <rect x="76" y="-3.2" width="26" height="6.4" rx="1.8" fill="#0B0A0D" stroke="{WHITE}" stroke-opacity="0.14" stroke-width="1"/>
    <line x1="124" y1="-9.8" x2="124" y2="9.8" stroke="{WHITE}" stroke-opacity="0.22" stroke-width="1"/>
    <circle cx="13" cy="-10.2" r="2" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.8"/>
    <circle cx="13" cy="10.2" r="2" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.8"/>
  </g>'''

        def jaw():
            return f'''
      <polygon points="35.5,14.2 60,14.2 67,11.6 67,{gap:.2f} 35.5,{gap:.2f}" fill="url(#steel)" stroke="#0B0A0D" stroke-width="1.3" stroke-linejoin="round"/>
      <rect x="42" y="{gap - 2.0:.2f}" width="21" height="2.0" fill="{RED}"/>
      <line x1="39" y1="{gap + 3.4:.2f}" x2="58" y2="{gap + 3.4:.2f}" stroke="{WHITE}" stroke-opacity="0.35" stroke-width="0.9"/>'''

        grip = f'''
  <g transform="translate({Wp[0]:.2f} {Wp[1]:.2f}) rotate({a3:.2f})">
    <rect x="13" y="-8.6" width="8" height="17.2" rx="1.6" fill="#2A252C" stroke="{WHITE}" stroke-opacity="0.4" stroke-width="1.1"/>
    <rect x="21" y="-12.4" width="15" height="24.8" rx="3" fill="url(#dark)" stroke="{WHITE}" stroke-opacity="0.5" stroke-width="1.3"/>
    <rect x="24.6" y="-11.6" width="2.6" height="23.2" fill="{RED_DEEP}"/>
    <circle cx="32.6" cy="-8.4" r="1.5" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.6"/>
    <circle cx="32.6" cy="8.4" r="1.5" fill="#6C656B" stroke="#0B0A0D" stroke-width="0.6"/>
    {jaw()}
    <g transform="scale(1 -1)">{jaw()}</g>
  </g>'''

        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#16131A"/><stop offset="0.55" stop-color="#0B0A0D"/><stop offset="1" stop-color="#070608"/>
    </linearGradient>
    <radialGradient id="rglow" cx="0.08" cy="1.05" r="0.75">
      <stop offset="0" stop-color="{RED_DEEP}" stop-opacity="0.30"/><stop offset="0.5" stop-color="{RED_DEEP}" stop-opacity="0.06"/><stop offset="1" stop-color="{RED_DEEP}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="rglow2" cx="0.86" cy="0.35" r="0.45">
      <stop offset="0" stop-color="{RED_DEEP}" stop-opacity="0.14"/><stop offset="1" stop-color="{RED_DEEP}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{RED}" stop-opacity="0"/><stop offset="0.07" stop-color="{RED}"/><stop offset="0.7" stop-color="#D81B1B"/><stop offset="1" stop-color="#D81B1B" stop-opacity="0.35"/>
    </linearGradient>
    <linearGradient id="metal" x1="0" y1="-19" x2="0" y2="19" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FDFBF8"/><stop offset="0.24" stop-color="#E9E3DD"/><stop offset="0.5" stop-color="#B6AEA8"/><stop offset="0.64" stop-color="#DCD6D0"/><stop offset="0.84" stop-color="#A09893"/><stop offset="1" stop-color="#7A736F"/>
    </linearGradient>
    <linearGradient id="metal2" x1="0" y1="-15" x2="0" y2="15" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FDFBF8"/><stop offset="0.24" stop-color="#E9E3DD"/><stop offset="0.5" stop-color="#B6AEA8"/><stop offset="0.64" stop-color="#DCD6D0"/><stop offset="0.84" stop-color="#A09893"/><stop offset="1" stop-color="#7A736F"/>
    </linearGradient>
    <linearGradient id="steel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#F1ECE7"/><stop offset="0.55" stop-color="#C9C1BB"/><stop offset="1" stop-color="#8F8782"/>
    </linearGradient>
    <linearGradient id="dark" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3A343C"/><stop offset="0.45" stop-color="#201C22"/><stop offset="1" stop-color="#0E0C10"/>
    </linearGradient>
    <radialGradient id="joint" cx="0.38" cy="0.3" r="0.8">
      <stop offset="0" stop-color="#443D45"/><stop offset="0.45" stop-color="#241F26"/><stop offset="1" stop-color="#100E12"/>
    </radialGradient>
    <radialGradient id="caps" cx="0.36" cy="0.3" r="0.8">
      <stop offset="0" stop-color="#FFFFFF"/><stop offset="0.55" stop-color="#D9D3CD"/><stop offset="1" stop-color="#9C948F"/>
    </radialGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#rglow)"/>
  <rect width="{W}" height="{H}" fill="url(#rglow2)"/>
  <rect x="0" y="0" width="{W}" height="2.5" fill="url(#rule)"/>
  <rect x="0" y="{H - 1}" width="{W}" height="1" fill="{WHITE}" fill-opacity="0.08"/>

  <g fill="none" stroke="{WHITE}" stroke-opacity="0.16" stroke-width="1.5">
    <path d="M18 44 V18 H44"/><path d="M1156 18 H1182 V44"/>
    <path d="M18 296 V322 H44"/><path d="M1156 322 H1182 V296"/>
  </g>

  {dial}
  {base}
  <path d="{hose_d}" fill="none" stroke="#070608" stroke-opacity="0.92" stroke-width="7.6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="{hose_d}" fill="none" stroke="{RED_DEEP}" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="{hose_d}" fill="none" stroke="{RED}" stroke-opacity="0.5" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>
  {arm1}
  {arm2}
  {joint(S[0], S[1], 25.0, 10, 18.0, 12.0, 3.0, 5.0, 17.2, 1.75)}
  {joint(E[0], E[1], 22.0, 8, 22.5, 10.2, 2.6, 4.2, 14.2, 1.75)}
  {joint(Wp[0], Wp[1], 15.5, 6, 30.0, 6.2, 2.0, 2.9, 9.6, 1.3)}
  {grip}

  <rect x="64" y="50" width="8" height="8" fill="{RED}"/>
  <text x="82" y="59" font-family="{MONO}" font-size="12.5" letter-spacing="2.2" fill="{WHITE}" fill-opacity="0.84">MECHATRONICS ENGINEERING &#183; TORONTO METROPOLITAN UNIVERSITY</text>

  <text x="62" y="172" font-family="{COND}" font-size="134" font-weight="700" letter-spacing="1.5" fill="{WHITE}">DWIJ <tspan fill="{RED}">JOSHI</tspan></text>

  <rect x="64" y="203" width="5" height="32" fill="{RED}"/>
  <text x="84" y="228" font-family="{DISP}" font-size="27" font-weight="600" fill="{WHITE}">I build embedded firmware and control systems.</text>

  <text x="64" y="294" font-family="{MONO}" font-size="12.5" letter-spacing="1.1" fill="{MUTED}">TORONTO, ON<tspan fill="{RED}">  &#183;  </tspan>OPEN TO SUMMER 2027 (MAY&#8211;AUG)<tspan fill="{RED}">  &#183;  </tspan><tspan fill="{WHITE}" fill-opacity="0.85">DWIJOSHI14.GITHUB.IO</tspan></text>

  <text x="1142" y="333" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="1.8" fill="{WHITE}" fill-opacity="0.34">FIG. 01 &#183; ROBOT ARM</text>
</svg>'''

    for i in range(n):
        frames.append(frame(i / n))
    write_frames("banner", frames)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    banner_frames(48)
