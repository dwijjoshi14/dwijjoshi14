"""Build animated current-year contribution grid frames (light + dark) from the public GitHub contributions page."""
import datetime
import os
import re
import urllib.request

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


def fetch_contributions(username="dwijjoshi14"):
    today = datetime.datetime.now(datetime.timezone.utc).date()
    year = today.year
    url = f"https://github.com/users/{username}/contributions?from={year}-01-01&to={year}-12-31"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (profile-readme-assets)"})
    page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
    cells = [
        (d, int(level))
        for d, level in re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', page)
    ]
    cells = [
        (d, level)
        for d, level in cells
        if d.startswith(str(year)) and datetime.date.fromisoformat(d) <= today
    ]
    if not cells:
        raise RuntimeError("no contribution cells found for the current year")
    m = re.search(r"([\d,]+)\s+contributions?\s+in\s+" + str(year), page)
    if m:
        total = int(m.group(1).replace(",", ""))
    else:
        counts = [int(n.replace(",", "")) for n in re.findall(r"([\d,]+)\s+contributions?\s+on\s", page)]
        total = sum(counts)
    return today, cells, total


def mix(c1, c2, k):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{int(round(a[j] + (b[j] - a[j]) * k)):02X}" for j in range(3))


def fmt_day(d):
    return d.strftime("%b").upper() + " " + str(d.day)


