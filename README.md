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

I use local system-font stacks, a warm charcoal and copper palette, my GitHub avatar and two illustrative editorial images loaded from Unsplash:

- Coding workspace: `https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=1500&q=82`
- Server infrastructure: `https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=1300&q=82`

These photographs are **not** images of my real desk, my servers or screenshots of NERVE. The CYKLA graphic is an abstract CSS illustration, not an application screenshot. Unsplash's license permits this use; I would replace editorial imagery with my own photographs when suitable images are available. Because those images and my avatar load from third-party hosts, the page makes requests to Unsplash and GitHub.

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
