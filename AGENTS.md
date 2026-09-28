# Repository guidance

This is my personal website, not a business website or product landing page.

## Design and content
- Keep the warm, dark editorial direction ("The Personal Journal"): elegant serif headlines, restrained body typography, considered photography and generous but purposeful spacing.
- Do not recreate NERVE's dashboard/product visual language. Avoid fake terminals, animated skill bars, neon accents, decorative charts, invented metrics, generic UI cards and meaningless gradients.
- Use semantic HTML and modern CSS. Add JavaScript or a framework only when a clear feature requires it.
- English is the default language at `/`; German lives at `/de/`. Maintain both versions equally. When changing a page, check its counterpart, metadata, language links, sitemap and legacy redirects.
- Write all public-facing editorial copy in my first person (English: I/my; German: ich/mein), including project descriptions, background, homelab, journal, contact, metadata and article text. Navigation labels and technical names can remain natural.
- Keep the layout responsive, the document keyboard accessible, focus states visible, images accessible, and reduced-motion preferences respected.

## Privacy, photographs and accuracy
- NERVE and CYKLA are private repositories. Use only approved high-level descriptions; do not expose source, internal screenshots, hidden features or implementation secrets.
- Never add employer infrastructure details, internal hostnames or IPs, passwords, credentials or unapproved personal information.
- Do not portray NERVE's full topology as implemented while it is still in progress.
- Do not invent a LinkedIn URL, work history, certifications, awards, metrics or performance claims.
- Keep editorial stock photos clearly illustrative; never label them as my actual desk, equipment or project UI. The Cykla CSS illustration is not a screenshot.
- Do not add analytics, tracking scripts, cookie banners, social embeds or external font CDNs without approval. If external images are added, document their source, licensing and hosting implications.

## Workflow
- Use English for branch names, commit messages and pull requests.
- Make changes in a feature branch and open a PR for my review. Do not merge or change repository visibility without my approval.
- Run `python3 scripts/check_site.py` before opening or updating a PR.
- Check both languages and the article at desktop and mobile widths in the preview before publishing.
- Publish reviewed content from `main` only.
