"""Build the top banner frames (light and dark): machined steel plate, heavy stamped name and robot arm."""
import math
import os

OUT = "/tmp/reel"

TITLE_X, BASE_Y = 152.0, 192.0   # left edge and baseline of the name lettering
TITLE_W = 517.6                  # ink width of the custom "Dwij Joshi" lettering
UNDER_Y = 220.0                  # red machined rail under the name

ARM_DX, ARM_DY = -50.0, -10.0    # shift of the arm drawing to centre it
S = (1015.0, 211.0)              # shoulder (before ARM_DX)
L1, L2 = 156.0, 180.0            # upper arm, forearm
RS, RE, RW = 28.0, 25.0, 17.0
GROUND = 283.0

# "Dwij Joshi" letterforms: Anton (SIL Open Font License) outlines at 128 px,
# flipped to SVG y down and laid out from x = 0 on the title baseline.
GLYPHS = [
    {"ch": "D", "x": -4.9, "bbox": [0.0, -110.0, 54.1, 0.0], "d": "M0 0V-110H30Q42 -110 48 -103Q54 -97 54 -84V-33Q54 -17 49 -8Q43 0 30 0ZM22 -19H26Q32 -19 32 -25V-82Q32 -88 31 -89Q29 -91 25 -91H22Z"},
    {"ch": "w", "x": 58.2, "bbox": [61.2, -93.8, 144.4, 0.0], "d": "M73 0 61 -94H80L87 -43L92 -94H114L120 -43L125 -94H144L133 0H109L103 -53L97 0Z"},
    {"ch": "i", "x": 147.4, "bbox": [151.8, -118.1, 174.1, 0.0], "d": "M152 -100V-118H174V-100ZM152 0V-94H174V0Z"},
    {"ch": "j", "x": 178.5, "bbox": [180.6, -118.1, 207.8, 16.2], "d": "M185 -100V-118H208V-100ZM190 16Q183 16 181 15V0Q182 0 183 0Q184 0 185 -1Q185 -3 185 -4V-94H208V-5Q208 5 204 11Q200 16 190 16Z"},
    {"ch": "J", "x": 242.1, "bbox": [244.5, -110.0, 298.2, 1.0], "d": "M271 1Q264 1 258 -2Q252 -5 248 -10Q244 -16 244 -24V-52H266V-26Q266 -23 267 -21Q269 -19 271 -19Q276 -19 276 -25V-110H298V-28Q298 -19 295 -12Q291 -6 285 -2Q279 1 271 1Z"},
    {"ch": "o", "x": 301.8, "bbox": [305.6, -94.8, 361.6, 1.0], "d": "M334 1Q306 1 306 -28V-66Q306 -79 313 -87Q320 -95 334 -95Q347 -95 354 -87Q362 -79 362 -66V-28Q362 1 334 1ZM334 -16Q336 -16 338 -18Q339 -20 339 -23V-69Q339 -77 334 -77Q328 -77 328 -69V-23Q328 -20 330 -18Q331 -16 334 -16Z"},
    {"ch": "s", "x": 365.4, "bbox": [367.8, -94.8, 423.8, 1.0], "d": "M396 1Q368 1 368 -27V-35H390V-24Q390 -20 392 -19Q393 -17 396 -17Q400 -17 400 -24Q400 -30 398 -33Q395 -36 392 -39L380 -48Q374 -53 371 -58Q368 -62 368 -71Q368 -79 372 -84Q376 -90 382 -92Q389 -95 396 -95Q423 -95 423 -68V-66H400V-69Q400 -72 399 -75Q398 -77 395 -77Q391 -77 391 -72Q391 -67 395 -64L408 -54Q415 -50 419 -43Q424 -37 424 -26Q424 -13 416 -6Q409 1 396 1Z"},
    {"ch": "h", "x": 426.1, "bbox": [430.6, -110.0, 486.6, 0.0], "d": "M431 0V-110H454V-84Q455 -90 459 -92Q463 -95 468 -95Q478 -95 482 -89Q487 -82 487 -72V0H464V-71Q464 -74 463 -76Q461 -78 459 -78Q456 -78 455 -76Q454 -74 454 -71V0Z"},
    {"ch": "i", "x": 490.8, "bbox": [495.2, -118.1, 517.6, 0.0], "d": "M495 -100V-118H518V-100ZM495 0V-94H518V0Z"},
]

