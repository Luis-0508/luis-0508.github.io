# Luis — personal journal

I use this static website to introduce my work in systems administration, share my software projects and document what I learn in my homelab.

The default language is **English** at `/`; the full German version is at `/de/`. I designed the site as a restrained, warm editorial journal rather than a software product landing page. Everything is plain HTML and CSS. I don't use a client-side framework, analytics or external font services.

## Pages and compatibility

- English homepage: `/`
- German homepage: `/de/`
- English monitoring note: `/notes/monitoring.html`
- German monitoring note: `/de/notizen/monitoring.html`

I retain HTML redirects for `/en/`, `/en/notes/monitoring.html` and `/notizen/monitoring.html` so older links keep working.

## Design and image sources

I use a working-notebook concept: warm olive charcoal, cream paper and copper, with system serif headlines, quiet sans-serif introductions and monospace annotations. I give NERVE a broad typographic treatment and CYKLA an inset, softer one. These are project titles, not screenshots or product interfaces. My journal has a paper-toned index and a narrow serif reading column. I describe my homelab through actual areas of practice; I can add a real photograph or diagram alongside that ledger later.

I removed both Unsplash photographs and the decorative lab diagram. My only image dependency is my existing GitHub avatar, requested at 384 pixels for a maximum 192 CSS-pixel display:

- Source: `https://avatars.githubusercontent.com/u/43929895?v=4&s=384`
- Rights/context: my existing profile asset, retained from the original site; no new stock or third-party licensed imagery is introduced.
- Hosting: the avatar is served by GitHub, so loading a homepage sends an image request to GitHub. Articles request no external images. The image has explicit dimensions and descriptive alternative text.

I use no external font CDNs, tracking, client-side JavaScript or build step.

## Local preview

From the repository root, run:

```sh
python3 -m http.server 8000
```

I can then review `http://localhost:8000/`, `/de/`, `/notes/monitoring.html` and `/de/notizen/monitoring.html` at desktop and mobile widths.

## Checks

```sh
python3 scripts/check_site.py
```

GitHub Actions runs the same script on pull requests and pushes to `main`. I review the pull-request preview before merging.

## Content and publishing

I describe NERVE and CYKLA at a high level because their repositories are private. I do not publish their internal screenshots, source code or unannounced features. I also avoid employer infrastructure details, invented achievements and made-up metrics. I will add LinkedIn after I have confirmed the exact profile URL.

For contribution and editorial rules, see [AGENTS.md](AGENTS.md).
