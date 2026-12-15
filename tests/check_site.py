#!/usr/bin/env python3
"""Static checks for the personal site. Run: python3 -I tests/check_site.py"""
import hashlib
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_ASSET_BYTES = 300 * 1024
# SHA-256 of the personal phone number's 10 digits. The number itself must never
# appear in a tracked file, so we compare hashes of digit runs instead.
PHONE_SHA256 = "853009d4a5925e4c3150f6517343849a1d40f688cd6c87bc3469d6b4f6e7c25a"
DIGIT_RUN_RE = re.compile(r"\+?\d[\d\s.\-()\u2010-\u2015\u2212]{8,}\d")
# resume.pdf is supplied separately (phone-free export). 
SKIP_EXISTENCE = {"resume.pdf"}


def contains_phone(text):
    for m in DIGIT_RUN_RE.finditer(text):
        digits = re.sub(r"\D", "", m.group())
        for i in range(len(digits) - 9):
            if hashlib.sha256(digits[i:i + 10].encode()).hexdigest() == PHONE_SHA256:
                return True
    return False

REQUIRED_HREFS = [
    "resume.pdf",
    "https://www.linkedin.com/in/rahul-deshmukh-purdue",
    "https://github.com/rahuldeshmukh43",
    "https://scholar.google.com/citations?user=eELNH3wAAAAJ&hl=en",
    "https://orcid.org/0009-0008-1525-4421",
    "mailto:rahul.deshmukh43@gmail.com",
    "https://openaccess.thecvf.com/content/CVPR2026F/papers/Deshmukh_EpiMask_Leveraging_Epipolar_Distance_Based_Masks_in_Cross-Attention_for_Satellite_CVPRF_2026_paper.pdf",
    "https://arxiv.org/abs/2603.21463",
    "https://github.com/rahuldeshmukh43/epimask",
    "https://ieeexplore.ieee.org/document/11268540",
    "https://arxiv.org/abs/2503.12706",
    "https://satdepth.pythonanywhere.com/",
    "https://github.com/rahuldeshmukh43/satdepth",
    "https://isprs-archives.copernicus.org/articles/XLVIII-M-3-2023/211/2023/",
    "https://arxiv.org/abs/2302.12301",
    "https://github.com/rahuldeshmukh43/DIY_Hangboard",
    "https://image2026.abstractcentral.com/viewer?TAG_ACTION=SECURE_FILE_DOWNLOAD&VIEW_FILE_KEY=voX17U5KaZjgB38snVPk6aXmQjTECAtW16CqoaV9C8VTQ64c8xDBGZ78Ewu8rDBQ1K4wyS169VwepYfiZeQcQnT5SQbNBpHGTY",
]


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children, self.text = [], []

    @property
    def classes(self):
        return (self.attrs.get("class") or "").split()

    def all_text(self):
        return "".join(self.text) + "".join(c.all_text() for c in self.children)

    def iter(self):
        yield self
        for c in self.children:
            yield from c.iter()

    def find_all(self, pred):
        return [n for n in self.iter() if pred(n)]


VOID = {"meta", "link", "img", "br", "hr", "input", "source"}


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", [], None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.cur)
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.text.append(data)


def exists_exact_case(rel):
    path = ROOT
    for part in Path(rel).parts:
        if not path.is_dir() or part not in os.listdir(path):
            return False
        path = path / part
    return True