# The same outlines placed on the banner at TITLE_X, BASE_Y (for the sweep clip mask).
GLYPHS_GLOBAL = [
    "M152 192V82H182Q194 82 200 89Q206 95 206 108V159Q206 175 201 184Q195 192 182 192ZM174 173H178Q184 173 184 167V110Q184 104 183 103Q181 101 177 101H174Z",
    "M225 192 213 98H232L239 149L244 98H266L272 149L277 98H296L285 192H261L255 139L249 192Z",
    "M304 92V74H326V92ZM304 192V98H326V192Z",
    "M337 92V74H360V92ZM342 208Q335 208 333 207V192Q334 192 335 192Q336 192 337 191Q337 189 337 188V98H360V187Q360 197 356 203Q352 208 342 208Z",
    "M423 193Q416 193 410 190Q404 187 400 182Q396 176 396 168V140H418V166Q418 169 419 171Q421 173 423 173Q428 173 428 167V82H450V164Q450 173 447 180Q443 186 437 190Q431 193 423 193Z",
    "M486 193Q458 193 458 164V126Q458 113 465 105Q472 97 486 97Q499 97 506 105Q514 113 514 126V164Q514 193 486 193ZM486 176Q488 176 490 174Q491 172 491 169V123Q491 115 486 115Q480 115 480 123V169Q480 172 482 174Q483 176 486 176Z",
    "M548 193Q520 193 520 165V157H542V168Q542 172 544 173Q545 175 548 175Q552 175 552 168Q552 162 550 159Q547 156 544 153L532 144Q526 139 523 134Q520 130 520 121Q520 113 524 108Q528 102 534 100Q541 97 548 97Q575 97 575 124V126H552V123Q552 120 551 117Q550 115 547 115Q543 115 543 120Q543 125 547 128L560 138Q567 142 571 149Q576 155 576 166Q576 179 568 186Q561 193 548 193Z",
    "M583 192V82H606V108Q607 102 611 100Q615 97 620 97Q630 97 634 103Q639 110 639 120V192H616V121Q616 118 615 116Q613 114 611 114Q608 114 607 116Q606 118 606 121V192Z",
    "M647 92V74H670V92ZM647 192V98H670V192Z",
]

