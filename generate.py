import os, json, math, base64, subprocess, urllib.request
from html import escape

# ===== PERSONNALISEZ ICI =====
NAME = ["EL-MEHDI", "EZ-ZAHRAOUI"]
TAGLINE = "Java, Spring Boot, Angular + AI"
ABOUT = """Étudiant en **5e année de génie informatique et réseaux** à l'EMSI 🇲🇦.
Je construis des applications web **full-stack** et des **microservices**, avec un fort intérêt pour l'**IA**."""
ABOUT_ITEMS = [
    ("🧱", "Building:", "microservices Spring Boot / Spring Cloud & APIs REST"),
    ("🤖", "Exploring:", "agents IA, LLMs locaux, architectures distribuées"),
    ("🎯", "Open to:", "stage PFE (génie logiciel / full-stack / IA)"),
    ("💬", "Ask me about:", "Java, Spring, Angular, ERP, microservices"),
]
PROJECTS = [  # (dépôt, icône, description, [tags])
    ("ERP_station", "⛽", "ERP modulaire pour station-service en architecture microservices.", ["Java", "Spring Boot", "Angular"]),
    ("ebank-ms-app", "🏦", "Application bancaire distribuée avec services découplés et sécurité.", ["Java", "Spring", "Microservices"]),
    ("GoWay", "🧭", "Application web orientée mobilité et parcours interactifs.", ["JavaScript", "Web"]),
    ("djangoQuizProject", "🧠", "Plateforme de quiz éducatif (projet forké et adapté).", ["Python", "Django"]),
]
LINKEDIN = ""  # ex. "https://www.linkedin.com/in/votre-profil"
# =============================

USER = os.getenv("GITHUB_REPOSITORY_OWNER", "elmehdi-ezzahraoui")
BG, PANEL, FG, DIM = "#070d0a", "#0c1410", "#edf7f1", "#85a393"
GREEN, RED, LINE = "#39d98a", "#ff4d5a", "#1c3328"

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
                        cells.append(rect(px + s * 0.45, py + s * 0.45, s, s, shadow))
                    cells.append(rect(px, py, s, s, fill))
        out += f'<g class="f" style="animation-delay:{i*0.09:.2f}s">{"".join(cells)}</g>'
    return out