def check():
    errors = []
    index = ROOT / "index.html"
    if not index.exists():
        return ["index.html missing"]
    tb = TreeBuilder()
    tb.feed(index.read_text(encoding="utf-8"))
    root = tb.root

    titles = root.find_all(lambda n: n.tag == "title")
    if not titles or "Rahul Deshmukh" not in titles[0].all_text():
        errors.append("<title> must contain 'Rahul Deshmukh'")

    metas = root.find_all(lambda n: n.tag == "meta")
    meta_names = {m.attrs.get("name") for m in metas}
    for name in ("viewport", "description"):
        if name not in meta_names:
            errors.append(f"missing meta[name={name}]")
    og = [m for m in metas if m.attrs.get("property") == "og:image"]
    if not og or not og[0].attrs.get("content", "").startswith("https://rahuldeshmukh43.github.io/"):
        errors.append("og:image must be an absolute https://rahuldeshmukh43.github.io/ URL")

    tag = root.find_all(lambda n: n.tag == "p" and "tagline" in n.classes)
    if not tag or tag[0].all_text().strip() != "Bay Area, CA":
        errors.append("header tagline must be exactly 'Bay Area, CA'")

    bio_sec = root.find_all(lambda n: n.tag == "section" and n.attrs.get("id") == "bio")
    bio = bio_sec[0].all_text() if bio_sec else ""
    for phrase in ("PhD in Electrical and Computer Engineering", "MS in Mechanical Engineering", "BS in Mechanical Engineering", "BITS Pilani", "Purdue",
                   "remote sensing", "medical imaging", "seismic imaging", "finite element method", "generative AI"):
        if phrase not in bio:
            errors.append(f"bio must mention: {phrase}")

    ids = [n.attrs.get("id") for n in root.find_all(lambda n: n.tag == "section")]
    if ids != ["bio", "projects", "publications", "recreation"]:
        errors.append(f"section ids/order wrong: {ids}")

    hrefs = {n.attrs.get("href") for n in root.find_all(lambda n: n.tag == "a")}
    for h in REQUIRED_HREFS:
        if h not in hrefs:
            errors.append(f"missing link: {h}")

    pubs = root.find_all(lambda n: n.tag == "ol" and "pubs" in n.classes)
    items = [c for c in pubs[0].children if c.tag == "li"] if pubs else []
    if pubs and "reversed" in pubs[0].attrs:
        errors.append("ol.pubs must number 1..N from most recent (no 'reversed')")
    if len(items) != 5:
        errors.append(f"ol.pubs must have 5 items, has {len(items)}")
    else:
        if "seismic" not in items[0].all_text().lower():
            errors.append("first publication must be the SEG IMAGE 2026 seismic paper")
        if "EpiMask" not in items[1].all_text():
            errors.append("second publication must be EpiMask")
        last_hrefs = {a.attrs.get("href", "") for a in items[-1].find_all(lambda n: n.tag == "a")}
        if not any("2302.12301" in h for h in last_hrefs):
            errors.append("last publication must link arXiv 2302.12301")

    def section(sid):
        s = root.find_all(lambda n: n.tag == "section" and n.attrs.get("id") == sid)
        return s[0] if s else Node("x", [], None)

    cards = section("projects").find_all(lambda n: n.tag == "article" and "card" in n.classes)
    if len(cards) != 2 or "EpiMask" not in cards[0].all_text() or "SatDepth" not in cards[1].all_text():
        errors.append("#projects must have 2 cards: EpiMask then SatDepth")
    rec = section("recreation").find_all(lambda n: n.tag == "article" and "card" in n.classes)
    if len(rec) != 1 or "Hangboard" not in rec[0].all_text():
        errors.append("#recreation must have 1 card containing 'Hangboard'")

    locals_ = []
    for n in root.iter():
        if n.tag == "img" and not (n.attrs.get("alt") or "").strip():
            errors.append(f"img missing alt: {n.attrs.get('src')}")
        for attr in ("src", "href"):
            v = n.attrs.get(attr)
            if v and not re.match(r"^(https?:|mailto:|#)", v):
                locals_.append(v)
    for rel in locals_:
        if rel in SKIP_EXISTENCE:
            continue
        if not exists_exact_case(rel):
            errors.append(f"local file missing (exact case): {rel}")

    for f in (ROOT / "assets").iterdir():
        if f.stat().st_size > MAX_ASSET_BYTES:
            errors.append(f"asset over 300 KB: {f.name}")

    for pattern in ("*.html", "*.css", "*.md", "*.py"):
        for f in ROOT.rglob(pattern):
            if ".superpowers" in f.parts:
                continue
            if contains_phone(f.read_text(encoding="utf-8", errors="ignore")):
                errors.append(f"phone number found in {f.relative_to(ROOT)}")
    return errors


if __name__ == "__main__":
    errs = check()
    for e in errs:
        print("FAIL:", e)
    print("PASS" if not errs else f"{len(errs)} failure(s)")
    sys.exit(1 if errs else 0)