PALETTES = {
    "light": {
        "red": "#D81B1B", "red_hi": "#FF5A4E",
        "blue": "#1F6FEB", "blue_off": "#2C4568", "line": "#16141A",
        "cable": "#141118", "ground": "#676166", "pulse": "#FFF1EE",
        "steel": ["#FFFFFF", "#EFE9E3", "#B2AAA4", "#E2DCD6", "#9F9792", "#78716D"],
        "plate": ["#F9F6F1", "#ECE6DF", "#DBD4CD", "#C7BFB8"],
        "edge": "#17141B", "edge_hi": "#FFFFFF",
        "streak_hi": "#FFFFFF", "streak_lo": "#6B625B", "brush_hi": 1.0, "brush_lo": 0.9,
        "gear": "#3C352F", "gear_op": 0.055,
        "band": ["#9E1111", "#E02121", "#AC1212"], "band_hi": "#FF978C",
        "bowl": "#211D26", "bolt": ["#F8F5F0", "#C1B9B2", "#7E7772"],
        "shadow": "#141017", "shadow_op": 0.42,
        "ink_fill": ["#7D858E", "#3D444C", "#191D22", "#2D333A", "#101216"],
        "red_fill": ["#FF8172", "#F1372D", "#CD1818", "#A60F0F", "#7A0A0A"],
        "t_outline": "#15121A", "t_outline_w": 5.6,
        "glow": "#E02222", "ambient": 0.10, "ambient_amp": 0.05, "title_glow": 0.85,
        "hot_steel": "#FF9C8C", "hot_red": "#FFF2E8",
        "flash_steel": 0.85, "flash_red": 0.95, "sweep_op": 0.58,
        "cap": ["#FFFFFF", "#D3CBC5", "#8E8782"],
        "bar": ["#FF8A7C", "#EE2E29", "#9C0F0F"],
    },
    "dark": {
        "red": "#FF4038", "red_hi": "#FF7A6C",
        "blue": "#58A6FF", "blue_off": "#2A4A73", "line": "#08070B",
        "cable": "#0E0C12", "ground": "#7A7380", "pulse": "#FFF4F0",
        "steel": ["#FFFFFF", "#F2ECE6", "#BDB5AF", "#E8E2DC", "#A8A09B", "#827B77"],
        "plate": ["#322E3A", "#25212C", "#1A1820", "#110F16"],
        "edge": "#443E4C", "edge_hi": "#8A8291",
        "streak_hi": "#FFFFFF", "streak_lo": "#000000", "brush_hi": 0.5, "brush_lo": 1.7,
        "gear": "#EDE7E1", "gear_op": 0.045,
        "band": ["#B41212", "#EF2727", "#B81414"], "band_hi": "#FF9488",
        "bowl": "#0C0A11", "bolt": ["#E3DDD7", "#9A938E", "#544E52"],
        "shadow": "#000000", "shadow_op": 0.55,
        "ink_fill": ["#FFFFFF", "#F1EBE5", "#CFC7C1", "#A49C97", "#7A736F"],
        "red_fill": ["#FFA08F", "#FF4A3E", "#E32323", "#BD1616", "#8B0D0D"],
        "t_outline": "#0B0A0E", "t_outline_w": 5.6,
        "glow": "#FF332B", "ambient": 0.22, "ambient_amp": 0.11, "title_glow": 1.0,
        "hot_steel": "#FFE4D8", "hot_red": "#FFF6EE",
        "flash_steel": 0.9, "flash_red": 0.95, "sweep_op": 0.56,
        "cap": ["#FFFFFF", "#CFC7C1", "#807A76"],
        "bar": ["#FF8A7C", "#F03030", "#B81414"],
    },
}

_BACKDROP = {}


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


def gear_path(cx, cy, R, teeth, tooth_h, bore, ring_r, ring_n, hole_r):
    pts = []
    step = 2 * math.pi / teeth
    for k in range(teeth):
        a = k * step
        for da, rr in ((-0.30 * step, R - tooth_h), (-0.17 * step, R), (0.17 * step, R), (0.30 * step, R - tooth_h)):
            ang = a + da
            pts.append(f"{cx + rr * math.sin(ang):.1f} {cy - rr * math.cos(ang):.1f}")
    d = "M" + " L".join(pts) + " Z"
    d += f" M {cx - bore:.1f} {cy:.1f} A {bore} {bore} 0 1 0 {cx + bore:.1f} {cy:.1f} A {bore} {bore} 0 1 0 {cx - bore:.1f} {cy:.1f} Z"
    for k in range(ring_n):
        ang = math.radians(k * 360.0 / ring_n + 18)
        hx = cx + ring_r * math.cos(ang)
        hy = cy + ring_r * math.sin(ang)
        d += f" M {hx - hole_r:.1f} {hy:.1f} A {hole_r} {hole_r} 0 1 0 {hx + hole_r:.1f} {hy:.1f} A {hole_r} {hole_r} 0 1 0 {hx - hole_r:.1f} {hy:.1f} Z"
    return d


def bolt_svg(cx, cy, r, P):
    hexpts = []
    for k in range(6):
        a = math.radians(60 * k + 30)
        hexpts.append(f"{cx + r * 0.50 * math.cos(a):.1f},{cy + r * 0.50 * math.sin(a):.1f}")
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#bolt)" stroke="{P["edge"]}" stroke-width="1.4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.68:.1f}" fill="none" stroke="{P["band_hi"]}" stroke-opacity="0.35" stroke-width="0.9"/>'
            f'<polygon points="{" ".join(hexpts)}" fill="{P["shadow"]}" opacity="0.9"/>')


