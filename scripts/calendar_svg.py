"""Draw the public contribution grid and a snake following each week."""
import json
from pathlib import Path
import subprocess
import sys

query = """{user(login:"guptaaditya746"){
  contributionsCollection{contributionCalendar{weeks{
    contributionDays{weekday contributionCount}
  }}}
}}"""
response = json.loads(subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + query]))
weeks = response["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
palettes = {
    "light": ["#e6ecf3", "#9ae5df", "#44bdb7", "#138488", "#07555d", "#7135db"],
    "dark": ["#252f40", "#10545e", "#15888b", "#37c3ba", "#8af6dc", "#c29aff"],
}
dest = Path(sys.argv[1])
dest.mkdir(exist_ok=True, parents=True)
for theme, colors in palettes.items():
    width = len(weeks) * 16
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 112">',
           '<title>Contributions over the past year</title>',
           '<style>@media(prefers-reduced-motion:reduce){.snake{display:none}}</style>']
    route = ["M-15 8"]
    for i, week in enumerate(weeks):
        x = i * 16
        for day in week["contributionDays"]:
            y = day["weekday"] * 16
            color = colors[min(4, day["contributionCount"].bit_length())]
            svg.append(f'<rect x="{x+2}" y="{y+2}" width="12" height="12" rx="2" fill="{color}"/>')
        route.append(f'H{x+8}V{8 if i % 2 else 104}')
    route.append(f'H{width+120}')
    svg.append(f'<g class="snake" fill="{colors[-1]}">')
    for i in reversed(range(6)):
        r = 7 - i // 2
        svg.append(f'<g opacity="{1-i*.1:.1f}">')
        svg.append(f'<g><animateMotion path="{"".join(route)}" dur="32s" begin="{i*.08-1:.2f}s" repeatCount="indefinite" rotate="auto"/>')
        svg.append(f'<rect x="{-r}" y="{-r}" width="{2*r}" height="{2*r}" rx="2"/>')
        if i == 0:
            svg.append('<path fill="white" d="M1 -5h3v3H1z M1 2h3v3H1z"/>')
        svg.append('</g></g>')
    svg.append('</g></svg>')
    (dest / f"contributions-{theme}.svg").write_text("\n".join(svg))
