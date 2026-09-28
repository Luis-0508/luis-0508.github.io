# My personal website

I use this repository for my personal portfolio at [luis-0508.github.io](https://luis-0508.github.io/). I write about my work in systems administration, the infrastructure I run in my homelab, my software projects, and lessons from troubleshooting and operating systems.

I write the public-facing content in the first person in both languages. I use English as the default language and maintain the German version alongside it.

## Pages and languages

| Page | English (default) | German |
| --- | --- | --- |
| Portfolio | [/](https://luis-0508.github.io/) | [/de/](https://luis-0508.github.io/de/) |
| Monitoring note | [/notes/monitoring.html](https://luis-0508.github.io/notes/monitoring.html) | [/de/notizen/monitoring.html](https://luis-0508.github.io/de/notizen/monitoring.html) |

I keep the former `/en/`, `/en/notes/monitoring.html`, and `/notizen/monitoring.html` addresses as noindex redirects so existing links can still reach the correct content. I use canonical URLs and hreflang links on the four current pages.

## Design and implementation

I keep the site deliberately small: semantic HTML, one shared CSS file, and no client-side framework or runtime dependencies. I use a restrained dark layout, responsive typography, my GitHub avatar, a minimal favicon, and visible keyboard focus. I don't add analytics, trackers, or external font services.

I describe NERVE and Cykla only at the level I've approved for public sharing. I don't link to their private repositories or present planned features as finished. I haven't added a LinkedIn link because I still need to provide my exact profile URL; I don't want a guessed profile or a placeholder link.

## Preview and checks

I preview the site locally from the repository root:

```sh
python3 -m http.server 8000
```

I then open `http://localhost:8000/` for English and `http://localhost:8000/de/` for German. I check both monitoring articles and the legacy redirects at desktop and mobile widths.

Before I merge changes, I run:

```sh
python3 scripts/check_site.py
```

I also use the GitHub Actions `Check static site` workflow for pull requests and pushes to `main`. When the workflow succeeds, its `portfolio-preview` artifact contains the pages and assets I can inspect before merging.

## Publishing and contributions

I keep the website source public but make content changes through feature branches and English-language pull requests. I review the published copy, especially details about my private projects, before merging. GitHub Pages can deploy the reviewed site from `main` at the repository root once it is configured.

I keep implementation and editorial guidance in [AGENTS.md](./AGENTS.md). I don't include private infrastructure details, employer systems, internal network addresses, or credentials in public content.