def contrib_frames(n=48, username="dwijjoshi14"):
    today, cells, total = fetch_contributions(username)
    year = today.year
    by_date = {d: level for d, level in cells}
    active = [d for d, level in cells if level > 0]

    jan1 = datetime.date(year, 1, 1)
    if active:
        first = datetime.date.fromisoformat(active[0])
        start = first - datetime.timedelta(days=(first.weekday() + 1) % 7)
    else:
        start = today - datetime.timedelta(days=((today.weekday() + 1) % 7) + 28)
    if start < jan1:
        # first Sunday on or after January 1
        start = jan1 + datetime.timedelta(days=(7 - ((jan1.weekday() + 1) % 7)) % 7)
    # Saturday of the current week
    end = today + datetime.timedelta(days=6 - ((today.weekday() + 1) % 7))
    weeks = ((end - start).days + 1) // 7

    CELL, GAP, PITCH, PAD = 16, 6, 22, 56
    GRID_W = weeks * PITCH - GAP
    W = PAD * 2 + GRID_W
    H = 240
    X0, Y0 = PAD, 58
    GRID_H = 7 * PITCH - GAP

    palettes = {
        "light": {
            "bg": "#FFFFFF", "text": "#1F2328", "muted": "#656D76", "hair": "#D8DEE4",
            "blue": "#1F6FEB", "red": "#D81B1B",
            "levels": ["#EBEDF0", "#FFD6D6", "#FFA3A3", "#F26B6B", "#D81B1B"],
            "future": "#F4F6F8",
        },
        "dark": {
            "bg": "#0D1117", "text": "#F4F0EC", "muted": "#8B949E", "hair": "#2E4260",
            "blue": "#58A6FF", "red": "#FF2E2E",
            "levels": ["#161B22", "#4A1C1F", "#7D0C0C", "#D81B1B", "#FF5C5C"],
            "future": "#10151C",
        },
    }

    first_active = datetime.date.fromisoformat(active[0]) if active else today
    if active:
        range_label = f"{fmt_day(first_active)} &#8211; {fmt_day(today)}, {year}"
    else:
        range_label = f"JAN 1 &#8211; {fmt_day(today)}, {year}"
    footer_left = f"{total:,} CONTRIBUTIONS &#183; {len(active)} ACTIVE DAYS"

    for name, pal in palettes.items():
        frames = []
        for fi in range(n):
            t = fi / n
            beam_x = X0 - 26 + t * (GRID_W + 52)
            in_grid = (X0 - 8) <= beam_x <= (X0 + GRID_W + 8)
            p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
                 f'<rect width="{W}" height="{H}" fill="{pal["bg"]}"/>']

            # header
            p.append(f'<rect x="{PAD}" y="27" width="8" height="8" fill="{pal["red"]}"/>')
            p.append(f'<text x="{PAD + 18}" y="38" font-family="{MONO}" font-size="11.5" letter-spacing="2" fill="{pal["text"]}">{year} CONTRIBUTIONS</text>')
            p.append(f'<text x="{W - PAD}" y="38" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="1.2" fill="{pal["muted"]}">{range_label}</text>')

            # beam glow behind cells
            if in_grid:
                gx0 = max(X0 - 8, beam_x - 24)
                gx1 = min(X0 + GRID_W + 8, beam_x + 24)
                p.append(f'<rect x="{gx0:.1f}" y="{Y0 - 8}" width="{gx1 - gx0:.1f}" height="{GRID_H + 12}" fill="{pal["blue"]}" opacity="0.09"/>')
                gx0 = max(X0 - 4, beam_x - 11)
                gx1 = min(X0 + GRID_W + 4, beam_x + 11)
                p.append(f'<rect x="{gx0:.1f}" y="{Y0 - 8}" width="{gx1 - gx0:.1f}" height="{GRID_H + 12}" fill="{pal["blue"]}" opacity="0.11"/>')

            # cells
            for wi in range(weeks):
                for row in range(7):
                    d = start + datetime.timedelta(days=wi * 7 + row)
                    cx = X0 + wi * PITCH
                    cy = Y0 + row * PITCH
                    if d > today:
                        level, col = -1, pal["future"]
                    else:
                        level = by_date.get(d.isoformat(), 0)
                        col = pal["levels"][max(0, min(4, level))]
                    near = in_grid and abs(beam_x - (cx + CELL / 2)) < 14
                    if near:
                        p.append(f'<rect x="{cx - 4}" y="{cy - 4}" width="{CELL + 8}" height="{CELL + 8}" rx="6" fill="{pal["blue"]}" opacity="0.18"/>')
                        fill = mix(col, "#FFFFFF", 0.22) if level >= 0 else col
                        p.append(f'<rect x="{cx}" y="{cy}" width="{CELL}" height="{CELL}" rx="3.5" fill="{fill}" stroke="{pal["blue"]}" stroke-width="1.5"/>')
                    else:
                        p.append(f'<rect x="{cx}" y="{cy}" width="{CELL}" height="{CELL}" rx="3.5" fill="{col}"/>')

            # beam line and top caret
            if in_grid:
                p.append(f'<line x1="{beam_x:.1f}" y1="{Y0 - 6}" x2="{beam_x:.1f}" y2="{Y0 + GRID_H + 6}" stroke="{pal["blue"]}" stroke-opacity="0.9" stroke-width="1.6" stroke-linecap="round"/>')
                p.append(f'<path d="M{beam_x:.1f} {Y0 - 17} l5 6 l-5 6 l-5 -6 Z" fill="{pal["blue"]}"/>')

            # footer track and progress
            ty = 214
            p.append(f'<line x1="{X0}" y1="{ty}" x2="{X0 + GRID_W}" y2="{ty}" stroke="{pal["hair"]}" stroke-width="1.5" stroke-linecap="round"/>')
            prog = min(max(beam_x - X0, 0), GRID_W)
            if prog > 1:
                p.append(f'<line x1="{X0}" y1="{ty}" x2="{X0 + prog:.1f}" y2="{ty}" stroke="{pal["red"]}" stroke-width="2" stroke-linecap="round"/>')
            if in_grid:
                p.append(f'<circle cx="{beam_x:.1f}" cy="{ty}" r="6" fill="{pal["blue"]}" opacity="0.22"/>')
                p.append(f'<circle cx="{beam_x:.1f}" cy="{ty}" r="3" fill="{pal["blue"]}"/>')

            # footer text
            p.append(f'<text x="{PAD}" y="232" font-family="{MONO}" font-size="10.5" letter-spacing="1.2" fill="{pal["muted"]}">{footer_left}</text>')
            p.append(f'<text x="{W - PAD}" y="232" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="1.2" fill="{pal["blue"]}">{username}</text>')
            p.append("</svg>")
            frames.append("\n".join(p))

        write_frames("contrib_" + name, frames)
        print("contrib", name, "weeks", weeks, "total", total, "active", len(active), "range", range_label)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    contrib_frames(48)