def save(name, w, h, body):
    css = (
        "text{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}"
        ".p{animation:p 2.4s ease-in-out infinite}@keyframes p{50%{opacity:.2}}"
        ".cur{animation:cur 1s steps(1,end) infinite}@keyframes cur{50%{opacity:0}}"
        ".f{animation:f .45s both}@keyframes f{from{opacity:0}}"
        ".g,.u,.z{transform-box:fill-box;animation:g 1.2s ease-out both}"
        ".u{animation-name:u;transform-origin:bottom}"
        ".z{animation-name:z;transform-origin:center}"
        "@keyframes g{from{transform:scaleX(0)}}"
        "@keyframes u{from{transform:scaleY(0)}}"
        "@keyframes z{from{transform:scale(0)}}"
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

def tree_art(cx=710, base_y=248):
    # Arbre / graphe de microservices stylisé façon capture 1
    branches = [
        (cx, base_y, cx, base_y - 78, 7),
        (cx, base_y - 52, cx - 62, base_y - 115, 4.5),
        (cx, base_y - 58, cx + 68, base_y - 122, 4.5),
        (cx - 35, base_y - 88, cx - 105, base_y - 150, 3),
        (cx - 12, base_y - 76, cx - 18, base_y - 168, 3),
        (cx + 25, base_y - 86, cx + 22, base_y - 172, 3),
        (cx + 55, base_y - 108, cx + 118, base_y - 152, 3),
    ]
    out = "".join(
        f'<path d="M{x1} {y1} Q{(x1+x2)/2} {min(y1,y2)-14} {x2} {y2}" fill="none" stroke="#284437" stroke-width="{w}" stroke-linecap="round"/>'
        for x1, y1, x2, y2, w in branches
    )
    leaves = [
        (-95,-155,RED),(-75,-172,GREEN),(-55,-145,GREEN),(-115,-135,GREEN),(-32,-178,RED),
        (-12,-188,GREEN),(14,-186,RED),(36,-174,GREEN),(68,-168,GREEN),(95,-162,RED),
        (118,-144,GREEN),(132,-124,RED),(-65,-122,RED),(48,-132,GREEN),(0,-152,GREEN),
        (-128,-112,RED),(82,-112,GREEN),(106,-102,RED),(-45,-164,GREEN),(25,-154,RED),
    ]
    for i, (dx, dy, col) in enumerate(leaves):
        x, y = cx + dx, base_y + dy
        out += f'<circle class="p" style="animation-delay:{i*0.14:.2f}s" cx="{x}" cy="{y}" r="{3.2 if i%2 else 4.2}" fill="{col}"/>'
    return out

def header(repos_count, contrib_count):
    s = (
        text(36, 38, f"~/{USER} $ whoami", 13, DIM)
        + text(864, 38, f"repos {repos_count} · {contrib_count} contributions", 12, DIM, 'text-anchor="end"')
        + rect(36, 50, 828, 1, LINE)
    )
    for i, word in enumerate(NAME):
        s += pixel(36, 76 + i * 58, word, 5.4, FG, shadow=RED if i % 2 == 0 else GREEN)
    s += (
        text(36, 212, "$ ", 16, GREEN)
        + text(54, 212, TAGLINE, 16, FG)
        + rect(54 + len(TAGLINE) * 9.6, 197, 10, 19, GREEN, 'class="cur"')
        + rect(36, 232, 828, 1, LINE)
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
        '<feColorMatrix values=".2 .7 .1 0 0 .3 .8 .1 0 0 .1 .3 .2 0 0 0 0 0 1 0"/></filter>'
    )
    s += f'<g clip-path="url(#avc)"><image {pos} href="{img(460)}"/>'
    s += f'<image {pos} filter="url(#v)" style="image-rendering:pixelated;opacity:.35" href="{img(40)}"/></g>'
    save("avatar.svg", 300, 350, s)

def titles():
    for name, word in [("about", "ABOUT-ME"), ("work", "PROJECTS"), ("contact", "CONTACT")]:
        w = len(word) * 28 - 4
        x = (900 - w) / 2
        s = (
            rect(32, 35, x - 56, 1.5, LINE, 'class="g"')
            + rect(x + w + 24, 35, 900 - 32 - (x + w + 24), 1.5, LINE, 'class="g"')
            + f'<circle class="p" cx="26" cy="35" r="4.5" fill="{RED}"/>'
            + f'<circle cx="{x - 16}" cy="35" r="3.5" fill="{GREEN}"/>'
            + pixel(x, 19, word, 4.6, FG, shadow=RED)
            + f'<circle cx="{x + w + 16}" cy="35" r="3.5" fill="{GREEN}"/>'
            + f'<circle class="p" cx="874" cy="35" r="4.5" fill="{RED}"/>'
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

    # Bloc 1 : Radar + Top langages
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
        s += f'<polygon points="{poly}" class="z" fill="{RED}" fill-opacity=".22" stroke="{RED}" stroke-width="2"/>'
        for i, (name, v) in enumerate(top):
            px, py = pt(i, 84 * math.sqrt(v / m))
            s += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="3.5" fill="{GREEN}"/>'
            lx, ly = pt(i, 104)
            s += text(f"{lx:.0f}", f"{ly:.0f}", name, 11.5, FG, 'text-anchor="middle"')

    s += text(476, 42, "> top languages", 14, GREEN)
    # Barre segmentée en haut
    bx, bw = 476, 388
    s += rect(bx, 58, bw, 9, LINE, 'rx="4.5"')
    cur_x = bx
    palette = [RED, "#ff7b54", "#f5b700", "#9be564", GREEN, "#20a4f3"]
    for i, (name, v) in enumerate(top):
        seg = bw * (v / total)
        col = palette[i % len(palette)]
        s += rect(cur_x, 58, max(seg - 2, 2), 9, col, 'rx="4"')
        cur_x += seg
        y = 100 + i * 31
        s += f'<circle cx="{bx + 6}" cy="{y - 4}" r="4.5" fill="{col}"/>'
        s += text(bx + 20, y, name, 12.5, FG)
        s += text(bx + bw, y, f"{v/total:.1%}", 12.5, col, 'text-anchor="end"')
    s += text(476, 286, "generated via GitHub GraphQL", 11, DIM)

    # Bloc 2 : KPIs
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

    # Bloc 3 : Signal trace
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"][-52:]
    active_days = sum(1 for w in weeks for d in w["contributionDays"] if d["contributionCount"] > 0)
    s += panel(16, 436, 868, 224)
    s += text(38, 468, "> signal.trace(last_year)", 14, GREEN)
    s += text(862, 468, f'{cal["totalContributions"]} contributions · {active_days} active days', 12, DIM, 'text-anchor="end"')

    for w, week in enumerate(weeks):
        for d, day in enumerate(week["contributionDays"]):
            c = day["contributionCount"]
            col = "#14221b" if c == 0 else (RED if w < 3 else GREEN)
            op = "1" if c == 0 else (".45" if c == 1 else (".75" if c < 4 else "1"))
            s += rect(38 + w * 15.8, 488 + d * 15.8, 11.5, 11.5, col, f'rx="2.5" opacity="{op}"')

    s += text(38, 636, "pulse sweeps the year and highlights active days", 11.5, DIM)
    s += text(718, 636, "less", 11, DIM)
    for k, op in enumerate([".25", ".5", ".75", "1"]):
        s += rect(756 + k * 16, 625, 12, 12, GREEN, f'rx="2.5" opacity="{op}"')
    s += text(828, 636, "more", 11, DIM)
    save("stats.svg", 900, 676, s)

    # Graphique secondaire en bas (style capture 3)
    sums = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    best = max(sums + [1])
    ws = panel(16, 10, 868, 210)
    for w, tot in enumerate(sums):
        x = 38 + w * 15.8
        h = 128 * (tot / best)
        col = RED if tot >= best * 0.65 else GREEN
        ws += f'<line x1="{x + 6:.1f}" y1="10" x2="{x + 6:.1f}" y2="{165 - h:.1f}" stroke="{LINE}" stroke-width=".6" opacity=".45"/>'
        ws += rect(x, 165 - h, 11, max(h, 2), col, f'rx="2" class="u" style="animation-delay:{w*0.02:.2f}s"')
    ws += text(38, 198, "52 weeks of contributions", 12, DIM)
    ws += text(862, 198, f'{cal["totalContributions"]} in the last year · best week {best}', 12, GREEN, 'text-anchor="end"')
    save("weeks.svg", 900, 232, ws)

def cards():
    for i, (repo, icon, desc, tags) in enumerate(PROJECTS):
        accent = RED if i % 2 == 0 else GREEN
        s = panel(4, 4, 432, 166)
        s += rect(4, 18, 4, 138, accent, 'rx="2"')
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
        for tag in tags[:3]:
            tw = len(tag) * 8.2 + 20
            s += f'<rect x="{tx}" y="124" width="{tw}" height="26" rx="13" fill="{BG}" stroke="{accent}" stroke-width="1"/>'
            s += text(tx + tw / 2, 141, tag, 11.5, accent, 'text-anchor="middle"')
            tx += tw + 8
        save(f"card{i}.svg", 440, 174, s)

def readme():
    links = "\n".join(
        f'<a href="https://github.com/{USER}/{p[0]}"><img src="card{i}.svg" width="49%" alt="{p[0]}"></a>'
        for i, p in enumerate(PROJECTS)
    )
    bullets = "\n".join(f"{ic} **{k}** {v}" for ic, k, v in ABOUT_ITEMS)
    contact = (
        f"[![GitHub](https://img.shields.io/badge/GitHub-{USER.replace('-', '--')}-0c1410?style=for-the-badge&logo=github&logoColor=39d98a&labelColor=070d0a)](https://github.com/{USER})"
    )
    if LINKEDIN:
        contact += f" [![LinkedIn](https://img.shields.io/badge/LinkedIn-Profil-0c1410?style=for-the-badge&logo=linkedin&logoColor=ff4d5a&labelColor=070d0a)]({LINKEDIN})"

    content = f"""<img src="header.svg" width="100%" alt="{' '.join(NAME)}">

<img src="t_about.svg" width="100%" alt="À propos">

<img src="avatar.svg" align="right" width="235" alt="Avatar">

{ABOUT}

{bullets}

<details>
<summary><code>$ cat about.json --verbose</code> (cliquer pour déplier)</summary>

```json
{{
  "name": "{' '.join(NAME)}",
  "role": "5e année Génie Informatique & Réseaux (EMSI)",
  "stack": ["Java", "Spring Boot", "Angular"],
  "focus": ["Microservices", "ERP", "AI"],
  "availability": "PFE Internship"
}}
