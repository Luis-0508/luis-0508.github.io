# Cinematic portfolio design review

I rebuilt my homepage around the supplied reference: warm charcoal, a left-aligned serif introduction, a workspace fading into the right side, a small profile element and compact project previews. I carry the same palette into my journal, homelab and reading pages. I keep both languages, canonical routes and legacy redirects intact.

## Assets and accuracy

I use my verified GitHub avatar, hosted locally. GitHub's API identifies `Luis-0508` as account `43929895`; its current avatar is the black code-symbol artwork. I have not replaced it with an invented portrait. My name stays visible beside the image if loading fails.

I label the generated workspace as illustrative in both languages. My NERVE and CYKLA previews are CSS lettering, not application screenshots. I explicitly describe full NERVE topology as work in progress and separate CYKLA's recorded data from calculated predictions.

I generated `assets/workspace.webp` and its smaller responsive version using the built-in image generation tool with this prompt:

> Use case: photorealistic-natural. Create an original wide cinematic workspace image for a personal developer website hero. 1536x1024 landscape. Dark warm charcoal study, wood desk, open laptop with indistinct dark screen (no legible code or application UI), ceramic mug, notebooks, leafy plant, warm desk lamp at far right, framed mountain photograph. Composition: desk and laptop in right half, leafy plant near center, left third mostly shadow, no people. Warm beige copper highlights, realistic textures, quiet evening atmosphere, refined editorial photography style. No words, no logos, no watermark. This is illustrative fictional workspace, not a real person's workspace. Image only, no website UI or typography.

## Browser review

I rendered all four canonical pages in headless Microsoft Edge at 390, 768 and 1440 CSS pixels, captured the full pages below and inspected a comparison sheet. I also inspected the complete desktop English and mobile German homepages. I refined the mobile image fade after the first pass to improve text contrast. I compared the desktop composition with the supplied reference; project descriptions and artwork deliberately reflect my actual projects.

I found no horizontal overflow or broken images at any tested size. Keyboard Tab reaches the visible skip link. Reduced-motion mode disables smooth scrolling and hover movement. All links have visible focus outlines. My monitoring article text remains intact in both languages.

The `python3 scripts/check_site.py` invocation encountered this Windows machine's Microsoft Store stub. I ran the identical script with `python scripts/check_site.py`: all four pages, three redirects, language routes, local links, anchors, metadata and sitemap passed.

| Page | Mobile, 390px | Tablet, 768px | Desktop, 1440px |
| --- | --- | --- | --- |
| English homepage | [Screenshot](en-390.png) | [Screenshot](en-768.png) | [Screenshot](en-1440.png) |
| German homepage | [Screenshot](de-390.png) | [Screenshot](de-768.png) | [Screenshot](de-1440.png) |
| English article | [Screenshot](article-en-390.png) | [Screenshot](article-en-768.png) | [Screenshot](article-en-1440.png) |
| German article | [Screenshot](article-de-390.png) | [Screenshot](article-de-768.png) | [Screenshot](article-de-1440.png) |

### Desktop

![My English homepage at 1440px](en-1440.png)

### Mobile

![My German homepage at 390px](de-390.png)
