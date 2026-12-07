"""Parses the FIA 2026 Formula 1 Regulations, Section B [Sporting] (Issue 09, 1 Oct 2026) into
data/laws/<edition>.json, in the same shape as cricket: {article: {title, text, sections: {id: text}}}.
Articles are the second level of the FIA numbering (B1.8 Driving), sections the third (B1.8.6).
An article with no numbered parts, or the text before its first part, is kept under the article's own id.
Build once with: python -m sports.f1.laws"""
import json, os, re

LAWS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "laws")
SOURCES = {"f1_sporting_2026": "f1_sporting_2026.pdf"}
HEAD_RE = re.compile(r"^(B\d{1,2}\.\d{1,2}(?:\.\d{1,2})?)\s+([A-Z(].*)$")
NOISE_RE = re.compile(r"^(SECTION B: SPORTING REGULATIONS|B|0|B\d{1,3}|\d{4} Formula 1 Regulations.*|©\d{4} Fédération.*|"
                      r"\d{2} \w+ \d{4}|Issue \d+)$")
FIRST_ARTICLE, APPENDICES = "B1.1", "APPENDIX B1"


def edition_for(date):
    """Only the 2026 edition is stored, so every date uses it. Older seasons number the same rules differently."""
    return "f1_sporting_2026"


def clean(text):
    return re.sub(r"[\s\xa0]+", " ", text).strip()


def read_pages(path):
    from pypdf import PdfReader
    return [[clean(l) for l in (p.extract_text() or "").splitlines() if l.strip()] for p in PdfReader(path).pages]


def parse_lines(lines):
    laws, sid = {}, None
    for line in lines:
        if NOISE_RE.match(line):
            continue
        m = HEAD_RE.match(line)
        if line.startswith(APPENDICES) and laws:
            break
        if m:
            number = m.group(1)
            article = ".".join(number.split(".")[:2])
            known = laws.get(article, {}).get("sections", {})
            if number not in known and (article in laws or number == article):
                if number == article:
                    laws[article] = {"title": m.group(2).strip(), "text": "", "sections": {}}
                sid = number
                laws[article]["sections"][sid] = f"{sid} {m.group(2)}\n"
                continue
        if sid:
            laws[".".join(sid.split(".")[:2])]["sections"][sid] += line + "\n"
    for law in laws.values():
        law["text"] = "".join(law["sections"].values())
    return laws


def body(lines):
    """Skips the contents pages: the body starts at the second line that opens article B1.1."""
    starts = [i for i, l in enumerate(lines) if l.startswith(FIRST_ARTICLE + " ")]
    return lines[starts[1]:] if len(starts) > 1 else lines


def parse_pages(pages):
    return parse_lines(body([line for page in pages for line in page]))


def build_all():
    for edition, name in SOURCES.items():
        laws = parse_pages(read_pages(os.path.join(LAWS_DIR, name)))
        with open(os.path.join(LAWS_DIR, f"{edition}.json"), "w", encoding="utf-8") as f:
            json.dump(laws, f, ensure_ascii=False, indent=1)
        print(edition, len(laws), "articles,", sum(len(l["sections"]) for l in laws.values()), "sections")


if __name__ == "__main__":
    build_all()