def backdrop_svg(name, P):
    if name in _BACKDROP:
        return _BACKDROP[name]
    streak = []
    y = 12.0
    i = 0
    while y < 290:
        if i % 3 == 0:
            a = (0.05 + 0.045 * ((int(y) * 7) % 11) / 11.0) * P["brush_lo"]
            streak.append(f'<line x1="8" y1="{y:.0f}" x2="1192" y2="{y:.0f}" stroke="{P["streak_lo"]}" stroke-opacity="{min(a, 0.30):.3f}" stroke-width="1"/>')
        else:
            a = (0.05 + 0.14 * ((int(y) * 13) % 17) / 17.0) * P["brush_hi"]
            streak.append(f'<line x1="8" y1="{y:.0f}" x2="1192" y2="{y:.0f}" stroke="{P["streak_hi"]}" stroke-opacity="{min(a, 0.26):.3f}" stroke-width="{(1.2 if i % 2 else 0.8)}"/>')
        y += 3.0
        i += 1

    gear1 = gear_path(404, 150, 124, 22, 15, 50, 84, 6, 11)
    gear2 = gear_path(236, 244, 46, 12, 7, 15, 30, 5, 4.5)
    gear3 = gear_path(1012, 62, 34, 10, 6, 10, 21, 4, 3.6)  # behind arm shoulder, reads as machine detail

    slashes = []
    for k in range(3):
        sx = 1086 + k * 17
        slashes.append(f'<rect x="{sx}" y="9" width="7" height="19" fill="url(#slash)" opacity="0.9" transform="skewX(-24)" transform-origin="{sx + 3.5} 18"/>')

    bolts = "".join(bolt_svg(x, y, 7.5, P) for x, y in ((36, 48), (1164, 48), (36, 264), (1164, 264)))

    svg = f'''
  <g clip-path="url(#plateclip)">
    <rect x="8" y="8" width="1184" height="284" fill="url(#pb)"/>
    {''.join(streak)}
    <path d="{gear1}" fill="{P["gear"]}" fill-rule="evenodd" opacity="{P["gear_op"]}"/>
    <path d="{gear2}" fill="{P["gear"]}" fill-rule="evenodd" opacity="{P["gear_op"] * 1.15:.3f}"/>
    <path d="{gear3}" fill="{P["gear"]}" fill-rule="evenodd" opacity="{P["gear_op"] * 0.9:.3f}"/>
    <rect x="8" y="8" width="1184" height="21" fill="url(#rb)"/>
    <rect x="8" y="9.4" width="1184" height="2" fill="{P["band_hi"]}" opacity="0.55"/>
    <rect x="8" y="27.4" width="1184" height="2.6" fill="{P["shadow"]}" opacity="0.6"/>
    {''.join(slashes)}
    <rect x="8" y="283" width="1184" height="9" fill="{P["bowl"]}"/>
    <rect x="8" y="283" width="1184" height="2.3" fill="{P["red"]}"/>
    <rect x="8" y="285.6" width="1184" height="1" fill="{P["band_hi"]}" opacity="0.28"/>
    <ellipse cx="965" cy="274" rx="132" ry="9" fill="{P["shadow"]}" opacity="{0.10 if name == "light" else 0.20}"/>
    <ellipse cx="965" cy="274" rx="100" ry="6.5" fill="{P["shadow"]}" opacity="{0.30 if name == "light" else 0.55}"/>
  </g>
  <rect x="8" y="8" width="1184" height="284" rx="22" fill="none" stroke="{P["edge"]}" stroke-width="3.2"/>
  <rect x="11.2" y="11.2" width="1177.6" height="277.6" rx="19.6" fill="none" stroke="{P["edge_hi"]}" stroke-opacity="0.38" stroke-width="1.1"/>
  {bolts}'''
    _BACKDROP[name] = svg
    return svg


