<p align="center"><img src="docs/banner.jpg" alt="Agri-CPJ banner: title and group members on the left, a photo of wheat stem rust on the right" width="100%"></p>

# Agri-CPJ paper walkthrough

**English** · [繁體中文](docs/README.zh-TW.md)

An interactive walkthrough of one paper, built for a class presentation by Group 5:

Zhang, W. et al. *Agri-CPJ: A training-free explainable framework for agricultural pest diagnosis using Caption-Prompt-Judge and LLM-as-a-Judge.*
Computers and Electronics in Agriculture 254 (2026) 112404. <https://doi.org/10.1016/j.compag.2026.112404>

Authors' code: <https://github.com/CPJ-Agricultural/CPJ-Agricultural-Diagnosis>

| Member | Student ID |
|---|---|
| 李郅陞 | F115118101 |
| 張任沂 | F115118104 |

Live page: <https://f115118101.github.io/Agri-CPJ/web/agri_cpj.html>

The talk script, the predicted questions with answers and the EarCue prompter files are in a separate repository, `Agri-CPJ-talk`.

## Using the page

Open `web/agri_cpj.html` in a browser. It works offline: KaTeX and the fonts are in the repository.

- The page is one long scroll. Each unit sits on its own background shade, and content slides in as it reaches the screen.
- The formula column sits beside the text. Drag the divider to resize it; double-click it to reset.
- ← → and PageUp / PageDown move one section. Home goes to the cover, End to the back cover. The small box at the bottom right shows the section number; click it for a list of all sections.
- Click Agri-CPJ at the top left to return to the cover.
- Words with a dotted underline, symbols in formulas and the "What is this" buttons open explanation cards. Words inside a card open further cards. Esc closes them one at a time.
- Moving a slider changes the numbers on a yellow underlay in the formulas.

The **Settings** button (top right) holds:

| Setting | Choices | Key |
|---|---|---|
| Language | English (default), 中文, EN + 中 | `L`, or `` ` `` to swap |
| Theme | System, Light, Dark | `T` |
| Formula column follows the page | Off, By unit, By section | `S` |
| Formulas show | Symbols, Live values | `V` |
| Symbol tables under formulas | Collapsed, All open | |
| Formula column on the | Left, Right (plus "Reset the width") | |
| Text size | Reading, Projector | `P` |
| Motion | On, Reduced | `M` |

Choices are saved in the browser. They can also be set in the address, for example `?lang=zh&theme=dark`.

Labels on figures: `PAPER` is the paper's content, `TOY` is a made-up input for the demo, `CHECK` is the group's own recalculation.

## Files

| Path | What it is |
|---|---|
| `index.html` | Redirects to the walkthrough |
| `web/agri_cpj.html` | The walkthrough: cover, 20 sections, back cover, footer |
| `web/agri_cpj_flow.html` | Step by step (in Chinese): the input and output of every step, with the authors' prompts |
| `web/assets/css/tokens.css` | Colours (light and dark), type and spacing; nothing else defines colours |
| `web/assets/css/report.css` | Page layout |
| `web/assets/js/ui.js` | Explanation cards, term marking, page box, settings, reveal on scroll, cover photo loop |
| `web/assets/data/gloss.json` | 176 explanations of terms, symbols and formulas (English and Chinese); `gloss.js` is built from it |
| `web/assets/data/alias.js` | Which spellings in the text and formulas link to which explanation |
| `web/assets/img/cover/` | Cover photos and their credits |
| `web/vendor/katex/` | KaTeX 0.19.1 (MIT) |
| `流程詳解.md` | Text version of the step-by-step page, including where the paper and the authors' code differ |
| `docs/` | Design spec, reviews, AI-use record, Chinese README |
| `tools/` | Build scripts |

## After editing

After changing `gloss.json`, CSS or JS, run:

```
python -I tools/build.py
```

It rebuilds `gloss.js` and adds a content hash (`?v=…`) to every local CSS, JS and font link, so browsers and GitHub Pages never serve a stale file.

If Chinese headings changed, rebuild the heading font subset as well. The full font is not kept in the repository; on Windows it is usually in the user font folder:

```
python -I tools/build.py --font "%LOCALAPPDATA%/Microsoft/Windows/Fonts/NotoSerifTC-SemiBold.ttf"
```

`tools/make_assets.py` makes the cover photos and the QR code; `tools/make_banner.py` makes the two README banners.

Pushing to `main` publishes `index.html` and `web/` to GitHub Pages through `.github/workflows/pages.yml`.

## Design

- Layout follows Apple product pages (apple.com/tw/iphone, /ipad-pro): bands in two alternating shades (`#FFFFFF` / `#F5F5F7`, dark `#000000` / `#161617`), 28 px rounded cards, a frosted one-row top bar.
- Accent colours come from John Deere: green `#367C2B` and yellow `#FFDE00`. Yellow marks only "where you are" and numbers that follow a slider.
- Headings use the type of Distill's "Why Momentum Really Works" (Hoefler Text, Cochin, Georgia) with Noto Serif TC (Source Han Serif) for Chinese.
- The cover subtitle runs from lesion brown to chlorotic yellow-green.
- The formula-column sync switch follows the stage sync switch of another report from the same course.

## Table 5 check

In three rows of Table 5 the "species" and "management" cells look swapped (GPT-5-Nano "+caption" and "+judge", Qwen-VL-Chat "+judge"). Swapped back, every count of correct answers (accuracy × number of questions) is a whole number and the weighted averages match the paper. This is the group's inference and has not been confirmed by the authors. The paper itself says each average can be recomputed from the rounded cells to within 0.4 percentage points. The Qwen-VL-Chat zero-shot row gives non-whole counts either way, so the page leaves it out.

## Licence

The group's code and text are under the [MIT License](LICENSE). Third-party material keeps its own terms:

- The paper is © 2026 Elsevier B.V. (all rights reserved). The PDF stays on the authors' machines and is excluded by `.gitignore`; figures on the page are redrawn.
- Cover photos are from Wikimedia Commons, cropped and resized: Yue Jin / USDA ARS (public domain), Dwight Sipler (CC BY 2.0), Chroanch (CC BY-SA 4.0; the cropped file is CC BY-SA 4.0 too), Scot Nelson (CC0), Howard F. Schwartz / Colorado State University / Bugwood.org (CC BY 3.0 US), B. Phalan (CC BY 4.0). See `web/assets/img/cover/CREDITS.md`.
- The unit 00 photo is [Wheat leaf rust on wheat](https://commons.wikimedia.org/wiki/File:Wheat_leaf_rust_on_wheat.jpg) by James Kolmer / USDA ARS, public domain.
- Fonts: Noto Serif TC and IBM Plex Mono, SIL Open Font License 1.1. KaTeX: MIT.
