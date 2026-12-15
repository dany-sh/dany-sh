"""Refresh the profile chart with public GitHub calendar aggregates."""
from datetime import date
from pathlib import Path
import json
import subprocess

QUERY = """
query {
  user(login: "dany-sh") {
    createdAt
    repositories(privacy: PUBLIC, ownerAffiliations: OWNER) { totalCount }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def render(user):
    calendar = user["contributionsCollection"]["contributionCalendar"]
    weeks = [w["contributionDays"] for w in calendar["weeks"]]
    days = [day for week in weeks for day in week]
    sums = [sum(day["contributionCount"] for day in week) for week in weeks]
    total = sum(sums)
    if len(days) < 365 or total != calendar["totalContributions"]:
        raise ValueError("Incomplete calendar from GitHub")
    first, last = (date.fromisoformat(day["date"]) for day in (days[0], days[-1]))
    active = sum(day["contributionCount"] > 0 for day in days)
    repos = int(user["repositories"]["totalCount"])
    joined = int(user["createdAt"][:4])
    metrics = [(f"{total:,}", "Contributions", "#ffac87"),
               (active, "Active days", "#86e2d3"),
               (repos, "Public repos", "#adbfff"),
               (joined, "Joined GitHub", "#fff6e6")]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="236" viewBox="0 0 800 236" role="img">',
           f'<title>{total:,} contributions on {active} days through {last}. {repos} public repositories. Joined in {joined}.</title>',
           '<rect width="800" height="236" rx="12" fill="#121b38"/>',
           '<g font-family="Arial, sans-serif" text-anchor="middle">']
    for i, (value, label, color) in enumerate(metrics):
        x = 112 + 192*i
        svg.append(f'<text x="{x}" y="53" font-size="38" font-weight="bold" fill="{color}">{value}</text>')
        svg.append(f'<text x="{x}" y="81" font-size="18" fill="#fff6e6">{label}</text>')
    step = 740 / len(sums)
    for i, count in enumerate(sums):
        height = max(3, round(82 * count / max(1, max(sums))))
        color = "#ffac87" if count > 300 else "#db7790" if count > 100 else "#9183cf" if count else "#354163"
        svg.append(f'<rect x="{30 + step*i:.1f}" y="{184-height}" width="10" height="{height}" rx="2" fill="{color}"/>')
    for x, label in [(76, first.strftime("%b %Y")), (400, "Weekly contributions"), (704, last.strftime("%b %d, %Y"))]:
        svg.append(f'<text x="{x}" y="215" font-size="16" fill="#adbfff">{label}</text>')
    return "\n".join(svg + ["</g></svg>", ""])


if __name__ == "__main__":
    result = subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + QUERY])
    chart = render(json.loads(result)["data"]["user"])
    Path("activity.svg").write_text(chart, encoding="utf-8")
