# Yuliang Chen’s academic homepage

Website: https://cccyyylll888.github.io/

A responsive academic homepage with a portrait sidebar and simple navigation,
visually inspired by [Yinan Bu’s homepage](https://yinanbu.github.io/).
The new layout and CSS are independently implemented. The existing Beautiful
Jekyll theme and its license are retained for the notes archive.

## Edit and preview

1. Edit page content in `_academic/` and the shared shell in `_academic/template.html`.
2. Edit `assets/css/academic.css` to change the appearance.
3. Run `python scripts/build_academic.py` to regenerate the eighteen static pages.
4. Run `python -m http.server 8765 --bind 127.0.0.1` and open http://127.0.0.1:8765/.

Content and language navigation work without JavaScript. A small local script,
`assets/js/appearance.js`, handles light/dark appearance and remembers the
choice in local storage. New visitors start in dark mode, independently of their
system settings. Without JavaScript, the site also uses dark mode.
No external fonts or package installation are required.
Commit both the sources and generated HTML. GitHub Pages serves the generated
pages through the existing Jekyll build; `_academic/` and `scripts/` are excluded.
To preview legacy blog posts and redirects locally, use `bundle exec jekyll serve`.

## Content and assets

- `_academic/about.html`: English introduction and highlights.
- `_academic/zh.html`: Chinese introduction, education, and highlights.
- `_academic/research.html`: manuscript status and research experience.
- `_academic/cv.html`: education, awards, skills, and CV download.
- `_academic/teaching.html`: Lean reading group from the previous website.
- `_academic/miscellany.html`: football and the notes archive.
- `_academic/*-zh.html`: Chinese CV, research, teaching, miscellany, and sitemap.
- `_academic/*-fr.html`: French versions of all six academic pages.
- `files/CV_of_Yuliang_Chen.pdf`: supplied CV, including original contact details.
- `assets/img/yuliang-chen.jpg`: supplied portrait, displayed with a CSS crop.

Research, education, and awards follow the supplied CV. The Hua Luogeng Class and
Lean teaching information are retained from the previous website. The manuscript
is explicitly marked as under major revision, not accepted. Older English,
Chinese about-me, and French entry points redirect to the updated pages.

Every academic page has an English route, a Chinese route under `/zh/`, and a
French route under `/fr/`. The language menu in the upper-right corner links to
the same page in each language. Navigation, home links, and the sitemap preserve
the selected language. The downloadable PDF is the supplied English CV; the CV
webpage is available in all three languages.

The miscellany pages are temporarily omitted from navigation and the sitemap.
Their content and existing URLs are retained while the section is reconsidered.

## Publication

Commit and push to `master`. The existing GitHub Pages publishing configuration
builds the site. Git history retains the earlier homepage for recovery.
