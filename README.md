# MONTANA Studio

The website for MONTANA Studio, a brand management studio.

It is a plain static site with no build step: `index.html`, `styles.css` and the `images/` folder.

## Preview locally

```sh
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Deploy

The site is deployed with Vercel. Import this repository in Vercel and keep the defaults: framework preset "Other", no build command, output directory set to the repository root. Every push to `main` deploys to production. Every pull request gets its own preview link.

## Editing

- Colours and fonts are set as variables at the top of `styles.css`. Aboreto is used for big display words (it only has capitals), Playfair Display for title-case headings (with partial italics) and Albert Sans (thin) for paragraphs, all self-hosted in `fonts/` (SIL Open Font License).
- Each homepage section is a commented block in both `index.html` and `styles.css`, so it can be refined one section at a time.
- Photos live in `images/`. Keep the long edge at 2200px or less.

- Motion lives in `motion.js` and `motion.css`. Add `data-drift="60"` to float an element, `data-pan` to a photo inside a `.frame`, or `data-reveal` to fade something in. It switches off for visitors who prefer reduced motion.
- The homepage (`index.html`) is the hub. Each studio has its own page: `brand-studio/`, `wedding-stationery/` and `operations/` (styled in `operations.css`).
- Wedding Stationery is `wedding-stationery/index.html` with `wedding.css` and `wedding.js`. The photographs in `images/wedding/` and `images/operations/` are original 3D renders (Blender's `bpy`), not photos of printed work. Their source is in `tools/stationery/`: `cards.js` (lettering) and `botanic.py` (artwork) draw into an `art/` folder beside the Google Fonts they use, `scenes.py` (wedding) and `ops.py` (operations) render to `out/`, and `post.py` exports to the site.

## Footer, About and legal pages

The footer is shared by every page. Edit it (or the About page, or the legal text in `tools/legal/`) in `tools/build_pages.py`, then run `python3 tools/build_pages.py` to regenerate `index.html`'s footer, `about/`, `privacy/`, `terms-and-conditions/` and `disclaimers/`.

- CSS and JS links end in `?v=3` or higher. Raise the number on every page when those files change, so returning visitors never run an old copy. The inquiry forms were edited by hand after the About page was last generated, so carry those edits over before regenerating it.
