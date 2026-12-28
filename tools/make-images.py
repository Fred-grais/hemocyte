#!/usr/bin/env python3
"""Draw the README's pictures into docs/assets. Run it again after changing a scene.

The scenes show what examples/mailer really prints: check them against a run before changing them.
The font is JetBrains Mono, ASCII only (docs/assets/font, OFL). SVGs carry it, because GitHub doesn't
let a picture load anything. social-preview.png is cover.svg on a 1280x640 page, photographed by a browser.
"""
import base64, os

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "assets"))

RED, INK, PALE, DIM, SOFT, AMBER, GREEN = "#ed2344", "#12090c", "#ffeef0", "#a98a90", "#ff8f9b", "#f0c27b", "#6fcf97"
# "hem cyte" in JetBrains Mono ExtraBold at 100 px, as shapes: 480 wide, standing on y = 0. The cell is its "o".
WORD = "M21.6 0L6.6 0L6.6-73L21.6-73L21.6-55L21.1-45.1Q22.4-50.1 26.4-53.1Q30.3-56 35.9-56Q43.9-56 48.8-50.4Q53.6-44.8 53.6-35.5L53.6 0L38.6 0L38.6-34Q38.6-38.3 36.4-40.7Q34.1-43 30.1-43Q26.1-43 23.9-40.7Q21.6-38.3 21.6-34L21.6 0M90.1 1Q82.8 1 77.3-1.7Q71.9-4.5 69-9.5Q66-14.4 66-21L66-34Q66-40.6 69-45.6Q71.9-50.5 77.3-53.2Q82.8-56 90.1-56Q97.4-56 102.8-53.2Q108.1-50.5 111.1-45.6Q114-40.6 114-34L114-23.8L80.3-23.8L80.3-21Q80.3-15.8 82.8-13.4Q85.2-11 90.1-11Q93.3-11 95.7-12Q98.1-13 98.5-15L113.2-15Q111.6-7.8 105.3-3.4Q99 1 90.1 1M80.3-34L80.3-32.7L99.7-32.9L99.7-34.2Q99.7-39.3 97.3-42.1Q95-44.9 90.1-44.9Q85.2-44.9 82.8-42Q80.3-39.1 80.3-34M136.7 0L123.8 0L123.8-55L136.1-55L136.1-46.5L136.3-46.5Q136.6-50.7 139.1-53.4Q141.6-56 145.5-56Q149.1-56 151.8-53.5Q154.4-50.9 155.2-46.8Q155.5-51 158.1-53.5Q160.7-56 164.6-56Q169.5-56 172.8-52.1Q176.2-48.2 176.2-42L176.2 0L163.3 0L163.3-40.3Q163.3-45.1 159.5-45.1Q155.9-45.1 155.9-40.3L155.9 0L144.1 0L144.1-40.3Q144.1-45.1 140.5-45.1Q136.7-45.1 136.7-40.3M270.9 1Q263.6 1 258.1-1.7Q252.6-4.5 249.6-9.5Q246.6-14.4 246.6-21L246.6-34Q246.6-40.7 249.6-45.6Q252.6-50.5 258.1-53.2Q263.6-56 270.9-56Q281.8-56 288.3-50.5Q294.8-45 295.2-35.5L280.6-35.5Q280.3-39 277.6-41Q275-43 270.9-43Q266.4-43 264-40.7Q261.6-38.4 261.6-34L261.6-21Q261.6-16.7 264-14.4Q266.4-12 270.9-12Q275-12 277.6-14Q280.3-15.9 280.6-19.5L295.2-19.5Q294.8-10 288.3-4.5Q281.8 1 270.9 1M331.3 18L315.6 18L323.1-2.7L302.4-55L318-55L326.9-31Q327.9-28.3 328.9-24.8Q330-21.3 330.4-18.2Q330.8-21.3 331.7-24.8Q332.6-28.3 333.6-31L341.9-55L357.6-55L331.3 18M413.5 0L395.5 0Q387.1 0 382.3-4.8Q377.5-9.6 377.5-18L377.5-41.5L362.7-41.5L362.7-55L377.5-55L377.5-70.5L392.5-70.5L392.5-55L414-55L414-41.5L392.5-41.5L392.5-18.5Q392.5-16.3 393.6-14.9Q394.8-13.5 397-13.5L413.5-13.5L413.5 0M450.1 1Q442.8 1 437.4-1.7Q431.9-4.5 428.9-9.5Q426-14.4 426-21L426-34Q426-40.6 428.9-45.6Q431.9-50.5 437.4-53.2Q442.8-56 450.1-56Q457.4-56 462.8-53.2Q468.1-50.5 471.1-45.6Q474-40.6 474-34L474-23.8L440.3-23.8L440.3-21Q440.3-15.8 442.8-13.4Q445.2-11 450.1-11Q453.3-11 455.7-12Q458.1-13 458.5-15L473.2-15Q471.6-7.8 465.3-3.4Q459 1 450.1 1M440.3-34L440.3-32.7L459.7-32.9L459.7-34.2Q459.7-39.3 457.4-42.1Q455-44.9 450.1-44.9Q445.2-44.9 442.8-42Q440.3-39.1 440.3-34"

