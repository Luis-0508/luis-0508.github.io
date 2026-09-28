# Repository guidance

This is Luis's personal website, not a business website.

## Design and content
- Keep the current restrained dark aesthetic: typography, clear hierarchy, deliberate spacing, and real project content.
- Avoid generic AI-generated portfolio patterns, fake terminals, animated skill bars, stock illustrations, decorative charts, and invented metrics.
- Prefer semantic HTML and modern CSS. Add JavaScript or a framework only when a specific requirement justifies it.
- Maintain German and English equally. When editing one page, review its counterpart, metadata, and language links.
- Write all public-facing editorial copy in Luis's first-person perspective (German: ich/mein, English: I/my), including project descriptions, background, homelab, notes, contact, metadata, and article text. Keep labels, product names, and technical facts natural; do not force pronouns into navigation.
- Ensure responsive layouts, keyboard navigation, visible focus states, meaningful alt text, and reduced-motion support.

## Privacy and accuracy
- NERVE and Cykla are private repositories. Only use approved high-level descriptions; do not expose source, unannounced features, internal screenshots, or implementation secrets.
- Never add employer infrastructure details, internal hostnames, IP addresses, passwords, access tokens, or unapproved personal information.
- Distinguish working functionality from planned work. In particular, do not describe NERVE's full topology functionality as already implemented.
- Do not invent a LinkedIn URL, achievements, work history, certifications, user numbers, or performance claims.
- Do not add analytics, trackers, cookie banners, external font CDNs, or social embeds without an explicit requirement.

## Workflow
- Write branches, commit messages, and pull requests in English.
- Make changes in a feature branch and open a PR for review. Do not merge or make this repository public without approval.
- Run python3 scripts/check_site.py before opening or updating a PR.
- Preview both languages and the technical article at mobile and desktop widths before publication.
- GitHub Pages should publish only reviewed content from main.