def underline_svg(t, P):
    if t < 0.19 or t >= 0.975:
        return ""
    if t < 0.43:
        s = (t - 0.19) / 0.24
        p = 1 - (1 - s) ** 3
    elif t < 0.885:
        p = 1.0
    else:
        s = (t - 0.885) / 0.085
        p = 1 - s * s
    if p <= 0.004:
        return ""
    x0 = TITLE_X
    xe = x0 + TITLE_W * p
    w = max(0.0, xe - x0)
    out = [
        f'<line x1="{x0:.1f}" y1="{UNDER_Y}" x2="{xe:.1f}" y2="{UNDER_Y}" stroke="{P["glow"]}" stroke-width="14" stroke-opacity="0.16" stroke-linecap="round"/>',
        f'<rect x="{x0:.1f}" y="{UNDER_Y - 3.4:.1f}" width="{w:.1f}" height="9.6" rx="2.6" fill="{P["shadow"]}" opacity="0.45"/>',
        f'<rect x="{x0:.1f}" y="{UNDER_Y - 5.0:.1f}" width="{w:.1f}" height="9.6" rx="2.6" fill="url(#ubar)"/>',
    ]
    if w > 6:
        out.append(f'<rect x="{x0 + 2:.1f}" y="{UNDER_Y - 3.9:.1f}" width="{w - 4:.1f}" height="1.8" rx="0.9" fill="{P["band_hi"]}" opacity="0.55"/>')

    def clamp(cx):
        return (f'<rect x="{cx - 4.6:.1f}" y="{UNDER_Y - 11.5:.1f}" width="9.2" height="23" rx="2.4" fill="url(#cap)" stroke="{P["t_outline"]}" stroke-width="1.5"/>'
                f'<rect x="{cx - 1.4:.1f}" y="{UNDER_Y - 6.0:.1f}" width="2.8" height="12" rx="1.4" fill="{P["red"]}"/>')

    if p > 0.02:
        out.append(clamp(x0))
    if p < 0.985:
        out.append(f'<circle cx="{xe:.1f}" cy="{UNDER_Y}" r="11.5" fill="{P["glow"]}" opacity="0.30"/>')
        out.append(f'<circle cx="{xe:.1f}" cy="{UNDER_Y}" r="3.0" fill="{P["hot_red"]}"/>')
    out.append(clamp(xe))
    return "\n  ".join(out)


