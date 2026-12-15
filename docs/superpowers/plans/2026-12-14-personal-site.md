# Personal Site Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the one-page site `rahuldeshmukh43.github.io` (header, bio, major projects, publications, recreation) as static HTML+CSS.

**Architecture:** `index.html` + `style.css` + `assets/` served as-is by GitHub Pages (no build). A stdlib-only Python checker (`tests/check_site.py`) pins content, links, assets and privacy rules; visual layout is verified by headless-Chrome screenshots at desktop and phone widths.

**Tech Stack:** HTML5, CSS (flexbox, one media query), Python 3 stdlib (`html.parser`, `pathlib`) for checks, `sips`/`magick` for images, Google Chrome headless for screenshots.

**Spec:** `docs/superpowers/specs/2026-12-14-personal-site-design.md` (read it; all copy, links and layout values come from there).

## Global Constraints

- No build step, no JS, no external fonts/CSS/CDNs. System font stack only.
- Section order: Header, Bio, Major Projects, Publications, Recreation. No nav bar.
- Content column ~680px, centered; one accent color for links; white background.
- Breakpoint ~600px: header stacks photo above name; cards stack image above text.
- Rahul's personal phone number (it is on the original resume) must not appear in any published file, including `resume.pdf`.
- The original `resume_rahul_deshmukh_feb2026-new.pdf` is never committed (gitignored).
- Each image in `assets/` ≤ 300 KB.
- Nothing is pushed to GitHub / no repo is created without Rahul's explicit go-ahead.
- Commit messages: no `Co-Authored-By` / Claude attribution lines (user's global rule).

## Review Focus

1. **Filename case on GitHub Pages:** macOS is case-insensitive, Pages is not; `assets/Profile.jpg` vs `profile.jpg` works locally and 404s live. Checker compares exact names via `os.listdir` (Task 2).
2. **Phone-width viewing (375px):** recruiters often open the link on a phone; no horizontal scrolling, buttons wrap, cards stack (Task 3 screenshot).
3. **Phone number leak:** via resume PDF or page source (Task 2 checker for text files; Task 4 for the PDF).
4. **Link previews (LinkedIn/Slack):** `og:image` must be an absolute URL or previews show no image (Task 2 checker).
5. **Long publication titles / long link rows** wrap rather than overflow the column (Task 3 screenshot).

---

### Task 1: Repo scaffold and assets

**Files:**
- Create: `.gitignore`, `assets/profile.jpg`, `assets/epimask.png`, `assets/satdepth.png`, `assets/hangboard.jpg`

**Interfaces:**
- Produces: the four asset paths above (exact lowercase names), used by Task 2.

- [ ] **Step 1:** `git init -b main` in `/Users/RDeshmukh5/Desktop/personal/mygithub`.
- [ ] **Step 2:** Write `.gitignore` with: `.superpowers/`, `resume_rahul_deshmukh_feb2026-new.pdf`, `.DS_Store`.
- [ ] **Step 3:** Download project images into `assets/`:
  - `https://raw.githubusercontent.com/rahuldeshmukh43/epimask/HEAD/assets/epimask_poster.png` → `assets/epimask.png`
  - `https://raw.githubusercontent.com/rahuldeshmukh43/satdepth/HEAD/assets/sat_pipeline.png` → `assets/satdepth.png`
  - `https://raw.githubusercontent.com/rahuldeshmukh43/DIY_Hangboard/HEAD/pics/final_0.jpeg` → `assets/hangboard.jpg`
- [ ] **Step 4:** Make `assets/profile.jpg` from `~/Downloads/profile_pic-2.jpeg` (702×819): square crop centered on the face (crop the top ~700×700 region starting near y=40), resize to 400×400, JPEG quality ~85.
- [ ] **Step 5:** Resize/compress any asset over 300 KB (`magick in -resize 800x\> -quality 85 out`; PNGs may become JPGs, but if so update the name here and in Task 2 consistently). Verify: `ls -l assets/` shows every file ≤ 300 KB. View `assets/profile.jpg` to confirm the face is centered.
- [ ] **Step 6:** Commit: `git add .gitignore assets && git commit -m "chore: scaffold site and add image assets"`. Verify `git status` does not list the original resume PDF.

### Task 2: Page content (`index.html`) with checker

**Files:**
- Create: `tests/check_site.py`, `index.html`

**Interfaces:**
- Consumes: asset paths from Task 1.
- Produces: `index.html` with `<link rel="stylesheet" href="style.css">` and these hooks for Task 3: `header.site-header` (contains `img.avatar`, `h1`, `p.tagline`, `nav.links` of `a.btn`), `section#bio`, `section#projects`, `section#publications`, `section#recreation`; cards are `article.card` (projects) and `article.card.card-small` (recreation), each with `img.card-img` + `div.card-body`; publications are `ol.pubs > li`.

- [ ] **Step 1: Write `tests/check_site.py`** (run as `python3 -I tests/check_site.py`, exits non-zero with a list of failures). Checks:
  - `index.html` parses; `<title>` contains `Rahul Deshmukh`; `meta[name=viewport]` and `meta[name=description]` present.
  - `meta[property=og:image]` content starts with `https://rahuldeshmukh43.github.io/`.
  - Section ids appear in order: `bio`, `projects`, `publications`, `recreation`.
  - Every one of these hrefs is present:
    `resume.pdf`, `https://www.linkedin.com/in/rahul-deshmukh-purdue`, `https://github.com/rahuldeshmukh43`, `https://scholar.google.com/citations?user=eELNH3wAAAAJ&hl=en`, `https://orcid.org/0009-0008-1525-4421`, `mailto:rahul.deshmukh43@gmail.com`,
    `https://openaccess.thecvf.com/content/CVPR2026F/papers/Deshmukh_EpiMask_Leveraging_Epipolar_Distance_Based_Masks_in_Cross-Attention_for_Satellite_CVPRF_2026_paper.pdf`, `https://arxiv.org/abs/2603.21463`, `https://github.com/rahuldeshmukh43/epimask`,
    `https://ieeexplore.ieee.org/document/11268540`, `https://arxiv.org/abs/2503.12706`, `https://satdepth.pythonanywhere.com/`, `https://github.com/rahuldeshmukh43/satdepth`,
    `https://isprs-archives.copernicus.org/articles/XLVIII-M-3-2023/211/2023/`, `https://arxiv.org/abs/2302.12301`, `https://github.com/rahuldeshmukh43/DIY_Hangboard`.
    (The parser decodes `&amp;` in attributes, so compare decoded values.)
  - `ol.pubs` has exactly 5 `li`; the first is the SEG IMAGE 2026 seismic paper, the second contains `EpiMask`, the last contains `2302.12301` (SEG paper added mid-build at Rahul's request).
  - `#projects` has 2 `article.card`, EpiMask before SatDepth; `#recreation` has 1 card containing `Hangboard`.
  - Every `<img>` has non-empty `alt`; every local `src`/`href` (not `http`, `mailto`, `#`), excluding `resume.pdf`, exists with **exact case** (check name in `os.listdir(parent)`); each file in `assets/` ≤ 300 KB.
  - No phone digits in any tracked text file (`*.html`, `*.css`, `*.md`): find digit runs, strip separators, compare SHA-256 of the last 10 digits against the hash of the phone number (never write the number itself into a tracked file).
- [ ] **Step 2:** Run `python3 -I tests/check_site.py`. Expected: FAIL (`index.html` missing).
- [ ] **Step 3: Write `index.html`** using the hooks above and the copy/links from the spec, sections 1–5. Notes:
  - `<html lang="en">`, UTF-8, title `Rahul Deshmukh, PhD`, description = one-line research summary, OG `og:title`, `og:description`, `og:image` = `https://rahuldeshmukh43.github.io/assets/profile.jpg`, `og:url`.
  - External links get `rel="noopener"`; no `target` needed.
  - Bio: 2–3 sentences per spec; mark it with an HTML comment `<!-- draft: Rahul to edit -->`.
  - Publications: `<b>Deshmukh, R.</b>`, title in `<i>`, venue, year, bracketed links (ISPRS → copernicus URL above; arXiv 2023 → `arxiv.org/abs/2302.12301`).
  - Recreation intro line: "Creative side projects, just for fun."
- [ ] **Step 4:** Run `python3 -I tests/check_site.py`. Expected: PASS (`resume.pdf` is excluded from the existence check until Task 4).
- [ ] **Step 5:** Commit: `git add tests/check_site.py index.html && git commit -m "feat: add page content and site checker"`.

### Task 3: Styling (`style.css`) and responsive check

**Files:**
- Create: `style.css`

**Interfaces:**
- Consumes: class/id hooks from Task 2.

- [ ] **Step 1:** Write `style.css` per spec "Look": system font stack (`-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif`), `max-width: 680px` centered with side padding, text `#222`, muted `#666`, one accent (e.g. `#1a5fb4`) for links; `.avatar` 112px circle `object-fit: cover`; `.btn` small outlined pill, `nav.links` `flex-wrap: wrap`; `.card` flex row, 1px `#e3e3e3` border, radius 8px, `.card-img` 200×120 `object-fit: cover`; `.card-small` no border, image 120×90; `img { max-width: 100% }`; `overflow-wrap: anywhere` on `.pubs li`.
- [ ] **Step 2:** `@media (max-width: 600px)`: `.site-header` and `.card` become `flex-direction: column`; header centered; `.card-img` `width: 100%; height: auto; max-height: 200px`.
- [ ] **Step 3: Screenshot verify.** Run:
  ```bash
  CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
  "$CH" --headless --hide-scrollbars --screenshot=/tmp/site-desktop.png --window-size=1280,2200 "file://$PWD/index.html"
  "$CH" --headless --hide-scrollbars --screenshot=/tmp/site-phone.png --window-size=375,3000 "file://$PWD/index.html"
  ```
  View both PNGs. Pass when: desktop matches spec layout (photo left of name, project cards image-left, recreation card smaller/borderless); phone shows photo above name, buttons wrapped, cards stacked, nothing cut off at the right edge, long publication titles wrapped.
- [ ] **Step 4:** Re-run `python3 -I tests/check_site.py` (still passes).
- [ ] **Step 5:** Commit: `git add style.css && git commit -m "feat: add minimal responsive styling"`.

### Task 4: Public resume and publish (gated on Rahul)

**Files:**
- Create: `resume.pdf` (provided by Rahul)

- [ ] **Step 1:** Ask Rahul for the phone-free resume export; save it as `resume.pdf` in the repo root. Do not substitute the original.
- [ ] **Step 2:** Verify no phone number: run the checker's phone-hash scan over `pdftotext resume.pdf -` output and confirm no match (if `pdftotext` is missing, read the PDF with the Read tool and inspect the header line). Also confirm whether EpiMask was added; report either way.
- [ ] **Step 3:** Remove the `resume.pdf` exclusion from the checker's existence check, run `python3 -I tests/check_site.py`; expected PASS.
- [ ] **Step 4:** Commit: `git add resume.pdf tests/check_site.py && git commit -m "feat: add public resume"`.
- [ ] **Step 5: Stop and ask Rahul** before publishing. On go-ahead: `gh repo create rahuldeshmukh43/rahuldeshmukh43.github.io --public --source . --push`, then confirm Pages is serving from `main` / root (`gh api repos/rahuldeshmukh43/rahuldeshmukh43.github.io/pages`, enable if 404). Verify `curl -sI https://rahuldeshmukh43.github.io/` returns 200 (may take a minute or two) and that `/assets/profile.jpg` and `/resume.pdf` return 200.
