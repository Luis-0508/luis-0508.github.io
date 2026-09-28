# Luis — personal website

A small personal portfolio about systems administration, homelab infrastructure, software projects, and technical notes. German is the default language, with a complete English version.

## Pages

- German home: /
- English home: /en/
- German technical note: /notizen/monitoring.html
- English technical note: /en/notes/monitoring.html

The site is intentionally static: semantic HTML, one shared CSS file, no client-side runtime dependencies, no analytics, and no external fonts. It uses Luis's GitHub avatar and includes canonical metadata, hreflang links, a sitemap, and a minimal favicon.

## Local preview

From the repository root:

    python3 -m http.server 8000

Open http://localhost:8000/ and http://localhost:8000/en/. Review both articles and test mobile and desktop widths as well.

## Checks

Run:

    python3 scripts/check_site.py

GitHub Actions runs the same validation on pull requests and pushes to main.

## Content and publishing

- NERVE and Cykla are private projects. Their descriptions are deliberately high-level and neither project links to a private repository.
- The exact LinkedIn profile URL is still needed. Add it to both contact sections once Luis provides it; never guess the URL.
- The repository must remain private during review. After approval, make it public, merge the pull request, and enable GitHub Pages for main at the repository root.
- This pull request does not change repository visibility or enable Pages.
- Do not disclose employer infrastructure details, internal network information, credentials, or unapproved personal details.

See AGENTS.md for design, editorial, and contribution guidance.
