import os, json, math, base64, random, subprocess, urllib.request
from html import escape

# ===== PERSONNALISEZ ICI =====
NAME = ["EL-MEHDI", "EZ-ZAHRAOUI"]
TAGLINE = "Java, Spring Boot, Angular"
ABOUT = """Étudiant en **5e année de génie informatique et réseaux** à l'EMSI.
Je construis des applications web **full-stack** et des **microservices**, et je m'intéresse à l'**IA**."""
PROJECTS = [  # (dépôt, ligne 1, ligne 2, technologies)
    ("ERP_station", "ERP modulaire pour station-service", "en microservices", "Java · Spring Boot · Angular"),
    ("ebank-ms-app", "Application bancaire", "en microservices", "Java · Spring"),
    ("GoWay", "Projet web", "", "JavaScript"),
    ("djangoQuizProject", "Quiz éducatif (projet forké)", "", "Python · Django"),
]
LINKEDIN = ""  # ex. "https://www.linkedin.com/in/votre-profil"
# =============================

USER = os.getenv("GITHUB_REPOSITORY_OWNER", "elmehdi-ezzahraoui")
BG, FG, DIM, A, B, LINE = "#07120d", "#e8f5ee", "#7fa08f", "#39d98a", "#b6f36a", "#173526"

# Police pixel 5x7 : une valeur (0-31) par ligne
F = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ-", """14,17,17,31,17,17,17 30,17,30,17,17,17,30 14,17,16,16,16,17,14
30,17,17,17,17,17,30 31,16,30,16,16,16,31 31,16,30,16,16,16,16 14,17,16,23,17,17,14 17,17,31,17,17,17,17
14,4,4,4,4,4,14 7,2,2,2,2,18,12 17,18,28,18,17,17,17 16,16,16,16,16,16,31 17,27,21,17,17,17,17
17,25,21,19,17,17,17 14,17,17,17,17,17,14 30,17,17,30,16,16,16 14,17,17,17,21,18,13 30,17,17,30,18,17,17
15,16,14,1,1,1,30 31,4,4,4,4,4,4 17,17,17,17,17,17,14 17,17,17,17,17,10,4 17,17,17,21,21,27,17
17,10,4,4,4,10,17 17,10,4,4,4,4,4 31,1,2,4,8,16,31 0,0,0,31,0,0,0""".split()))

def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" {extra}/>'

def text(x, y, s, size=14, fill=FG, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(str(s))}</text>'

def pixel(x, y, word, s, fill):
    out = ""
    for i, ch in enumerate(word):
        for r, v in enumerate(map(int, F.get(ch, "0,0,0,0,0,0,0").split(","))):
            out += f'<g class="f" style="animation-delay:{i*.12:.2f}s">' + "".join(rect(x+i*6*s+c*s, y+r*s, s, s, fill) for c in range(5) if v >> (4-c) & 1) + "</g>"
    return out

def save(name, w, h, body):
    css = ("text{font-family:ui-monospace,Consolas,monospace}.p{animation:p 2.4s ease-in-out infinite}"
           "@keyframes p{50%{opacity:.15}}"
           ".f{animation:f .5s both}@keyframes f{from{opacity:0}}"
           ".g,.u,.z{transform-box:fill-box;animation:g 1.4s ease-out both}.u{animation-name:u;transform-origin:bottom}"
           ".z{animation-name:z;transform-origin:center}@keyframes g{from{transform:scaleX(0)}}"
           "@keyframes u{from{transform:scaleY(0)}}@keyframes z{from{transform:scale(0)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    open(name, "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}"><style>{css}</style>'
        + rect(0, 0, w, h, BG, 'rx="14"') + body + "</svg>")

def header():
    s = text(40, 40, f"~/{USER} $ whoami", 14, DIM)
    for i, word in enumerate(NAME):
        s += pixel(43, 68+i*60, word, 6, A) + pixel(40, 65+i*60, word, 6, FG)
    s += text(40, 220, "$ " + TAGLINE, 17, B) + text(40, 252, "MAROC", 13, A)
    random.seed(7)  # réseau de microservices animé
    pts = [(530+random.random()*330, 30+random.random()*210) for _ in range(26)]
    for p in pts:
        for q in sorted(pts, key=lambda q: math.dist(p, q))[1:4]:
            s += f'<path d="M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}" stroke="{LINE}" stroke-width="2"/>'
    for i, p in enumerate(pts[:14]):
        q = sorted(pts, key=lambda q: math.dist(p, q))[1]
        s += f'<circle r="3" fill="{FG}"><animateMotion dur="{1.5+i%4*.5}s" repeatCount="indefinite" path="M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}"/></circle>'
    for i, (x, y) in enumerate(pts):
        s += f'<circle class="p" style="animation-delay:{i*.17:.2f}s" cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{A if i%3==0 else B}"/>'
    save("header.svg", 900, 275, s)

def avatar():
    def img(size):
        r = urllib.request.urlopen(f"https://github.com/{USER}.png?size={size}")
        return f"data:{r.headers.get_content_type()};base64," + base64.b64encode(r.read()).decode()
    pos = 'x="30" y="65" width="240" height="240"'
    s = ('<style>.x{animation:x 7s ease-in-out infinite}@keyframes x{0%,30%{opacity:1}50%,80%{opacity:0}100%{opacity:1}}</style>'
         '<filter id="v" color-interpolation-filters="sRGB"><feColorMatrix values=".07 .24 .02 0 0 .25 .85 .09 0 0 .15 .5 .05 0 0 0 0 0 1 0"/></filter>')
    s += pixel(63, 20, "PLAYER-I", 4, A) + f'<image {pos} href="{img(460)}"/>'
    s += f'<g class="x"><image {pos} filter="url(#v)" style="image-rendering:pixelated" href="{img(40)}"/></g>'
    save("avatar.svg", 300, 325, s)

def titles():
    for name, word in [("about", "A PROPOS"), ("work", "PROJETS"), ("contact", "CONTACT")]:
        w = len(word)*30 - 5
        x = (900 - w) / 2
        s = pixel(x, 18, word, 5, A) + rect(40, 34, x-70, 2, LINE, 'class="g"') + rect(x+w+30, 34, x-70, 2, LINE, 'class="g"')
        s += f'<circle class="p" cx="30" cy="35" r="5" fill="{B}"/><circle class="p" cx="870" cy="35" r="5" fill="{B}"/>'
        save(f"t_{name}.svg", 900, 70, s)

QUERY = """query($u:String!){user(login:$u){
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){
  totalCount nodes{stargazerCount languages(first:10){edges{size node{name}}}}}
 pullRequests{totalCount}
 contributionsCollection{totalCommitContributions contributionCalendar{
  totalContributions weeks{contributionDays{contributionCount}}}}}}"""

def fetch():
    req = urllib.request.Request("https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    return json.load(urllib.request.urlopen(req))["data"]["user"]

def stats(u):
    repos, cc, langs = u["repositories"], u["contributionsCollection"], {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda x: -x[1])[:6]
    s = text(30, 35, "> radar des langages", 15, B) + text(440, 35, "> langages principaux", 15, B)
    def pt(i, r):
        a = 2*math.pi*i/max(len(top), 3) - math.pi/2
        return f"{200+r*math.cos(a):.0f},{170+r*math.sin(a):.0f}"
    n = max(len(top), 3)
    for k in (30, 60, 90):
        s += f'<polygon points="{" ".join(pt(i,k) for i in range(n))}" fill="none" stroke="{LINE}"/>'
    if top:
        m = top[0][1]
        s += f'<polygon points="{" ".join(pt(i,90*math.sqrt(v/m)) for i,(_,v) in enumerate(top))}" class="z" fill="{A}" fill-opacity=".25" stroke="{A}" stroke-width="2"/>'
    for i, (name, v) in enumerate(top):
        x, y = pt(i, 112).split(",")
        s += text(x, y, name, 12, FG, 'text-anchor="middle"')
        y = 68 + i*32
        s += text(440, y, name, 13) + text(870, y, f"{v/total:.1%}", 13, A, 'text-anchor="end"')
        s += rect(440, y+7, 430, 4, LINE) + rect(440, y+7, 430*v/total, 4, A if i % 2 == 0 else B, 'class="g"')
    items = [("dépôts publics", repos["totalCount"]), ("commits (12 mois)", cc["totalCommitContributions"]),
             ("pull requests", u["pullRequests"]["totalCount"]),
             ("étoiles", sum(r["stargazerCount"] for r in repos["nodes"]))]
    for i, (label, v) in enumerate(items):
        x = 30 + i*220
        s += text(x, 310, label, 13, DIM) + text(x, 350, v, 32, A if i % 2 else B)
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"][-53:]
    s += text(30, 400, f'> {cal["totalContributions"]} contributions cette année', 15, B)
    sums = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    best = max(sums + [1])
    for w, week in enumerate(weeks):
        for d, day in enumerate(week["contributionDays"]):
            c = day["contributionCount"]
            pulse = f'class="p" style="animation-delay:{w*.05:.2f}s"' if c else ""
            s += rect(30+w*16, 418+d*16, 12, 12, B if c else LINE, f'rx="3" {pulse}')
        h = 90*sums[w]/best
        s += rect(30+w*16, 650-h, 12, h+2, A, f'class="u" style="animation-delay:{w*.03:.2f}s"')
    s += text(30, 565, f"> par semaine (record : {best})", 13, DIM)
    save("stats.svg", 900, 675, s)

def cards():
    for i, (repo, l1, l2, tech) in enumerate(PROJECTS):
        s = rect(0, 0, 6, 160, A if i % 2 == 0 else B, 'class="p"') + text(28, 42, repo, 20, FG, 'font-weight="bold"')
        s += text(28, 76, l1, 14, DIM) + text(28, 98, l2, 14, DIM) + text(28, 135, tech, 13, B)
        save(f"card{i}.svg", 440, 160, s)

def readme():
    links = "".join(f'<a href="https://github.com/{USER}/{p[0]}"><img src="card{i}.svg" width="49%" alt="{p[0]}"></a>\n'
                    for i, p in enumerate(PROJECTS))
    contact = f"[![GitHub](https://img.shields.io/badge/GitHub-{USER.replace('-', '--')}-39d98a?style=for-the-badge)](https://github.com/{USER})"
    if LINKEDIN:
        contact += f" [![LinkedIn](https://img.shields.io/badge/LinkedIn-contact-b6f36a?style=for-the-badge)]({LINKEDIN})"
    open("README.md", "w", encoding="utf-8").write(f"""<img src="header.svg" width="100%" alt="{' '.join(NAME)}">

<img src="t_about.svg" width="100%" alt="À propos">

<img src="avatar.svg" align="right" width="220" alt="Avatar">

{ABOUT}

- **Stack :** {TAGLINE}
- **Projets :** microservices, ERP, applications web
- **Ouvert à :** un stage PFE

<br clear="all">

<img src="stats.svg" width="100%" alt="Statistiques">

<img src="t_work.svg" width="100%" alt="Projets">

<p>
{links}</p>

<img src="t_contact.svg" width="100%" alt="Contact">

{contact}
""")

if __name__ == "__main__":
    header(); avatar(); titles(); stats(fetch()); cards(); readme()
    if os.getenv("GITHUB_ACTIONS"):
        subprocess.run(["git", "add", "avatar.svg", "t_about.svg", "t_work.svg", "t_contact.svg"] + [f"card{i}.svg" for i in range(len(PROJECTS))], check=True)