def title_svg(t, tw, P):
    """Return (clip defs, title body) for the stamping, glowing, sweeping name."""
    breath = 0.5 - 0.5 * math.cos(tw)
    tglow = P["title_glow"] * (0.72 + 0.28 * breath)
    cdefs = []
    body = []
    for i, g in enumerate(GLYPHS):
        start = i * 0.019 - 0.008
        u = (t - start) / 0.078
        ex = (t - (0.885 + i * 0.007)) / 0.036
        if u <= 0.0 or ex >= 1.0:
            continue
        uu = min(1.0, u)
        e = 1.0 - (1.0 - uu) ** 3
        dy = (1.0 - e) * 12.0 - 9.0 * (max(0.0, ex) ** 2)
        op = 1.0 if ex <= 0 else max(0.0, 1.0 - ex * ex)
        x0, y0, x1, y1 = g["bbox"]
        ytop, ybot = y0 - 12.0, y1 + 12.0
        H = ybot - ytop
        yb = ybot - H * e
        cid = f"rv{i}"
        cdefs.append(f'<clipPath id="{cid}"><rect x="{TITLE_X + x0 - 8:.1f}" y="{BASE_Y + dy + yb:.1f}" width="{x1 - x0 + 16:.1f}" height="{ybot - yb + 4:.1f}"/></clipPath>')
        is_red = i >= 4
        fid = "fred" if is_red else "fink"
        hot = P["hot_red"] if is_red else P["hot_steel"]
        ref = f'xlink:href="#gl{i}"'

        layers = []
        # breathing red heat halo
        if is_red:
            for sw, so in ((19.0, 0.055), (11.0, 0.090), (5.5, 0.150)):
                layers.append(f'<use {ref} fill="none" stroke="{P["glow"]}" stroke-width="{sw}" stroke-opacity="{min(0.95, so * tglow):.3f}" stroke-linejoin="round"/>')
        else:
            for sw, so in ((11.0, 0.035), (5.5, 0.060)):
                layers.append(f'<use {ref} fill="none" stroke="{P["glow"]}" stroke-width="{sw}" stroke-opacity="{min(0.95, so * tglow):.3f}" stroke-linejoin="round"/>')
        # machined extrusion shadow
        layers.append(f'<use {ref} transform="translate(4.8 5.6)" fill="{P["shadow"]}" opacity="{P["shadow_op"]}"/>')
        layers.append(f'<use {ref} transform="translate(2.2 2.6)" fill="{P["shadow"]}" opacity="{P["shadow_op"] * 1.15:.2f}"/>')
        # dark keyline, gradient fill, bevel light
        layers.append(f'<use {ref} fill="{P["t_outline"]}" stroke="{P["t_outline"]}" stroke-width="{P["t_outline_w"]}" stroke-linejoin="round"/>')
        layers.append(f'<use {ref} fill="url(#{fid})"/>')
        layers.append(f'<use {ref} fill="url(#tbev)"/>')
        # red hot ignition flash while stamping
        if uu < 1.0:
            flash = (1.0 - uu) ** 2 * (P["flash_red"] if is_red else P["flash_steel"])
            layers.append(f'<use {ref} fill="{hot}" opacity="{flash:.3f}"/>')
            # glowing wipe edge at the moving reveal line
            cdefs.append(f'<clipPath id="ed{i}"><rect x="{x0 - 6:.1f}" y="{yb:.1f}" width="{x1 - x0 + 12:.1f}" height="5.4"/></clipPath>')
            layers.append(f'<use {ref} fill="{hot}" clip-path="url(#ed{i})" opacity="0.95"/>')

        body.append(f'''  <g clip-path="url(#{cid})" opacity="{op:.3f}">
    <g transform="translate({TITLE_X} {BASE_Y + dy:.2f})">
      {''.join(layers)}
    </g>
  </g>''')

    # light sweep across the finished letters
    psw = (t - 0.42) / 0.24
    if 0.0 < psw < 1.0:
        ease = psw * psw * (3 - 2 * psw)
        sx = TITLE_X - 140.0 + (TITLE_W + 280.0) * ease
        paths = "".join(f'<path d="{d}"/>' for d in GLYPHS_GLOBAL)
        cdefs.append(f'<clipPath id="tsweep">{paths}</clipPath>')
        body.append(f'''  <g clip-path="url(#tsweep)" opacity="{P["sweep_op"]}">
    <g transform="translate({sx:.1f} 0) skewX(-20)">
      <rect x="-48" y="30" width="96" height="245" fill="url(#sheen)"/>
    </g>
  </g>''')
    return "\n".join(cdefs), "\n".join(body)


