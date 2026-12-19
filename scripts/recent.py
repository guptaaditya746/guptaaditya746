"""Update only the marked portion of README.md."""
import html
import json
from pathlib import Path
import subprocess

owner = "guptaaditya746"
repos = []
page = 1
while len(repos) < 5:
    endpoint = f"users/{owner}/repos?type=owner&sort=pushed&direction=desc&per_page=100&page={page}"
    batch = json.loads(subprocess.check_output(["gh", "api", endpoint]))
    repos.extend(r for r in batch if not r["fork"] and not r["private"] and r["pushed_at"])
    if len(batch) < 100:
        break
    page += 1

rows = ["| Repository | Description | Last push (UTC) |", "| :-- | :-- | :-- |"]
for repo in repos[:5]:
    name = repo["name"]
    description = " ".join((repo["description"] or "—").split())
    # Keep repository metadata from introducing markup, images or table cells.
    description = html.escape(description).translate(
        {ord(c): f"&#{ord(c)};" for c in r"\|`[]!*_~"})
    rows.append(f"| [{name}](https://github.com/{owner}/{name}) | {description} | {repo['pushed_at'][:10]} |")

path = Path("README.md")
readme = path.read_text()
start, end = "<!-- RECENT:START -->", "<!-- RECENT:END -->"
if readme.count(start) != 1 or readme.count(end) != 1 or readme.index(start) >= readme.index(end):
    raise ValueError("Missing or ambiguous recent repository markers")
path.write_text(readme.split(start)[0] + start + "\n\n" + "\n".join(rows)
                + "\n\n" + end + readme.split(end)[1])
