"""Edit the short labels and DOIs below, then run python _scripts/research_fields.py.
Years and first authors come from publications.md. Commit the regenerated SVG too.
"""
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = [
    ("AI and comprehensive earthquake catalogs", "#22669d", [
        ("Neural phase picking", "10.1785/0220180319"),
        ("PALM earthquake cataloging", "10.1785/0220210111"),
        ("AI-PAL self-supervised picking", "10.1029/2025JB031294"),
        ("POSE focal mechanisms", "10.1029/2025JB032118"),
    ]),
    ("Fault zone structure and seismic hazard", "#087668", [
        ("Xiaojiang interseismic activity", "10.1016/j.tecto.2022.229364"),
        ("Fault geometry in Türkiye", "10.1016/j.eqs.2023.06.002"),
    ]),
    ("Seismic source complexity and scaling relationship", "#765399", [
        ("Silent slip in Türkiye", "10.1029/2024AV001457"),
        ("Quasi-repeating earthquakes", "10.1029/2024GL114367"),
        ("Zhongdian rupture complexity", "10.1785/0220250259"),
        ("Repeater recurrence scaling", "10.1029/2025JB033433"),
    ]),
    ("Earthquake triggering mechanism", "#a25218", [
        ("Yangbi foreshock triggering", "10.1029/2022JB024534"),
        ("Delaware Basin (preprint)", "10.22541/essoar.15015017/v1"),
    ]),
]


def references():
    papers = {}
    featured = {doi for _, _, works in FIELDS for _, doi in works}
    for line in (ROOT / "publications.md").read_text(encoding="utf-8").splitlines():
        starred = '★' in line
        line = re.sub(r'^<span [^>]*>★</span> ', "", line)
        match = re.search(r"\((\d{4})\)\. (.+?)\. \*[^*]+\*.*?https://doi.org/([^)]+)", line)
        if match:
            year, title, doi = match.groups()
            # Luo et al. on silent slip is the sole exception to the authorship rule.
            if (starred or doi in featured) and doi != "10.1029/2024AV001457":
                byline = line[:match.start()].replace("<sup>†</sup>", "")
                if not (byline.startswith("**Zhou, Y.**") or "**Y. Zhou**<sup>∗</sup>" in byline):
                    raise ValueError(f"Check first or corresponding authorship for {doi}")
            authors = re.sub(r"<sup>.*?</sup>|\*", "", line[:match.start()]).strip()
            author = authors.split(",")[0]
            pair = re.fullmatch(r"[^,]+, [^,]+ (?:and|&) (?:\w\. )+(.+)", authors)
            credit = author + (" & " + pair[1] if pair else " et al.")
            papers[doi] = (year, credit, re.sub(r"<[^>]+>", "", title))
    return papers


def draw():
    papers = references()
    rows = []
    y = 17
    for field, color, works in FIELDS:
        rows.append(f'<text x="0" y="{y}" fill="{color}" font-size="17" font-weight="bold">{escape(field)}</text>')
        y += 26
        rows.append(f'<path d="M49 {y-5} v{27*(len(works)-1)}" stroke="{color}" stroke-opacity=".45" stroke-width="1.5"/>')
        for label, doi in sorted(works, key=lambda work: papers[work[1]][0]):
            year, credit, title = papers[doi]
            href = f"https://doi.org/{doi}"
            tooltip = f"{credit} ({year}). {title}"
            rows.extend([
                f'<a href="{href}" transform="translate(0 {y})">',
                f'<title>{escape(tooltip)}</title>',
                '<rect y="-18" width="420" height="27" fill="transparent"/>',
                f'<text y="0">{year}</text>',
                f'<circle cx="49" cy="-5" r="4.5" fill="{color}"/>',
                f'<text x="65" fill="#176496">{escape(label)}</text>',
                f'<text x="419" text-anchor="end" fill="#505960">{escape(credit)}</text>',
                '</a>',
            ])
            y += 27
        y += 14
    height = y - 30
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 {height}" width="100%" role="group" aria-label="Representative papers by field and year" font-family="Arial, sans-serif" font-size="15" fill="#283643">',
        '<style>.research-timeline a:hover text, .research-timeline a:focus text {text-decoration: underline}</style>',
        *rows, '</svg>',
    ]
    (ROOT / "figures/research-fields.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")


if __name__ == "__main__":
    draw()
