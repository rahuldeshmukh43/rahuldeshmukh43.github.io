# Personal site: rahuldeshmukh43.github.io (design)

## Intent
A minimal one-page personal site that works for two audiences:
- **Recruiters:** in about 10 seconds they see who Rahul is (ML Engineer at SLB, Purdue PhD, CV / 3D reconstruction / multimodal models), then open the resume or make contact.
- **Academics:** they see the research and reach papers, code and data quickly.

## Goals
- A single page, readable in one scroll, with no navigation bar.
- Sections in order: Header, Bio, Major Projects, Publications, Recreation.
- Works well on mobile.
- Needs no upkeep: no build step and no dependencies.

## Non-goals and anti-goals
- No blog, news feed, analytics or contact form.
- No heavy academic theme (al-folio, academicpages).
- Anti-goal: personal phone number on the public site or in the public resume PDF.
- Anti-goal: anything that makes it read like a portfolio wall. Major Projects stays the visual lead; Recreation's images are smaller.

## Approaches considered
- **A. Hand-written HTML + CSS, served directly by GitHub Pages (chosen).** No build step; preview by opening the file. Adding a paper means copying an `<li>`. Chosen for minimalism and zero upkeep.
- **B. Jekyll with `_data/*.yml` for projects and publications.** Cleaner to add content, but needs Ruby/Jekyll for a local preview, and a template mistake can break the build without warning. Easy to migrate to later if the lists grow.
- Ready-made academic themes were rejected: they are too heavy for a one-page minimal site.

## Layout (decided with mockups)
Visual reference: the `layout-v2` mockup in `.superpowers/brainstorm/`.

1. **Header:** round photo on the left. To its right: **Rahul Deshmukh, PhD**, then *Machine Learning Engineer · SLB · Sunnyvale, CA*, then a row of small outlined link buttons:
   - Resume → `resume.pdf`
   - LinkedIn → https://www.linkedin.com/in/rahul-deshmukh-purdue
   - GitHub → https://github.com/rahuldeshmukh43
   - Scholar → https://scholar.google.com/citations?user=eELNH3wAAAAJ&hl=en
   - ORCID → https://orcid.org/0009-0008-1525-4421
   - Email → mailto:rahul.deshmukh43@gmail.com
2. **Bio:** 2–3 sentences drawn from the resume summary and GitHub bio: CV, 3D reconstruction, multimodal models; Purdue ECE PhD (Robot Vision Lab, Prof. Avinash Kak) on satellite image alignment and matching; currently ML Engineer at SLB. Rahul edits the final wording.
3. **Major Projects:** single column, one bordered card per row, image on the left (about 200×120, cover-cropped) and text on the right. Newest first.
   - **EpiMask** · CVPR Findings 2026. Semi-dense satellite image matching with epipolar-distance attention masks and patch-wise affine camera approximations; up to 30% better matching accuracy than re-trained ground-based models. Links: [Paper](https://openaccess.thecvf.com/content/CVPR2026F/papers/Deshmukh_EpiMask_Leveraging_Epipolar_Distance_Based_Masks_in_Cross-Attention_for_Satellite_CVPRF_2026_paper.pdf), [arXiv](https://arxiv.org/abs/2603.21463), [Code](https://github.com/rahuldeshmukh43/epimask). Image: `epimask/assets/epimask_poster.png`.
   - **SatDepth** · IEEE JSTARS 2025. A dataset for satellite image matching; rotation augmentation gives SOTA matchers a 50% boost over training on other datasets. Links: [Paper](https://ieeexplore.ieee.org/document/11268540), [arXiv](https://arxiv.org/abs/2503.12706), [Project Page](https://satdepth.pythonanywhere.com/), [Code](https://github.com/rahuldeshmukh43/satdepth). Image: `satdepth/assets/sat_pipeline.png`.
4. **Publications:** a plain list, newest first, with "Deshmukh, R." in bold, venue in italics, and bracketed links.
   - Srivastava, P. R., Deshmukh, R., Xu, M., Aseev, A., Gupta, N. *Toward Multimodal Seismic Intelligence: A Language-Grounded Synthetic Seismic Data Framework for Vision-Language Foundation Models.* SEG IMAGE, 2026. [pdf] (abstractcentral download link; added during the build)
   - Deshmukh, R., Chauhan, A. *EpiMask: Leveraging Epipolar Distance Based Masks in Cross-Attention for Satellite Image Matching.* CVPR Findings, 2026. [pdf] [arXiv]
   - Deshmukh, R., Kak, A. *SatDepth: A Novel Dataset for Satellite Image Matching.* IEEE JSTARS, 2025. [pdf] [arXiv]
   - Roros, C. J., Deshmukh, R., Kak, A. C. *Multi-Satellite Image Alignment Over Large Areas with Featureless Regions.* ISPRS, 2023, pp. 211–218. [pdf] (URL from the resume PDF's hyperlink)
   - Deshmukh, R., et al. *An Aligned Multi-Temporal Multi-Resolution Satellite Image Dataset for Change Detection Research.* arXiv:2302.12301, 2023. [arXiv]
5. **Recreation:** creative side projects, explicitly not published work. Same single-column card layout as Major Projects (image left, text right), but with a smaller thumbnail (about 120×90) and lighter styling (no border), so it reads as secondary.
   - **DIY Hangboard:** a CNC-machined finger-training board for climbing, built with friends for a fraction of the retail price. [repo](https://github.com/rahuldeshmukh43/DIY_Hangboard). Image: `DIY_Hangboard/pics/final_0.jpeg`.
   - A video-edit repo will be added later (currently private); adding it is a one-line change.

## Look
- Sans-serif system font stack, white background, dark gray text, one accent color for links. Content column about 680px wide, centered.
- Section headings are plain bold text with generous spacing.
- On narrow screens (under about 600px), the header stacks with the photo above the name, and the project cards stack with the image above the text.

## Files (repo `rahuldeshmukh43.github.io`, branch `main`)
```
index.html
style.css
resume.pdf               # phone number removed (Rahul exports this copy)
assets/profile.jpg       # from ~/Downloads/profile_pic-2.jpeg, square crop on face, ~400px
assets/epimask.png       # copied from epimask repo
assets/satdepth.png      # copied from satdepth repo
assets/hangboard.jpg     # copied from DIY_Hangboard repo
.gitignore               # .superpowers/, original resume PDF
```

## Constraints and open items
- **Resume:** the current PDF contains a phone number and does not list EpiMask. Rahul provides a public copy (`resume.pdf`) with no phone number, ideally with EpiMask added. Until then, the builder must not publish the original PDF.
- **Publishing:** creating the GitHub repo and pushing makes the site public. Confirm with Rahul before pushing.

## Left to the builder
- Exact CSS values (spacing, accent color, font sizes) within the look above.
- Basic `<meta>` tags: title, description, viewport, and Open Graph with the photo, so link previews look right.
- Image optimization: keep the project images under about 300 KB each.
