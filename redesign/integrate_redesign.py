from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "site" / "oak-lucy-research-guide.html"
FRAGMENTS = ROOT / "redesign" / "fragments"


def extract_style(source: str) -> str:
    match = re.search(r"<style>(.*?)</style>", source, flags=re.S)
    if not match:
        raise RuntimeError("fragment is missing its shared style block")
    return match.group(1).strip()


def extract_figures(source: str) -> list[str]:
    figures = re.findall(r'<figure class="mechanism[^\"]*".*?</figure>', source, flags=re.S)
    if not figures:
        raise RuntimeError("fragment is missing figures")
    return figures


def replace_paper_figure(document: str, paper_id: str, figure: str) -> str:
    pattern = re.compile(
        rf'(<article class="paper" id="{paper_id}".*?)(<figure class="mechanism[^\"]*".*?</figure>)(.*?</article>)',
        flags=re.S,
    )
    updated, count = pattern.subn(lambda match: match.group(1) + figure + match.group(3), document, count=1)
    if count != 1:
        raise RuntimeError(f"expected one figure in {paper_id}, replaced {count}")
    return updated


def replace_roadmap_figure(document: str, figure: str) -> str:
    pattern = re.compile(
        r'(<section class="section" id="roadmap".*?)(<figure class="mechanism[^\"]*".*?</figure>)(.*?<div class="roadmap">)',
        flags=re.S,
    )
    updated, count = pattern.subn(lambda match: match.group(1) + figure + match.group(3), document, count=1)
    if count != 1:
        raise RuntimeError(f"expected one Lucy roadmap figure, replaced {count}")
    return updated


document = GUIDE.read_text()
document = re.sub(r'\n?\s*<style id="oak-redesign-shell">.*?</style>', "", document, flags=re.S)
document = re.sub(r'\n?\s*<style id="oak-redesign-diagrams">.*?</style>', "", document, flags=re.S)

source_a = (FRAGMENTS / "diagrams-a.html").read_text()
source_b = (FRAGMENTS / "diagrams-b.html").read_text()
figures_a = extract_figures(source_a)
figures_b = extract_figures(source_b)

if len(figures_a) != 6 or len(figures_b) != 6:
    raise RuntimeError(f"expected 6 + 6 figures, found {len(figures_a)} + {len(figures_b)}")

for index, figure in enumerate(figures_a, start=1):
    document = replace_paper_figure(document, f"paper-{index:02d}", figure)

for index, figure in enumerate(figures_b[:5], start=7):
    document = replace_paper_figure(document, f"paper-{index:02d}", figure)

document = replace_roadmap_figure(document, figures_b[5])

shell_css = (FRAGMENTS / "shell-reader.css").read_text().strip()
diagram_css = "\n\n".join((extract_style(source_a), extract_style(source_b)))
styles = (
    f'\n  <style id="oak-redesign-shell">\n{shell_css}\n  </style>\n'
    f'  <style id="oak-redesign-diagrams">\n{diagram_css}\n  </style>\n'
)
document = document.replace("</head>", styles + "</head>", 1)

GUIDE.write_text(document)
print(f"integrated {len(figures_a) + len(figures_b)} figures and two redesign style layers into {GUIDE}")
