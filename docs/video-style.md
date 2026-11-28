# Video style: how every episode is edited

The approach: the narrator is almost never on screen. The voice carries the story and the picture changes to show the exact words being said. It is the approach popular tech explainer channels use; the branding, colours and slide designs here are our own. Do not copy another channel's logo, avatar, thumbnails or slide designs.

The first full example is [Episode 1](../episodes/ep01-roadmap/edit-plan.md). Why this style and length were chosen is in [youtube-research.md](youtube-research.md).

## Two kinds of video

| Kind | Which videos | Shape |
|---|---|---|
| Roadmap or concept | Ep 1, 5, 11, 32, 37, 39 and the first minute of every other video | Fully scripted. A visual change every 3 to 5 seconds. List slides may hold 20 to 40 seconds while bullets appear one at a time |
| Hands-on demo | Most teaching episodes | A fast 60 to 90 second opening (the exam question, why it matters, what we build), then long uninterrupted screen recording, with a pill-header slide whenever a new part starts |
| Practice questions | P1 to P7, Ep 38 | Question card, countdown, answer reveal. See PLAN.md section 7 |

Never hold a still frame with nothing moving for more than about 5 seconds, except inside a screen recording.

## The visual kit

Rotate between these. In fast parts, do not use the same block twice in a row.

| # | Block | Use it for |
|---|---|---|
| 1 | Black text card | The question the video answers, short verdicts, section breaks. Five words or fewer |
| 2 | Highlighted-word card | Same card with one or two key words in a coloured box. The promise of the video |
| 3 | B-roll with a label | Everything that is not a fact, a named product or a list. Two or three words in a rounded coloured box |
| 4 | Big overlay number or phrase | Statistics and time claims, in white capitals over dimmed footage |
| 5 | Symbol over footage | A large question mark when the narration asks a question |
| 6 | Evidence screenshot | Every factual claim. The real page, dimmed except the one sentence that matters, highlighted, with a source tag |
| 7 | Quote card | One line lifted from a page, as a white card over the blurred page |
| 8 | Logo on black | A product the first time it is named. Two logos side by side for a comparison |
| 9 | Logo plus bullets | Logo left, 3 to 5 short bullets right, appearing one by one |
| 10 | Pill-header slide | Lists and section starts. A rounded pill label in the section colour, a checklist with ticks revealed one at a time |
| 11 | Simple animated chart | Trends and weights, drawn on a dark grid |
| 12 | Clip cutaway | A 1 to 2 second clip for emphasis. Third-party clips are a copyright decision: yours to make |
| 13 | Screen recording | Dark theme, zoomed so text is readable on a phone, cursor visible, full frame |
| 14 | Colour wipe | A diagonal block of colour between major sections only |

## Colours and type

- Backgrounds: pure black (#000000) for text cards, charcoal (#121418) for slides.
- Text: white. Colour is kept for the one word or label that matters.
- Highlighter: yellow (#FACC15) on evidence screenshots.
- Type: one bold geometric sans family throughout (Poppins is free). Capitals for pill labels and big overlay phrases, sentence case elsewhere. JetBrains Mono for code.
- Section colours, so a viewer can tell where they are in the syllabus:

| Exam section | Pill colour |
|---|---|
| 1. Platform | Purple #7C5CFF |
| 2. Ingestion and Loading | Teal #14B8A6 |
| 3. Transformation and Modeling | Magenta #E0409A |
| 4. Lakeflow Jobs | Yellow #FACC15 (dark text) |
| 5. CI/CD | Blue #3B82F6 |
| 6. Troubleshooting | Red #EF4444 |
| 7. Governance and Security | Green #22C55E |

These are a starting proposal. If the channel already has brand colours, swap them in and keep everything else.

## B-roll

- Sources with free licences: Pexels, Pixabay, Mixkit. Read the licence on each clip's page and keep the page link in the episode's asset list.
- Each clip runs 2 to 5 seconds, is dimmed about 30 to 40 percent under text, and always carries a label.
- Pick clips with no visible brand logos and no readable screens of other products.
- B-roll never stands in for a fact. A claim gets an evidence screenshot.
- FreshCart motif: whenever FreshCart is named, use grocery and delivery footage, so the project has a look viewers recognise.
- Video files stay out of the repo (the .gitignore already excludes them). Keep one b-roll folder on your disk and reuse clips across episodes.

## Evidence screenshots

- Capture at 1920 by 1080 with the browser zoomed to 125 to 150 percent.
- Dim or blur everything except one sentence, highlight it, and add a small source tag with the site and the date.
- Official pages (the exam page, the exam guide, the docs, press releases) are the safe choice. Pages from other creators and job boards are your call.
- Re-capture on the day you edit. These pages change.

## Screen recordings

- Dark theme, terminal font 18 to 20 points, browser zoom 150 percent, one clean window.
- Never show a token, your email address or your workspace URL.
- Cut every wait: installs, Spark start-up, pipeline runs.

## On-screen text

- One idea per card. About six words on a card, about five bullets on a slide.
- Text repeats the key words of the narration at the moment they are spoken. It never adds something the voice does not say.
- Bullets appear one at a time, each on the word that introduces it.

## Audio

Sensible defaults, not measured from any channel: clean voice mixed forward, light music well under it, a soft pop on text reveals, and pauses between sentences trimmed so the narration runs tight.

## Logos and names

Use a product's logo only to identify that product, follow the owner's brand guidelines, and keep the line "independent, not affiliated with or endorsed by Databricks" in every description. Whether to show a logo at all is your decision.

## Files for each episode

Each video gets a folder under episodes/ with three files:

| File | What it is |
|---|---|
| README.md | Title, description, thumbnail brief, facts to verify, checklist |
| script.md | The narration only, for recording the voice |
| edit-plan.md | Shot by shot: time, narration, visual, on-screen text, motion. Then the asset list |
