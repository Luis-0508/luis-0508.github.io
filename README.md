<div align="center">

<img src="assets/favicon.svg" alt="" width="88" height="88">

# Luis — personal IT portfolio

**My bilingual static website about systems administration, my software projects and my homelab.**

[![Site check](https://github.com/Luis-0508/luis-0508.github.io/actions/workflows/site-check.yml/badge.svg)](https://github.com/Luis-0508/luis-0508.github.io/actions/workflows/site-check.yml)
[![Live site](https://img.shields.io/badge/live-GitHub_Pages-222?logo=github&logoColor=white)](https://luis-0508.github.io/)

<img src="docs/images/home.webp" alt="English homepage with introduction, workspace illustration and project cards" width="900">

</div>

## Overview

I use this static website to introduce my work in systems administration, share my software projects and document what I learn in my homelab.

The default language is **English** at `/`; the full German version is at `/de/`. I designed the site as a dark personal IT portfolio with restrained cyan accents and sans-serif typography. Everything is plain HTML and CSS. I don't use a client-side framework, analytics or external font services.

## Screenshots

<table>
  <tr>
    <td width="72%"><img src="docs/images/article.webp" alt="Monitoring note on desktop"></td>
    <td width="28%"><img src="docs/images/mobile.webp" alt="German homepage on a phone"></td>
  </tr>
  <tr>
    <td valign="top"><b>Notes.</b> A narrow reading column for articles.</td>
    <td valign="top"><b>Mobile.</b> The German homepage at 390 px.</td>
  </tr>
</table>

## Pages and compatibility

- English homepage: `/`
- German homepage: `/de/`
- English monitoring note: `/notes/monitoring.html`
- German monitoring note: `/de/notizen/monitoring.html`

I retain HTML redirects for `/en/`, `/en/notes/monitoring.html` and `/notizen/monitoring.html` so older links keep working.

## Design and image sources

I use a charcoal/navy composition with cyan accents, system sans-serif typography and an illustrative workspace image that fades into the page. My five project cards use original CSS/SVG illustrations, not screenshots or product interfaces. I retain my journal and monitoring articles in the same palette with a narrower reading column. My responsive navigation stays visible on mobile without JavaScript. I use native disclosure controls for project background.

- `assets/workspace.webp` and `assets/workspace-small.webp`: original AI-generated illustrative workspace, made with the built-in image generation tool for this redesign. This is not my actual workspace. I label it as an illustration in both languages. No stock photograph or third-party stock license is involved; I make no claim of exclusive copyright in generated imagery. I host both optimized WebP sizes locally.
- `assets/avatar.jpg`: my actual GitHub profile image, downloaded from `https://avatars.githubusercontent.com/u/43929895?v=4&s=160`. I verified the account ID and avatar URL through GitHub's API. My current avatar is a black code-symbol image, not a photographic portrait. This is my existing profile asset; my name remains visible beside it if the image fails. I host it locally to avoid visitor requests to GitHub.
- My project visuals are decorative HTML/CSS and inline SVG. They reveal no private interfaces, data, or application features.

I use no external font CDNs, tracking, client-side JavaScript or build step. All homepage imagery is served from my own site. The workspace image has a responsive source set; article pages load no image assets.

I record the original image prompt, browser checks and desktop/mobile screenshots in [the design review](docs/review/redesign.md). I reused the existing local images for this redesign; I added no external image services.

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
