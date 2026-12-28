import os, json, math, urllib.request
from html import escape

# ===== PERSONNALISEZ ICI =====
NAME = "Mehdi"
TAGLINE = "Full-stack : Java, Spring Boot, Angular"
ABOUT = """Étudiant en 4e année de génie informatique au Maroc.
Je construis des applications web full-stack et des microservices."""
# =============================

USER = os.getenv("GITHUB_REPOSITORY_OWNER", "votre-pseudo")
BG, FG, DIM, A, B = "#101a2b", "#eef3fa", "#8393ad", "#ffb84d", "#4dd4e6"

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

def text(x, y, s, size=14, fill=FG, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(str(s))}</text>'

def save(name, h, body):
    style = ("text{font-family:ui-monospace,Consolas,monospace}"
             ".cur{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}")
    open(name, "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" width="900">'
        f'<style>{style}</style><rect width="900" height="{h}" rx="14" fill="{BG}"/>{body}</svg>')

def header():
    s = text(40, 45, f"~/{USER} $ whoami", 14, DIM)
    s += text(40, 118, NAME.upper(), 56, FG, 'font-weight="bold"')
    s += text(40, 165, "$ " + TAGLINE, 18, B)
    s += f'<rect class="cur" x="{62 + len(TAGLINE)*10.9:.0f}" y="149" width="10" height="20" fill="{B}"/>'
    s += text(40, 205, "MAROC", 13, A)
    save("header.svg", 230, s)

def stats(u):
    repos, cc = u["repositories"], u["contributionsCollection"]
    langs = {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    s = text(30, 35, "> langages", 15, B)
    for i, (n, v) in enumerate(sorted(langs.items(), key=lambda x: -x[1])[:6]):
        y, p = 65 + i*30, v/total
        s += text(30, y, n) + text(870, y, f"{p:.1%}", 14, A, 'text-anchor="end"')
        s += f'<rect x="200" y="{y-10}" width="{590*p:.0f}" height="10" rx="5" fill="{A if i%2==0 else B}"/>'
    items = [("dépôts publics", repos["totalCount"]), ("commits (12 mois)", cc["totalCommitContributions"]),
             ("pull requests", u["pullRequests"]["totalCount"]),
             ("étoiles", sum(r["stargazerCount"] for r in repos["nodes"]))]
    for i, (label, v) in enumerate(items):
        x = 30 + i*220
        s += text(x, 265, label, 13, DIM) + text(x, 305, v, 32, A)
    cal = cc["contributionCalendar"]
    s += text(30, 350, f'> {cal["totalContributions"]} contributions cette année', 15, B)
    for w, week in enumerate(cal["weeks"][-53:]):
        for d, day in enumerate(week["contributionDays"]):
            c = day["contributionCount"]
            op = 0.08 if c == 0 else min(1, 0.35 + c/10)
            s += f'<rect x="{30+w*16}" y="{368+d*16}" width="12" height="12" rx="3" fill="{B}" opacity="{op:.2f}"/>'
    save("stats.svg", 500, s)

def readme():
    open("README.md", "w", encoding="utf-8").write(f"""<img src="header.svg" width="100%" alt="{NAME}">

## À propos

{ABOUT}

<img src="stats.svg" width="100%" alt="Statistiques GitHub">

## Projets

| Projet | Description | Technologies |
|---|---|---|
| ERP station-service | ERP modulaire en microservices | Spring Boot, Angular |
| Dons de sang | Gestion des donneurs, stocks et alertes | Java, microservices |
| ebank-bot | Chatbot bancaire | Spring AI, OpenAI, Eureka |

## Contact

[![GitHub](https://img.shields.io/badge/GitHub-{USER.replace('-', '--')}-ffb84d)](https://github.com/{USER})
""")

if __name__ == "__main__":
    header()
    stats(fetch())
    if not os.path.exists("README.md"):
        readme()