with open("font/JetBrainsMono-Regular-ascii.woff2", "rb") as f:
    FONT = "@font-face{font-family:m;src:url(data:font/woff2;base64," + base64.b64encode(f.read()).decode() + ")}"
FONT += "text{font-family:m,ui-monospace,Menlo,Consolas,monospace;white-space:pre;font-variant-ligatures:none}"
MIDDLE = ' text-anchor="middle"'
CELL_PAINT = ('<radialGradient id="o" cx=".38" cy=".3" r=".8"><stop stop-color="#ff6b7f"/><stop offset=".55" stop-color="#ed2344"/><stop offset="1" stop-color="#a80f28"/></radialGradient>'
              '<radialGradient id="i" cx=".55" cy=".62" r=".6"><stop stop-color="#f2435d"/><stop offset="1" stop-color="#8f0c22"/></radialGradient>')

def escape(s):
    # Debian's python3-minimal has no `html`.
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def svg(name, width, height, title, style, body):
    with open(name, "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">'
                f"<title>{escape(title)}</title>" + (f"<style>{style}</style>" if style else "") + f"{body}</svg>\n")

def text(x, y, size, fill, s, more=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}"{more}>{escape(s)}</text>'

def cell(x, y, r):
    """A red blood cell: a disc with a dimple."""
    return (f'<g transform="translate({x} {y}) scale({r / 50})"><circle r="50" fill="url(#o)"/><ellipse cx="1" cy="2" rx="25" ry="24" fill="url(#i)"/>'
            '<path d="M-36-16A39 39 0 0 1-10-37" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="6" stroke-linecap="round"/></g>')

def cover():
    # Faint cells, tilted as they tumble.
    far = "".join(f'<g transform="translate({x} {y}) rotate({a}) scale({s} {s * t:.2f})" opacity="{o}"><circle r="50"/><circle r="24" fill="{INK}" opacity=".55"/></g>' for x, y, s, t, a, o in [
        (92, 84, .62, .8, 20, .13), (232, 338, .9, .55, -28, .09), (386, 58, .3, .9, 0, .14), (40, 262, .34, .6, 40, .13),
        (1184, 92, .95, .6, 24, .10), (1048, 346, .5, .85, -15, .12), (1232, 292, .6, .7, -40, .12), (930, 48, .32, .7, 30, .13)])
    body = f"""<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#2a0c14"/><stop offset="1" stop-color="#0d0608"/></linearGradient>
<radialGradient id="g"><stop stop-color="{RED}" stop-opacity=".38"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>{CELL_PAINT}
<clipPath id="c"><rect width="1280" height="400" rx="28"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="1280" height="400" fill="url(#b)"/><ellipse cx="620" cy="180" rx="360" ry="230" fill="url(#g)"/><g fill="{RED}">{far}</g></g>
<path d="{WORD}" transform="translate(359 216) scale(1.17)" fill="{PALE}"/>{cell(359 + 209.5 * 1.17, 184, 32.5)}
{text(640, 306, 30, PALE, "Background jobs for Blood", MIDDLE)}
{text(640, 348, 20, DIM, "In the PostgreSQL or SQLite database you already have.", MIDDLE)}"""
    svg("cover.svg", 1280, 400, "hemocyte: background jobs for Blood", FONT, body)

def logo():
    svg("logo.svg", 128, 128, "hemocyte", "", f'<defs>{CELL_PAINT}</defs><rect width="128" height="128" rx="28" fill="{INK}"/>' + cell(64, 64, 41))

