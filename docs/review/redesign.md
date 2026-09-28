# Reference IT portfolio design review

I rebuilt my homepage around the supplied dark IT portfolio reference: charcoal/navy, restrained cyan accents, oversized sans-serif Luis branding, a workspace composition, five project cards, my GitHub avatar and six focus tiles. My latest design brief supersedes the older warm-serif direction in AGENTS.md. I retain my journal, both monitoring articles, canonical routes and legacy redirects.

## Assets and accuracy

I use my verified GitHub avatar, hosted locally. GitHub's API identifies `Luis-0508` as account `43929895`; its current avatar is the black code-symbol artwork. I have not replaced it with an invented portrait. My name stays visible beside the image if loading fails.

I label the generated workspace as illustrative in both languages. My NERVE and CYKLA previews are CSS lettering, not application screenshots. I explicitly describe full NERVE topology as work in progress and separate CYKLA's recorded data from calculated predictions.

For the previous iteration, I generated `assets/workspace.webp` and its smaller responsive version using the built-in image generation tool with this prompt:

> Use case: photorealistic-natural. Create an original wide cinematic workspace image for a personal developer website hero. 1536x1024 landscape. Dark warm charcoal study, wood desk, open laptop with indistinct dark screen (no legible code or application UI), ceramic mug, notebooks, leafy plant, warm desk lamp at far right, framed mountain photograph. Composition: desk and laptop in right half, leafy plant near center, left third mostly shadow, no people. Warm beige copper highlights, realistic textures, quiet evening atmosphere, refined editorial photography style. No words, no logos, no watermark. This is illustrative fictional workspace, not a real person's workspace. Image only, no website UI or typography.

## Browser review

I rendered all four canonical pages in headless Microsoft Edge at 390, 768 and 1440 CSS pixels and saved the screenshots below. I also checked both homepages at 320px. No horizontal overflow, broken images or page errors appeared. Keyboard Tab reaches the visible skip link; reduced-motion mode disables smooth scrolling. I checked the project disclosure link and opening control. My monitoring article text remains intact in both languages.

I deliberately reuse my existing illustrative workspace rather than inventing a photograph of my own equipment. I use abstract CSS/SVG project artwork rather than fake interfaces. My GitHub avatar represents me; I use no stock portrait. I retain a compact notebook section for existing articles and public project links. I have no verified LinkedIn URL or public email in the repository, so I use my verified GitHub link only. I describe Nextcloud as an area I explore, without inventing deployment details. My private projects link to local background descriptions.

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
