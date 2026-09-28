# Repository guidance

I use this repository for my personal website, not my business website. English is my default language at `/`, and I keep the German version at `/de/`.

## Design and editorial voice

- Preserve my restrained dark design: clear typography, consistent spacing, accessible navigation, and real project content.
- Avoid generic AI-generated portfolio patterns, fake terminals, stock illustrations, animated skill bars, decorative charts, and invented metrics.
- Keep the implementation static and dependency-light unless I request a feature that genuinely needs more tooling.
- Write my public-facing content in the first person in both languages (English: I/my; German: ich/mein). This applies to my project descriptions, background, homelab, articles, contact copy, and metadata. Natural headings and technical labels don't need forced pronouns.
- Keep both translations in sync, including article titles, route-specific navigation, canonical URLs, and hreflang alternates.
- Preserve accessible HTML, visible keyboard focus, useful alt text, mobile layouts, and reduced-motion support.

## Routes

- English portfolio: `/index.html` (canonical `/`).
- German portfolio: `/de/index.html` (canonical `/de/`).
- English monitoring article: `/notes/monitoring.html`.
- German monitoring article: `/de/notizen/monitoring.html`.
- Keep `/en/index.html`, `/en/notes/monitoring.html`, and `/notizen/monitoring.html` as noindex redirects for older links.

Do not reintroduce duplicate canonical pages or change my default language back to German. Update the sitemap, preview workflow, and route validation whenever routes change.

## Privacy and accuracy

- NERVE and Cykla are my private projects. Only use high-level descriptions that I've approved; do not expose their source, internal architecture, unpublished screenshots, or secrets.
- Never add employer infrastructure details, internal hostnames, IP addresses, passwords, access tokens, or unapproved personal information.
- Distinguish working functionality from planned features. Do not claim NERVE's full topology is already implemented.
- Never invent my LinkedIn URL, qualifications, achievements, release status, user numbers, or performance metrics.
- Do not add trackers, external font CDNs, social embeds, or cookie banners without an explicit requirement.

## Workflow

- Write branch names, commit messages, and PR titles/descriptions in English.
- Make edits on a feature branch and open a pull request for review; do not merge automatically without approval.
- Run `python3 scripts/check_site.py` and review both languages at desktop and mobile sizes.
- Keep GitHub Pages deployment on the reviewed `main` branch.