def frame(t, P, name="light"):
    tw = 2 * math.pi * t
    red, red_hi = P["red"], P["red_hi"]
    blue, blue_off, line = P["blue"], P["blue_off"], P["line"]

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

    breath = 0.5 - 0.5 * math.cos(tw)
    ambient_op = P["ambient"] + P["ambient_amp"] * breath
    clip_defs, title_body = title_svg(t, tw, P)
    underline = underline_svg(t, P)

    def stops(colors, offsets=None):
        if offsets is None:
            n = len(colors)
            offsets = [i / (n - 1) for i in range(n)]
        return "".join(f'<stop offset="{o:.2f}" stop-color="{c}"/>' for o, c in zip(offsets, colors))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1200 300" width="1200" height="300">
  <defs>
    <clipPath id="plateclip"><rect x="8" y="8" width="1184" height="284" rx="22"/></clipPath>
    <linearGradient id="pb" x1="0" y1="8" x2="0" y2="292" gradientUnits="userSpaceOnUse">{stops(P["plate"], [0, 0.34, 0.68, 1])}</linearGradient>
    <linearGradient id="rb" x1="8" y1="0" x2="1192" y2="0" gradientUnits="userSpaceOnUse">{stops(P["band"], [0, 0.5, 1])}</linearGradient>
    <linearGradient id="slash" x1="0" y1="0" x2="1" y2="0">{stops(P["steel"][::2], [0, 0.5, 1])}</linearGradient>
    <radialGradient id="bolt" cx="0.36" cy="0.28" r="0.85">{stops(P["bolt"], [0, 0.58, 1])}</radialGradient>
    <radialGradient id="glowg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{P["glow"]}" stop-opacity="1"/><stop offset="0.5" stop-color="{P["glow"]}" stop-opacity="0.5"/><stop offset="1" stop-color="{P["glow"]}" stop-opacity="0"/></radialGradient>
    <linearGradient id="s1" x1="0" y1="-21" x2="0" y2="21" gradientUnits="userSpaceOnUse">{steel_stops}</linearGradient>
    <linearGradient id="s2" x1="0" y1="-16" x2="0" y2="16" gradientUnits="userSpaceOnUse">{steel_stops}</linearGradient>
    <linearGradient id="sj" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5F2EE"/><stop offset="0.5" stop-color="#CFC7C1"/><stop offset="1" stop-color="#8B8480"/></linearGradient>
    <linearGradient id="r1" x1="0" y1="-21" x2="0" y2="21" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FF6D61"/><stop offset="0.26" stop-color="#ED2B2B"/><stop offset="0.52" stop-color="#BD1515"/><stop offset="0.7" stop-color="#E03333"/><stop offset="1" stop-color="#850E0E"/></linearGradient>
    <linearGradient id="d1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A424E"/><stop offset="0.45" stop-color="#27222C"/><stop offset="1" stop-color="#100E14"/></linearGradient>
    <linearGradient id="d2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B3540"/><stop offset="0.4" stop-color="#221E27"/><stop offset="1" stop-color="#0F0D13"/></linearGradient>
    <radialGradient id="j1" cx="0.36" cy="0.28" r="0.85"><stop offset="0" stop-color="#514957"/><stop offset="0.45" stop-color="#2A242F"/><stop offset="1" stop-color="#110F15"/></radialGradient>
    <radialGradient id="c1" cx="0.36" cy="0.28" r="0.8"><stop offset="0" stop-color="#FFFFFF"/><stop offset="0.55" stop-color="#DCD6D0"/><stop offset="1" stop-color="#9C948F"/></radialGradient>
    <linearGradient id="fink" x1="0" y1="-124" x2="0" y2="18" gradientUnits="userSpaceOnUse">{stops(P["ink_fill"], [0, 0.25, 0.6, 0.82, 1])}</linearGradient>
    <linearGradient id="fred" x1="0" y1="-124" x2="0" y2="18" gradientUnits="userSpaceOnUse">{stops(P["red_fill"], [0, 0.26, 0.58, 0.82, 1])}</linearGradient>
    <linearGradient id="tbev" x1="0" y1="-124" x2="0" y2="18" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.42"/><stop offset="0.32" stop-color="#FFFFFF" stop-opacity="0.09"/><stop offset="0.56" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="1" stop-color="#000000" stop-opacity="0.18"/></linearGradient>
    <linearGradient id="ubar" x1="{TITLE_X}" y1="0" x2="{TITLE_X + TITLE_W}" y2="0" gradientUnits="userSpaceOnUse">{stops(P["bar"], [0, 0.5, 1])}</linearGradient>
    <linearGradient id="cap" x1="0" y1="0" x2="1" y2="0">{stops(P["cap"], [0, 0.45, 1])}</linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.41" stop-color="#FFFFFF" stop-opacity="0.70"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.90"/><stop offset="0.59" stop-color="#FFFFFF" stop-opacity="0.70"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
    {''.join(f'<path id="gl{i}" d="{g["d"]}"/>' for i, g in enumerate(GLYPHS))}
    {clip_defs}
  </defs>

  {backdrop_svg(name, P)}

  <ellipse cx="{TITLE_X + 258}" cy="152" rx="330" ry="92" fill="url(#glowg)" opacity="{ambient_op:.3f}"/>

  <g transform="translate({ARM_DX} {ARM_DY})">
    <g fill="none" stroke="{P["ground"]}" stroke-linecap="round">
      <line x1="890" y1="{GROUND}" x2="1140" y2="{GROUND}" stroke-width="1.5"/>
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

  {title_body}
  {underline}
</svg>'''


def banner_frames(n=48):
    for name, P in PALETTES.items():
        write_frames("banner_" + name, [frame(i / n, P, name) for i in range(n)])


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    banner_frames(48)
