import os, json, math, base64, subprocess, urllib.request
from html import escape

# ===== PERSONNALISEZ ICI =====
NAME = ["EL-MEHDI", "EZ-ZAHRAOUI"]
TAGLINE = "Java, Spring Boot, Angular"
PROJECTS = [  # (dépôt, icône, description, [tags])
    ("ERP_station", "⛽", "ERP modulaire pour station-service en architecture microservices.", ["Java", "Spring Boot", "Angular"]),
    ("ebank-ms-app", "🏦", "Application bancaire distribuée avec services découplés et sécurité.", ["Java", "Spring", "Microservices"]),
    ("GoWay", "🧭", "Application web orientée mobilité et parcours interactifs.", ["JavaScript", "import os, json, math, base64, subprocess, urllib.request
from html import escape

# ===== PERSONNALISEZ ICI =====
NAME = ["EL-MEHDI", "EZ-ZAHRAOUI"]
TAGLINE = "Java, Spring Boot, Angular"
PROJECTS = [  # (dépôt, icône, description, [tags])
    ("ERP_station", "⛽", "ERP modulaire pour station-service en architecture microservices.", ["Java", "Spring Boot", "Angular"]),
    ("ebank-ms-app", "🏦", "Application bancaire distribuée avec services découplés et sécurité.", ["Java", "Spring", "Microservices"]),
    ("GoWay", "🧭", "Application web orientée mobilité et parcours interactifs.", ["JavaScript", "Web"]),
    ("djangoQuizProject", "🧠", "Plateforme de quiz éducatif (projet forké et adapté).", ["Python", "Django"]),
]
# =============================

USER = os.getenv("GITHUB_REPOSITORY_OWNER", "elmehdi-ezzahraoui")

BG, PANEL, FG, DIM = "#090b0e", "#0e1318", "#eef3f7", "#8d99a6"
RED, CORAL, AMBER, LIME, GREEN, BLUE = "#ff4b5a", "#ff7a59", "#f5b041", "#a6e22e", "#2fd681", "#3aa6ff"
LINE, EMPTY = "#1d252f", "#151b22"

# Police pixel 5x7 : une valeur (0-31) par ligne
F = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ-1", """14,17,17,31,17,17,17 30,17,30,17,17,17,30 14,17,16,16,16,17,14
30,17,17,17,17,17,30 31,16,30,16,16,16,31 31,16,30,16,16,16,16 14,17,16,23,17,17,14 17,17,31,17,17,17,17
14,4,4,4,4,4,14 7,2,2,2,2,18,12 17,18,28,18,17,17,17 16,16,16,16,16,16,31 17,27,21,17,17,17,17
17,25,21,19,17,17,17 14,17,17,17,17,17,14 30,17,17,30,16,16,16 14,17,17,17,21,18,13 30,17,17,30,18,17,17
15,16,14,1,1,1,30 31,4,4,4,4,4,4 17,17,17,17,17,17,14 17,17,17,17,17,10,4 17,17,17,21,21,27,17
17,10,4,4,4,10,17 17,10,4,4,4,4,4 31,1,2,4,8,16,31 0,0,0,31,0,0,0 4,12,4,4,4,4,14""".split()))

def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" {extra}/>'

def panel(x, y, w, h, r=12):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{PANEL}" stroke="{LINE}" stroke-width="1.2"/>'

def text(x, y, s, size=14, fill=FG, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(str(s))}</text>'

def pixel(x, y, word, s, fill, shadow=None):
    out = ""
    for i, ch in enumerate(word):
        rows = F.get(ch, "0,0,0,0,0,0,0").split(",")
        cells = []
        for r, v in enumerate(map(int, rows)):
            for c in range(5):
                if (v >> (4 - c)) & 1:
                    px, py = x + i * 6 * s + c * s, y + r * s
                    if shadow:
                        cells.append(rect(px + s * 0.55, py + s * 0.55, s, s, shadow))
                    cells.append(rect(px, py, s, s, fill))
        delay = i * 0.08
        out += (
            f'<g class="f" style="animation-delay:{delay:.2f}s">'
            f'<animate attributeName="opacity" values="0;1" dur="0.35s" begin="{delay:.2f}s" fill="freeze"/>'
            f'{"".join(cells)}</g>'
        )
    return out

def save(name, w, h, body):
    css = (
        "text{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}"
        ".p{animation:p 2.2s ease-in-out infinite}@keyframes p{0%,100%{opacity:1}50%{opacity:.22}}"
        ".cur{animation:cur 1s steps(1,end) infinite}@keyframes cur{0%,100%{opacity:1}50%{opacity:0}}"
        ".f{animation:f .45s ease-out both}@keyframes f{from{opacity:0}}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}">'
        f"<style>{css}</style>"
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="14" fill="{BG}" stroke="{LINE}"/>'
        f"{body}</svg>"
    )
    with open(name, "w", encoding="utf-8") as f:
        f.write(svg)

def tree_art(cx=715, base_y=252):
    branches = [
        (cx, base_y, cx, base_y - 72, 7.5),
        (cx, base_y - 46, cx - 64, base_y - 108, 4.8),
        (cx, base_y - 52, cx + 68, base_y - 114, 4.8),
        (cx - 42, base_y - 84, cx - 112, base_y - 144, 3.2),
        (cx - 16, base_y - 72, cx - 26, base_y - 166, 3.2),
        (cx + 22, base_y - 84, cx + 24, base_y - 170, 3.2),
        (cx + 52, base_y - 100, cx + 118, base_y - 146, 3.2),
    ]
    out = "".join(
        f'<path d="M{x1} {y1} Q{(x1+x2)/2} {min(y1,y2)-16} {x2} {y2}" fill="none" stroke="#2c3540" stroke-width="{w}" stroke-linecap="round"/>'
        for x1, y1, x2, y2, w in branches
    )
    leaves = [
        (-102,-148,RED),(-82,-168,GREEN),(-62,-142,RED),(-122,-128,GREEN),(-40,-176,RED),
        (-18,-186,GREEN),(12,-184,RED),(36,-174,GREEN),(66,-168,RED),(96,-160,GREEN),
        (118,-142,RED),(134,-122,GREEN),(-70,-118,RED),(48,-130,GREEN),(-6,-152,RED),
        (-132,-106,RED),(84,-108,GREEN),(108,-98,RED),(-48,-160,GREEN),(28,-152,RED),
    ]
    for i, (dx, dy, col) in enumerate(leaves):
        x, y = cx + dx, base_y + dy
        r = 3.2 if i % 2 else 4.2
        dur = 1.6 + (i % 5) * 0.35
        out += (
            f'<circle class="p" style="animation-delay:{i*0.13:.2f}s" cx="{x}" cy="{y}" r="{r}" fill="{col}">'
            f'<animate attributeName="opacity" values="1;.22;1" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'</circle>'
        )
    return out

def header(repos_count, contrib_count):
    s = (
        text(36, 38, f"~/{USER} $ whoami", 13, DIM)
        + text(864, 38, f"repos {repos_count} · {contrib_count} contributions", 12, DIM, 'text-anchor="end"')
        + rect(36, 50, 828, 1, LINE)
    )
    for i, word in enumerate(NAME):
        s += pixel(36, 76 + i * 58, word, 5.4, FG, shadow=RED)
    cursor_x = 54 + len(TAGLINE) * 9.6
    s += (
        text(36, 212, "$ ", 16, GREEN)
        + text(54, 212, TAGLINE, 16, FG)
        + f'<rect x="{cursor_x:.1f}" y="197" width="10" height="19" fill="{GREEN}" class="cur">'
        + '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.49;.5;1" dur="1s" repeatCount="indefinite"/>'
        + "</rect>"
        + rect(36, 232, 520, 1, LINE)
        + rect(36, 245, 11, 11, RED, 'rx="2"')
        + rect(52, 245, 11, 11, GREEN, 'rx="2"')
        + text(74, 255, "MOROCCO", 12, DIM)
    )
    s += tree_art()
    save("header.svg", 900, 275, s)

def avatar():
    def img(size):
        r = urllib.request.urlopen(f"https://github.com/{USER}.png?size={size}")
        return f"data:{r.headers.get_content_type()};base64," + base64.b64encode(r.read()).decode()
    s = panel(8, 8, 284, 334, r=12)
    s += pixel(52, 22, "PLAYER-1", 4, FG, shadow=RED)
    s += rect(24, 58, 252, 1, LINE)
    pos = 'x="26" y="72" width="248" height="248"'
    s += (
        '<clipPath id="avc"><rect x="26" y="72" width="248" height="248" rx="8"/></clipPath>'
        '<filter id="v" color-interpolation-filters="sRGB">'
        '<feColorMatrix values=".45 .35 .2 0 0 .25 .65 .15 0 0 .15 .25 .35 0 0 0 0 0 1 0"/></filter>'
    )
    s += f'<g clip-path="url(#avc)"><image {pos} filter="url(#v)" style="image-rendering:pixelated" href="{img(44)}"/>'
    s += (
        f'<rect x="26" y="72" width="248" height="22" fill="{GREEN}" opacity=".16">'
        '<animate attributeName="y" values="72;298;72" dur="6s" repeatCount="indefinite"/>'
        "</rect></g>"
    )
    save("avatar.svg", 300, 350, s)

def titles():
    for name, word in [("about", "ABOUT-ME"), ("work", "PROJECTS"), ("contact", "CONTACT")]:
        w = len(word) * 28 - 4
        x = (900 - w) / 2
        s = (
            rect(32, 35, x - 56, 1.5, LINE)
            + rect(x + w + 24, 35, 900 - 32 - (x + w + 24), 1.5, LINE)
            + f'<circle class="p" cx="26" cy="35" r="4.5" fill="{RED}"><animate attributeName="opacity" values="1;.25;1" dur="2.2s" repeatCount="indefinite"/></circle>'
            + f'<circle cx="{x - 16}" cy="35" r="3.5" fill="{GREEN}"/>'
            + pixel(x, 19, word, 4.6, FG, shadow=RED)
            + f'<circle cx="{x + w + 16}" cy="35" r="3.5" fill="{GREEN}"/>'
            + f'<circle class="p" cx="874" cy="35" r="4.5" fill="{RED}"><animate attributeName="opacity" values="1;.25;1" dur="2.2s" repeatCount="indefinite"/></circle>'
        )
        save(f"t_{name}.svg", 900, 70, s)

QUERY = """query($u:String!){user(login:$u){
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){
  totalCount nodes{stargazerCount languages(first:10){edges{size node{name}}}}}
 pullRequests{totalCount}
 contributionsCollection{totalCommitContributions contributionCalendar{
  totalContributions weeks{contributionDays{contributionCount}}}}}}"""

def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]},
    )
    return json.load(urllib.request.urlopen(req))["data"]["user"]

def stats(u):
    repos, cc, langs = u["repositories"], u["contributionsCollection"], {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda x: -x[1])[:6]

    s = panel(16, 12, 424, 290) + panel(456, 12, 428, 290)
    s += text(34, 42, "> language radar", 14, GREEN)
    s += text(34, 286, "share of each repo's code, square-root scale", 11, DIM)

    n = max(len(top), 3)
    def pt(i, r):
        a = 2 * math.pi * i / n - math.pi / 2
        return 228 + r * math.cos(a), 162 + r * math.sin(a)

    for k in (28, 56, 84):
        pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in (pt(i, k) for i in range(n)))
        s += f'<polygon points="{pts}" fill="none" stroke="{LINE}"/>'
    if top:
        m = top[0][1]
        poly = " ".join(f"{x:.0f},{y:.0f}" for x, y in (pt(i, 84 * math.sqrt(v / m)) for i, (_, v) in enumerate(top)))
        s += (
            f'<g><animateTransform attributeName="transform" type="scale" from="0" to="1" dur="0.9s" additive="sum" fill="freeze"/>'
            f'<polygon points="{poly}" fill="{RED}" fill-opacity=".22" stroke="{RED}" stroke-width="2"/></g>'
        )
        for i, (name, v) in enumerate(top):
            px, py = pt(i, 84 * math.sqrt(v / m))
            s += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="3.5" fill="{GREEN}"/>'
            lx, ly = pt(i, 104)
            s += text(f"{lx:.0f}", f"{ly:.0f}", name, 11.5, FG, 'text-anchor="middle"')

    s += text(476, 42, "> top languages", 14, GREEN)
    bx, bw = 476, 388
    s += rect(bx, 58, bw, 9, LINE, 'rx="4.5"')
    cur_x = bx
    palette = [RED, CORAL, AMBER, LIME, GREEN, BLUE]
    for i, (name, v) in enumerate(top):
        seg = bw * (v / total)
        col = palette[i % len(palette)]
        s += rect(cur_x, 58, max(seg - 2, 2), 9, col, 'rx="4"')
        cur_x += seg
        y = 100 + i * 31
        bar_w = max(bw * (v / total), 4)
        s += f'<circle cx="{bx + 6}" cy="{y - 4}" r="4.5" fill="{col}"/>'
        s += text(bx + 20, y, name, 12.5, FG)
        s += text(bx + bw, y, f"{v/total:.1%}", 12.5, col, 'text-anchor="end"')
        s += rect(bx, y + 7, bw, 4, LINE, 'rx="2"')
        s += (
            f'<rect x="{bx}" y="{y + 7}" width="{bar_w:.1f}" height="4" fill="{col}" rx="2">'
            f'<animate attributeName="width" from="0" to="{bar_w:.1f}" dur="0.9s" fill="freeze"/>'
            f'</rect>'
        )
    s += text(476, 286, "generated via GitHub GraphQL", 11, DIM)

    s += panel(16, 316, 868, 106)
    items = [
        ("public repos", repos["totalCount"], GREEN),
        ("commits · last 12 months", cc["totalCommitContributions"], RED),
        ("pull requests", u["pullRequests"]["totalCount"], GREEN),
        ("stars earned", sum(r["stargazerCount"] for r in repos["nodes"]), RED),
    ]
    for i, (label, v, col) in enumerate(items):
        x = 42 + i * 214
        if i > 0:
            s += rect(x - 20, 336, 1, 66, LINE)
        s += text(x, 348, label, 12, DIM) + text(x, 394, v, 34, col)

    cal = cc["contributionCalendar"]
    weeks = cal["weeks"][-52:]
    active_days = sum(1 for w in weeks for d in w["contributionDays"] if d["contributionCount"] > 0)
    s += panel(16, 436, 868, 224)
    s += text(38, 468, "> signal.trace(last_year)", 14, GREEN)
    s += text(862, 468, f'{cal["totalContributions"]} contributions · {active_days} active days', 12, DIM, 'text-anchor="end"')

    for w, week in enumerate(weeks):
        for d, day in enumerate(week["contributionDays"]):
            c = day["contributionCount"]
            if c == 0:
                col, op = EMPTY, "1"
            elif w < 3:
                col, op = RED, ".85"
            else:
                col = GREEN
                op = ".45" if c == 1 else (".75" if c < 4 else "1")
            cx_cell = 38 + w * 15.8
            anim = ""
            if c > 0:
                begin = (w * 0.08) % 4.0
                anim = f'<animate attributeName="opacity" values="{op};1;{op}" dur="4.2s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
            s += f'<rect x="{cx_cell:.1f}" y="{488 + d * 15.8:.1f}" width="11.5" height="11.5" fill="{col}" rx="2.5" opacity="{op}">{anim}</rect>'

    s += text(38, 636, "one red signal sweeps the year and fires every active day", 11.5, DIM)
    s += text(718, 636, "less", 11, DIM)
    for k, op in enumerate([".25", ".5", ".75", "1"]):
        s += rect(756 + k * 16, 625, 12, 12, GREEN, f'rx="2.5" opacity="{op}"')
    s += text(828, 636, "more", 11, DIM)
    save("stats.svg", 900, 676, s)

    sums = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    best = max(sums + [1])
    ws = panel(16, 10, 868, 210)
    for w, tot in enumerate(sums):
        x = 38 + w * 15.8
        h = 128 * (tot / best)
        bh = max(h, 2)
        ws += f'<line x1="{x + 6:.1f}" y1="10" x2="{x + 6:.1f}" y2="{165 - h:.1f}" stroke="{LINE}" stroke-width=".6" opacity=".45"/>'
        ws += (
            f'<rect x="{x:.1f}" y="{165 - bh:.1f}" width="11" height="{bh:.1f}" fill="{RED}" rx="2">'
            f'<animate attributeName="height" from="0" to="{bh:.1f}" dur="0.9s" fill="freeze"/>'
            f'<animate attributeName="y" from="165" to="{165 - bh:.1f}" dur="0.9s" fill="freeze"/>'
            f'</rect>'
        )
        if tot > 0:
            ws += f'<circle cx="{x + 5.5:.1f}" cy="{165 - h - 4:.1f}" r="2.2" fill="{GREEN}"/>'
    ws += text(38, 198, "52 weeks of contributions", 12, DIM)
    ws += text(862, 198, f'{cal["totalContributions"]} in the last year · best week {best}', 12, RED, 'text-anchor="end"')
    save("weeks.svg", 900, 232, ws)

def cards():
    for i, (repo, icon, desc, tags) in enumerate(PROJECTS):
        accent = GREEN if i == len(PROJECTS) - 1 else RED
        s = panel(4, 4, 432, 166)
        s += (
            f'<rect x="4" y="18" width="4" height="138" fill="{accent}" rx="2">'
            '<animate attributeName="opacity" values="1;.35;1" dur="2.6s" repeatCount="indefinite"/>'
            "</rect>"
        )
        s += text(24, 42, f"{icon}  {repo}", 17, FG, 'font-weight="bold"')
        s += text(414, 42, "open ↗", 12, DIM, 'text-anchor="end"')
        words, lines, cur = desc.split(), [], ""
        for w in words:
            if len(cur + " " + w) <= 46:
                cur = (cur + " " + w).strip()
            else:
                lines.append(cur); cur = w
        if cur:
            lines.append(cur)
        for li, line in enumerate(lines[:2]):
            s += text(24, 74 + li * 22, line, 12.5, DIM)
        tx = 24
        for ti, tag in enumerate(tags[:3]):
            tag_col = GREEN if ti == 0 else RED
            tw = len(tag) * 8.2 + 20
            s += f'<rect x="{tx}" y="124" width="{tw}" height="26" rx="13" fill="{BG}" stroke="{tag_col}" stroke-width="1"/>'
            s += text(tx + tw / 2, 141, tag, 11.5, tag_col, 'text-anchor="middle"')
            tx += tw + 8
        save(f"card{i}.svg", 440, 174, s)

if __name__ == "__main__":
    u = fetch()
    repos_count = u["repositories"]["totalCount"]
    contrib_count = u["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    header(repos_count, contrib_count)
    avatar()
    titles()
    stats(u)
    cards()
    if os.getenv("GITHUB_ACTIONS"):
        files = ["header.svg", "avatar.svg", "stats.svg", "weeks.svg", "t_about.svg", "t_work.svg", "t_contact.svg"] + [f"card{i}.svg" for i in range(len(PROJECTS))]
        subprocess.run(["git", "add"] + files, check=True)"]),
    ("djangoQuizProject", "🧠", "Plateforme de quiz éducatif (projet forké et adapté).", ["Python", "Django"]),
]
# =============================

USER = os.getenv("GITHUB_REPOSITORY_OWNER", "elmehdi-ezzahraoui")

BG, PANEL, FG, DIM = "#090b0e", "#0e1318", "#eef3f7", "#8d99a6"
RED, CORAL, AMBER, LIME, GREEN, BLUE = "#ff4b5a", "#ff7a59", "#f5b041", "#a6e22e", "#2fd681", "#3aa6ff"
LINE, EMPTY = "#1d252f", "#151b22"

# Police pixel 5x7 : une valeur (0-31) par ligne
F = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ-1", """14,17,17,31,17,17,17 30,17,30,17,17,17,30 14,17,16,16,16,17,14
30,17,17,17,17,17,30 31,16,30,16,16,16,31 31,16,30,16,16,16,16 14,17,16,23,17,17,14 17,17,31,17,17,17,17
14,4,4,4,4,4,14 7,2,2,2,2,18,12 17,18,28,18,17,17,17 16,16,16,16,16,16,31 17,27,21,17,17,17,17
17,25,21,19,17,17,17 14,17,17,17,17,17,14 30,17,17,30,16,16,16 14,17,17,17,21,18,13 30,17,17,30,18,17,17
15,16,14,1,1,1,30 31,4,4,4,4,4,4 17,17,17,17,17,17,14 17,17,17,17,17,10,4 17,17,17,21,21,27,17
17,10,4,4,4,10,17 17,10,4,4,4,4,4 31,1,2,4,8,16,31 0,0,0,31,0,0,0 4,12,4,4,4,4,14""".split()))

def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" {extra}/>'

def panel(x, y, w, h, r=12):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{PANEL}" stroke="{LINE}" stroke-width="1.2"/>'

def text(x, y, s, size=14, fill=FG, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(str(s))}</text>'

def pixel(x, y, word, s, fill, shadow=None):
    out = ""
    for i, ch in enumerate(word):
        rows = F.get(ch, "0,0,0,0,0,0,0").split(",")
        cells = []
        for r, v in enumerate(map(int, rows)):
            for c in range(5):
                if (v >> (4 - c)) & 1:
                    px, py = x + i * 6 * s + c * s, y + r * s
                    if shadow:
                        cells.append(rect(px + s * 0.55, py + s * 0.55, s, s, shadow))
                    cells.append(rect(px, py, s, s, fill))
        delay = i * 0.08
        out += (
            f'<g class="f" style="animation-delay:{delay:.2f}s">'
            f'<animate attributeName="opacity" values="0;1" dur="0.35s" begin="{delay:.2f}s" fill="freeze"/>'
            f'{"".join(cells)}</g>'
        )
    return out

def save(name, w, h, body):
    css = (
        "text{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}"
        ".p{animation:p 2.2s ease-in-out infinite}@keyframes p{0%,100%{opacity:1}50%{opacity:.22}}"
        ".cur{animation:cur 1s steps(1,end) infinite}@keyframes cur{0%,100%{opacity:1}50%{opacity:0}}"
        ".f{animation:f .45s ease-out both}@keyframes f{from{opacity:0}}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}">'
        f"<style>{css}</style>"
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="14" fill="{BG}" stroke="{LINE}"/>'
        f"{body}</svg>"
    )
    with open(name, "w", encoding="utf-8") as f:
        f.write(svg)

def tree_art(cx=715, base_y=252):
    branches = [
        (cx, base_y, cx, base_y - 72, 7.5),
        (cx, base_y - 46, cx - 64, base_y - 108, 4.8),
        (cx, base_y - 52, cx + 68, base_y - 114, 4.8),
        (cx - 42, base_y - 84, cx - 112, base_y - 144, 3.2),
        (cx - 16, base_y - 72, cx - 26, base_y - 166, 3.2),
        (cx + 22, base_y - 84, cx + 24, base_y - 170, 3.2),
        (cx + 52, base_y - 100, cx + 118, base_y - 146, 3.2),
    ]
    out = "".join(
        f'<path d="M{x1} {y1} Q{(x1+x2)/2} {min(y1,y2)-16} {x2} {y2}" fill="none" stroke="#2c3540" stroke-width="{w}" stroke-linecap="round"/>'
        for x1, y1, x2, y2, w in branches
    )
    leaves = [
        (-102,-148,RED),(-82,-168,GREEN),(-62,-142,RED),(-122,-128,GREEN),(-40,-176,RED),
        (-18,-186,GREEN),(12,-184,RED),(36,-174,GREEN),(66,-168,RED),(96,-160,GREEN),
        (118,-142,RED),(134,-122,GREEN),(-70,-118,RED),(48,-130,GREEN),(-6,-152,RED),
        (-132,-106,RED),(84,-108,GREEN),(108,-98,RED),(-48,-160,GREEN),(28,-152,RED),
    ]
    for i, (dx, dy, col) in enumerate(leaves):
        x, y = cx + dx, base_y + dy
        r = 3.2 if i % 2 else 4.2
        dur = 1.6 + (i % 5) * 0.35
        out += (
            f'<circle class="p" style="animation-delay:{i*0.13:.2f}s" cx="{x}" cy="{y}" r="{r}" fill="{col}">'
            f'<animate attributeName="opacity" values="1;.22;1" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'</circle>'
        )
    return out

def header(repos_count, contrib_count):
    s = (
        text(36, 38, f"~/{USER} $ whoami", 13, DIM)
        + text(864, 38, f"repos {repos_count} · {contrib_count} contributions", 12, DIM, 'text-anchor="end"')
        + rect(36, 50, 828, 1, LINE)
    )
    for i, word in enumerate(NAME):
        s += pixel(36, 76 + i * 58, word, 5.4, FG, shadow=RED)
    cursor_x = 54 + len(TAGLINE) * 9.6
    s += (
        text(36, 212, "$ ", 16, GREEN)
        + text(54, 212, TAGLINE, 16, FG)
        + f'<rect x="{cursor_x:.1f}" y="197" width="10" height="19" fill="{GREEN}" class="cur">'
        + '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.49;.5;1" dur="1s" repeatCount="indefinite"/>'
        + "</rect>"
        + rect(36, 232, 520, 1, LINE)
        + rect(36, 245, 11, 11, RED, 'rx="2"')
        + rect(52, 245, 11, 11, GREEN, 'rx="2"')
        + text(74, 255, "MOROCCO", 12, DIM)
    )
    s += tree_art()
    save("header.svg", 900, 275, s)

def avatar():
    def img(size):
        r = urllib.request.urlopen(f"https://github.com/{USER}.png?size={size}")
        return f"data:{r.headers.get_content_type()};base64," + base64.b64encode(r.read()).decode()
    s = panel(8, 8, 284, 334, r=12)
    s += pixel(52, 22, "PLAYER-1", 4, FG, shadow=RED)
    s += rect(24, 58, 252, 1, LINE)
    pos = 'x="26" y="72" width="248" height="248"'
    s += (
        '<clipPath id="avc"><rect x="26" y="72" width="248" height="248" rx="8"/></clipPath>'
        '<filter id="v" color-interpolation-filters="sRGB">'
        '<feColorMatrix values=".45 .35 .2 0 0 .25 .65 .15 0 0 .15 .25 .35 0 0 0 0 0 1 0"/></filter>'
    )
    # Photo claire en base + couche pixelisée qui apparaît brièvement puis revient au clair
    s += f'<g clip-path="url(#avc)"><image {pos} href="{img(460)}"/>'
    s += (
        f'<image {pos} filter="url(#v)" style="image-rendering:pixelated" opacity="0" href="{img(44)}">'
        '<animate attributeName="opacity" values="0;0.75;0.75;0;0" keyTimes="0;0.18;0.52;0.78;1" dur="7.5s" repeatCount="indefinite"/>'
        "</image>"
        f'<rect x="26" y="72" width="248" height="18" fill="{GREEN}" opacity=".12">'
        '<animate attributeName="y" values="72;302;72" dur="6.5s" repeatCount="indefinite"/>'
        "</rect></g>"
    )
    save("avatar.svg", 300, 350, s)

def titles():
    for name, word in [("about", "ABOUT-ME"), ("work", "PROJECTS"), ("contact", "CONTACT")]:
        w = len(word) * 28 - 4
        x = (900 - w) / 2
        s = (
            rect(32, 35, x - 56, 1.5, LINE)
            + rect(x + w + 24, 35, 900 - 32 - (x + w + 24), 1.5, LINE)
            + f'<circle class="p" cx="26" cy="35" r="4.5" fill="{RED}"><animate attributeName="opacity" values="1;.25;1" dur="2.2s" repeatCount="indefinite"/></circle>'
            + f'<circle cx="{x - 16}" cy="35" r="3.5" fill="{GREEN}"/>'
            + pixel(x, 19, word, 4.6, FG, shadow=RED)
            + f'<circle cx="{x + w + 16}" cy="35" r="3.5" fill="{GREEN}"/>'
            + f'<circle class="p" cx="874" cy="35" r="4.5" fill="{RED}"><animate attributeName="opacity" values="1;.25;1" dur="2.2s" repeatCount="indefinite"/></circle>'
        )
        save(f"t_{name}.svg", 900, 70, s)

QUERY = """query($u:String!){user(login:$u){
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){
  totalCount nodes{stargazerCount languages(first:10){edges{size node{name}}}}}
 pullRequests{totalCount}
 contributionsCollection{totalCommitContributions contributionCalendar{
  totalContributions weeks{contributionDays{contributionCount}}}}}}"""

def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]},
    )
    return json.load(urllib.request.urlopen(req))["data"]["user"]

def stats(u):
    repos, cc, langs = u["repositories"], u["contributionsCollection"], {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda x: -x[1])[:6]

    s = panel(16, 12, 424, 290) + panel(456, 12, 428, 290)
    s += text(34, 42, "> language radar", 14, GREEN)
    s += text(34, 286, "share of each repo's code, square-root scale", 11, DIM)

    n = max(len(top), 3)
    def pt(i, r):
        a = 2 * math.pi * i / n - math.pi / 2
        return 228 + r * math.cos(a), 162 + r * math.sin(a)

    for k in (28, 56, 84):
        pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in (pt(i, k) for i in range(n)))
        s += f'<polygon points="{pts}" fill="none" stroke="{LINE}"/>'
    if top:
        m = top[0][1]
        poly = " ".join(f"{x:.0f},{y:.0f}" for x, y in (pt(i, 84 * math.sqrt(v / m)) for i, (_, v) in enumerate(top)))
        s += (
            f'<g><animateTransform attributeName="transform" type="scale" from="0" to="1" dur="0.9s" additive="sum" fill="freeze"/>'
            f'<polygon points="{poly}" fill="{RED}" fill-opacity=".22" stroke="{RED}" stroke-width="2"/></g>'
        )
        for i, (name, v) in enumerate(top):
            px, py = pt(i, 84 * math.sqrt(v / m))
            s += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="3.5" fill="{GREEN}"/>'
            lx, ly = pt(i, 104)
            s += text(f"{lx:.0f}", f"{ly:.0f}", name, 11.5, FG, 'text-anchor="middle"')

    s += text(476, 42, "> top languages", 14, GREEN)
    bx, bw = 476, 388
    s += rect(bx, 58, bw, 9, LINE, 'rx="4.5"')
    cur_x = bx
    palette = [RED, CORAL, AMBER, LIME, GREEN, BLUE]
    for i, (name, v) in enumerate(top):
        seg = bw * (v / total)
        col = palette[i % len(palette)]
        s += rect(cur_x, 58, max(seg - 2, 2), 9, col, 'rx="4"')
        cur_x += seg
        y = 100 + i * 31
        bar_w = max(bw * (v / total), 4)
        s += f'<circle cx="{bx + 6}" cy="{y - 4}" r="4.5" fill="{col}"/>'
        s += text(bx + 20, y, name, 12.5, FG)
        s += text(bx + bw, y, f"{v/total:.1%}", 12.5, col, 'text-anchor="end"')
        s += rect(bx, y + 7, bw, 4, LINE, 'rx="2"')
        s += (
            f'<rect x="{bx}" y="{y + 7}" width="{bar_w:.1f}" height="4" fill="{col}" rx="2">'
            f'<animate attributeName="width" from="0" to="{bar_w:.1f}" dur="0.9s" fill="freeze"/>'
            f'</rect>'
        )
    s += text(476, 286, "generated via GitHub GraphQL", 11, DIM)

    s += panel(16, 316, 868, 106)
    items = [
        ("public repos", repos["totalCount"], GREEN),
        ("commits · last 12 months", cc["totalCommitContributions"], RED),
        ("pull requests", u["pullRequests"]["totalCount"], GREEN),
        ("stars earned", sum(r["stargazerCount"] for r in repos["nodes"]), RED),
    ]
    for i, (label, v, col) in enumerate(items):
        x = 42 + i * 214
        if i > 0:
            s += rect(x - 20, 336, 1, 66, LINE)
        s += text(x, 348, label, 12, DIM) + text(x, 394, v, 34, col)

    cal = cc["contributionCalendar"]
    weeks = cal["weeks"][-52:]
    active_days = sum(1 for w in weeks for d in w["contributionDays"] if d["contributionCount"] > 0)
    s += panel(16, 436, 868, 224)
    s += text(38, 468, "> signal.trace(last_year)", 14, GREEN)
    s += text(862, 468, f'{cal["totalContributions"]} contributions · {active_days} active days', 12, DIM, 'text-anchor="end"')

    for w, week in enumerate(weeks):
        for d, day in enumerate(week["contributionDays"]):
            c = day["contributionCount"]
            if c == 0:
                col, op = EMPTY, "1"
            elif w < 3:
                col, op = RED, ".85"
            else:
                col = GREEN
                op = ".45" if c == 1 else (".75" if c < 4 else "1")
            cx_cell = 38 + w * 15.8
            anim = ""
            if c > 0:
                begin = (w * 0.08) % 4.0
                anim = f'<animate attributeName="opacity" values="{op};1;{op}" dur="4.2s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
            s += f'<rect x="{cx_cell:.1f}" y="{488 + d * 15.8:.1f}" width="11.5" height="11.5" fill="{col}" rx="2.5" opacity="{op}">{anim}</rect>'

    s += text(38, 636, "one red signal sweeps the year and fires every active day", 11.5, DIM)
    s += text(718, 636, "less", 11, DIM)
    for k, op in enumerate([".25", ".5", ".75", "1"]):
        s += rect(756 + k * 16, 625, 12, 12, GREEN, f'rx="2.5" opacity="{op}"')
    s += text(828, 636, "more", 11, DIM)
    save("stats.svg", 900, 676, s)

    sums = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    best = max(sums + [1])
    ws = panel(16, 10, 868, 210)
    for w, tot in enumerate(sums):
        x = 38 + w * 15.8
        h = 128 * (tot / best)
        bh = max(h, 2)
        ws += f'<line x1="{x + 6:.1f}" y1="10" x2="{x + 6:.1f}" y2="{165 - h:.1f}" stroke="{LINE}" stroke-width=".6" opacity=".45"/>'
        ws += (
            f'<rect x="{x:.1f}" y="{165 - bh:.1f}" width="11" height="{bh:.1f}" fill="{RED}" rx="2">'
            f'<animate attributeName="height" from="0" to="{bh:.1f}" dur="0.9s" fill="freeze"/>'
            f'<animate attributeName="y" from="165" to="{165 - bh:.1f}" dur="0.9s" fill="freeze"/>'
            f'</rect>'
        )
        if tot > 0:
            ws += f'<circle cx="{x + 5.5:.1f}" cy="{165 - h - 4:.1f}" r="2.2" fill="{GREEN}"/>'
    ws += text(38, 198, "52 weeks of contributions", 12, DIM)
    ws += text(862, 198, f'{cal["totalContributions"]} in the last year · best week {best}', 12, RED, 'text-anchor="end"')
    save("weeks.svg", 900, 232, ws)

def cards():
    for i, (repo, icon, desc, tags) in enumerate(PROJECTS):
        accent = GREEN if i == len(PROJECTS) - 1 else RED
        s = panel(4, 4, 432, 166)
        s += (
            f'<rect x="4" y="18" width="4" height="138" fill="{accent}" rx="2">'
            '<animate attributeName="opacity" values="1;.35;1" dur="2.6s" repeatCount="indefinite"/>'
            "</rect>"
        )
        s += text(24, 42, f"{icon}  {repo}", 17, FG, 'font-weight="bold"')
        s += text(414, 42, "open ↗", 12, DIM, 'text-anchor="end"')
        words, lines, cur = desc.split(), [], ""
        for w in words:
            if len(cur + " " + w) <= 46:
                cur = (cur + " " + w).strip()
            else:
                lines.append(cur); cur = w
        if cur:
            lines.append(cur)
        for li, line in enumerate(lines[:2]):
            s += text(24, 74 + li * 22, line, 12.5, DIM)
        tx = 24
        for ti, tag in enumerate(tags[:3]):
            tag_col = GREEN if ti == 0 else RED
            tw = len(tag) * 8.2 + 20
            s += f'<rect x="{tx}" y="124" width="{tw}" height="26" rx="13" fill="{BG}" stroke="{tag_col}" stroke-width="1"/>'
            s += text(tx + tw / 2, 141, tag, 11.5, tag_col, 'text-anchor="middle"')
            tx += tw + 8
        save(f"card{i}.svg", 440, 174, s)

if __name__ == "__main__":
    u = fetch()
    repos_count = u["repositories"]["totalCount"]
    contrib_count = u["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    header(repos_count, contrib_count)
    avatar()
    titles()
    stats(u)
    cards()
    if os.getenv("GITHUB_ACTIONS"):
        files = ["header.svg", "avatar.svg", "stats.svg", "weeks.svg", "t_about.svg", "t_work.svg", "t_contact.svg"] + [f"card{i}.svg" for i in range(len(PROJECTS))]
        subprocess.run(["git", "add"] + files, check=True)
