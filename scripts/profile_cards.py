"""Render profile cards from the public GitHub GraphQL API using gh."""
import json
import subprocess
from collections import Counter
from datetime import date, timedelta
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
USER = "sgshiv001"


def query(fields):
    request = '{ user(login: "' + USER + '") { ' + fields + ' } }'
    result = subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + request])
    return json.loads(result)["data"]["user"]


def calendar_days(created):
    end = date.today()
    days = {}
    while end >= created:
        start = max(created, end - timedelta(days=364))
        fields = f'contributionsCollection(from:"{start}T00:00:00Z", to:"{end}T23:59:59Z")'
        calendar = query(fields + " { contributionCalendar { weeks { contributionDays { date contributionCount } } } }")
        for week in calendar["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for day in week["contributionDays"]:
                stamp = date.fromisoformat(day["date"])
                if start <= stamp <= end:
                    days[stamp] = day["contributionCount"]
        end = start - timedelta(days=1)
    return days


def draw_text(x, y, value, size=20, color="#eaf2ff", weight=500, anchor="start"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')


def card(name, title, elements):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="500" height="276" viewBox="0 0 500 276">
<title>{title}</title>
<defs>
  <linearGradient id="sky" x2="1" y2=".6"><stop stop-color="#081120"/><stop offset="1" stop-color="#172751"/></linearGradient>
  <linearGradient id="accent"><stop stop-color="#67e8f9"/><stop offset="1" stop-color="#a78bfa"/></linearGradient>
  <pattern id="dots" width="13" height="13" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="1" fill="#83cfff" opacity=".23"/></pattern>
</defs>
<rect width="500" height="276" rx="12" fill="url(#sky)"/>
<rect x="357" width="143" height="61" fill="url(#dots)"/>
<rect x="26" y="59" width="448" height="2" fill="url(#accent)"/>
<g font-family="Arial, Helvetica, sans-serif">
{draw_text(26, 40, title, 26, "#f8faff", 700)}
{chr(10).join(elements)}
</g>
</svg>
"""
    (ROOT / "assets" / (name + ".svg")).write_text(svg, encoding="utf-8")


def main():
    profile = query("""createdAt followers { totalCount }
        repositories(first:100, privacy:PUBLIC, ownerAffiliations:OWNER, isFork:false) {
          totalCount nodes { stargazerCount languages(first:100, orderBy:{field:SIZE,direction:DESC}) {
            edges { size node { name } } } } }""")
    repos = profile["repositories"]
    if len(repos["nodes"]) != repos["totalCount"]:
        raise ValueError("Repository list needs pagination")
    days = calendar_days(date.fromisoformat(profile["createdAt"][:10]))
    today = date.today()
    active = sorted(day for day, count in days.items() if count)
    longest = run = 0
    previous = None
    for day in active:
        run = run + 1 if previous and (day - previous).days == 1 else 1
        longest = max(longest, run)
        previous = day
    current = run if previous and previous >= today - timedelta(days=1) else 0
    total = sum(count for day, count in days.items() if (today - day).days < 365)
    stats = [(total, "Contributions · 365 days"), (repos["totalCount"], "Public repositories"),
             (profile["followers"]["totalCount"], "Followers"),
             (sum(repo["stargazerCount"] for repo in repos["nodes"]), "Stars received")]
    items = []
    for i, (value, label) in enumerate(stats):
        x, y = 26 + 241 * (i % 2), 117 + 94 * (i // 2)
        items.append(draw_text(x, y, value, 44, "#72e8fa" if i % 2 == 0 else "#bcaaff", 700))
        items.append(draw_text(x, y + 28, label, 17, "#c3d5f6"))
    card("stats", "GitHub Stats", items)

    items = ['<circle cx="123" cy="166" r="81" fill="#0c1930" stroke="url(#accent)" stroke-width="5"/>',
             draw_text(123, 168, current, 53, "#78edff", 700, "middle"),
             draw_text(123, 197, "Current streak", 17, "#c3d5f6", 500, "middle"),
             draw_text(250, 120, longest, 35, "#bcaaff", 700),
             draw_text(250, 146, "Longest streak", 19),
             draw_text(250, 206, len(active), 35, "#72e8fa", 700),
             draw_text(250, 232, "Active days", 19)]
    card("streak", "Contribution Streak · Days", items)

    languages = Counter()
    for repo in repos["nodes"]:
        for edge in repo["languages"]["edges"]:
            languages[edge["node"]["name"]] += edge["size"]
    top = languages.most_common(5)
    top.append(("Other", languages.total() - sum(count for _, count in top)))
    colors = ["#67e8f9", "#818cf8", "#c4a1ff", "#5eead4", "#ffbd89", "#8398b8"]
    items = []
    left = 26
    for i, (language, count) in enumerate(top):
        share = count / languages.total()
        width = 448 * share
        x, y = 26 + 233 * (i % 2), 147 + 47 * (i // 2)
        items.append(f'<rect x="{left:.3f}" y="85" width="{width:.3f}" height="16" fill="{colors[i]}"/>')
        items.append(f'<circle cx="{x+6}" cy="{y-7}" r="6" fill="{colors[i]}"/>')
        items.append(draw_text(x + 22, y, language, 18))
        items.append(draw_text(x + 205, y, f"{share:.1%}", 18, colors[i], 700, "end"))
        left += width
    card("languages", "Most Used Languages", items)


if __name__ == "__main__":
    main()