def demo():
    """A session that types itself, forever. Without motion, for those who ask for that, it is finished."""
    size, step, line, left, top, width = 18, 10.8, 27, 26, 80, 900
    now, row, column = 0.6, 0, 0
    marks, moves = [], []  # (time, what to draw), (time, x, y) of the cursor

    def put(s, colour):
        nonlocal column
        marks.append((now, text(round(left + column * step, 1), top + row * line, size, colour, s, f' textLength="{len(s) * step:.1f}"')))
        column += len(s)
        moves.append((now, left + column * step, top + row * line))

    def newline():
        nonlocal row, column
        row, column = row + 1, 0

    def command(s, *lines, wait=0.35):
        nonlocal now
        put("$ ", DIM)
        now += 0.6
        for c in s:
            now += 0.05
            put(c, PALE)
        now += 0.25
        newline()
        for parts in lines:
            now += wait
            for part, colour in parts: put(part, colour)
            newline()

    def note(s):
        nonlocal now
        now += 0.5
        put("# " + s, AMBER)
        now += 0.9
        newline()

    note("Your app adds jobs. They wait in its database.")
    command("./mailer welcome ada")
    command("./mailer welcome grace")
    command("./mailer counts", [("live 2, dead 0", PALE)])
    newline()
    note("A worker, a separate process, does them.")
    command("./mailer work", [("1 welcome ada", GREEN)], [("2 welcome grace", GREEN)], [("^C", DIM)], wait=0.7)
    command("./mailer counts", [("live 0, dead 0", PALE)])
    put("$ ", DIM)
    total = now + 5

    height = top + row * line + 30
    # The same moment shares one rule.
    style, body, names = FONT + "@media(prefers-reduced-motion:no-preference){", f"<defs>{CELL_PAINT}</defs>", {}
    for at, drawn in marks:
        if at not in names:
            names[at] = f"t{len(names)}"
            style += f"@keyframes {names[at]}{{0%{{opacity:0}}{at / total * 100:.2f}%{{opacity:1}}}}.{names[at]}{{animation:{names[at]} {total:.1f}s step-end infinite}}"
        body += drawn.replace("<text ", f'<text class="{names[at]}" ', 1)
    x0, y0 = moves[-1][1], moves[-1][2]
    last = {}
    for at, x, y in moves: last[at] = (x, y)
    stops = "0%%{transform:translate(%.1fpx,%dpx)}" % (left - x0, top - y0)
    stops += "".join("%.2f%%{transform:translate(%.1fpx,%dpx)}" % (at / total * 100, x - x0, y - y0) for at, (x, y) in last.items())
    style += f"@keyframes c{{{stops}}}.c{{animation:c {total:.1f}s step-end infinite}}}}"
    body += f'<g class="c">{cell(round(x0 + 8, 1), y0 - 6, 7)}</g>'
    dots = "".join(f'<circle cx="{26 + 22 * i}" cy="23" r="6.5" fill="{c}"/>' for i, c in enumerate([RED, "#5b2a34", "#5b2a34"]))
    window = (f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="14" fill="{INK}" stroke="#4a2029"/>'
              f'<path d="M1 46H{width - 1}" stroke="#321820"/>{dots}' + text(width / 2, 29, 14, DIM, "examples/mailer", MIDDLE))
    svg("demo.svg", width, height, "Adding jobs and running them", style, window + body)

def crash():
    """What happens to the job of a worker that dies."""
    x0, killed, free, done = 210, 470, 800, 1080
    def lane(y, name, sub):
        return text(36, y + 2, 20, PALE, name) + text(36, y + 26, 15, DIM, sub) + f'<path d="M{x0} {y}H1204" stroke="#321820" stroke-width="2"/>'
    def bar(x1, x2, y, colour, s, more=""):
        return f'<rect x="{x1}" y="{y - 21}" width="{x2 - x1}" height="42" rx="10" fill="{colour}"{more}/>' + text((x1 + x2) / 2, y + 6, 17, INK if colour != INK else DIM, s, MIDDLE)
    body = f'<rect x=".5" y=".5" width="1239" height="329" rx="16" fill="{INK}" stroke="#4a2029"/>'
    body += lane(88, "Worker 1", "killed") + lane(188, "Worker 2", "still there")
    body += bar(x0 + 20, killed, 88, AMBER, "does the job")
    body += f'<path d="M{killed + 16} 74l28 28m0-28l-28 28" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>'
    body += bar(killed + 62, free, 88, INK, "lease runs out", f' stroke="{DIM}" stroke-width="2" stroke-dasharray="7 7"')
    body += f'<path d="M{free} 116V160m-8-9l8 9l8-9" fill="none" stroke="{DIM}" stroke-width="2.5"/>'
    body += bar(free, done, 188, GREEN, "does it again") + f'<path d="M{done + 18} 188l10 11l20-23" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    body += '<path d="M24 246H1216" stroke="#321820"/>' + text(36, 292, 18, PALE, "A working worker keeps renewing its lease, so a long job isn't taken away from it.")
    svg("crash.svg", 1240, 330, "A killed worker's job is done by another one, after its lease runs out", FONT, body)

cover()
logo()
demo()
crash()
