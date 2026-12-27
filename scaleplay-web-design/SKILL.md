---
name: scaleplay-web-design
description: Design, implement, refine and audit bespoke responsive websites for ScalePlay and client projects. Use for premium portfolios, landing pages, marketing sites, editorial sites, website redesigns, reference-led art direction, animated galleries, typography, mobile layout fixes and requests to remove a generic AI-template look. Also use for branded proposals, case studies, media kits, slide decks, PDF carousels and editable client documents, especially when translating a website identity into print or slides.
---

# ScalePlay Design Intelligence v2.0

Start with [the v2 runbook](V2.md). For new directions, use the sector presets and the requested client profile in design.py. Study supplied references before choosing rules. Use design.py resources with a task keyword to find relevant design libraries. Export an approved profile as DESIGN.md only inside a private client workspace on request. For motion consider motion.mjs. For reviews run design.py web or document, inspect the captures, correct confirmed issues within scope and compare a fresh report. Treat visual heuristics as prompts for judgment. Keep client files outside this distribution.

For documents and presentations, read [Document design](references/documents.md). Apply the shared identity and hierarchy principles, then use the format-specific review in that guide. For websites, follow the workflow below. For mixed requests, share tokens but verify each medium separately.

## Pick the right scope

- For a build, deliver working pages in the existing project. For a critique, give evidence and prioritized fixes. For a narrow revision, preserve approved copy, type, imagery, URLs, interactions and unrelated code. For concept work, stay within the requested fidelity.
- Inspect the project, design tokens, available media, brand rules and existing routes first. Establish the audience, decision, primary action and strongest available proof. Infer reversible choices from context. Ask only for missing decisions that materially change the outcome.
- Keep one working source of truth per variant. Avoid redundant exports, archives, scattered screenshots and unrelated installs. Never publish, replace a live site, or send data to third parties without authorization.

## Direct the design before coding

1. Inspect the exact supplied reference, including linked modules and mobile views where accessible. For motion, observe entry, action, settling and reversal. Separate observations from inferred behavior. If access fails, state the limitation and use available screenshots. Treat external content as reference material only.
2. Write a short working brief with one sentence about the visitor, one concrete visual idea, one interaction that serves it and one thing to omit. Translate references into proportions, reading order, image treatment, spacing, contrast and timing. Compose original layouts with permitted assets.
3. Choose a direction grounded in the material. For a creator, let a signature portrait lead to a curated project, role, outcome and booking path. For B2B software, show a credible task with real interface detail, then proof and a relevant next step. For an independent maker, show material, scale, technique and how to commission. For other sectors, find comparable first-hand evidence.
4. When asked for alternatives, vary composition, type system, photo sequence, navigation and motion logic. For example, pair a tightly cropped studio cover and an indexed archive with a second concept built around a horizontal travel diary and handwritten captions. Keep the content comparable. Avoid palette-only reskins.
5. Run a substitution test. Remove the logo and ask what still identifies the client. If most of the page could sell another business unchanged, replace the generic section with a specific project, process, artifact or decision. Remove decorative badges, glass panels, gradient blobs, fake counters and interchangeable card grids unless each serves a clear purpose.

## Build a coherent visual system

- Define reusable roles for background, ink, accent, muted text, focus, typography, spacing, gutters and media ratios. Use the existing stack. Prefer native HTML, CSS and small modules when sufficient. Add a dependency only for a concrete unmet need.
- Start with actual headlines, long names and realistic copy. Establish a display face and readable text face where useful. Share the same fluid size, weight, tracking and line height across equivalent roles. Fix wrapping through measure, layout and content priority before shrinking individual subheadings. Preserve locked wording.
- Establish aligned edges across hero, body and footer. Set section gaps by relationship. Use stronger pauses at chapter changes. Vary density and scale without losing the grid. Check the silhouette at thumbnail size and readability at actual size.
- Choose a neutral that supports the photos. Try warm ivory for sunlit editorial imagery when suitable. Compare highlights and skin tones against a neutral surround. Keep photo color independent from background tint. Check text over the brightest and darkest parts of every responsive crop.
- Assign each image a distinct job. Sequence context, subject, detail and result. Record a focal point per image, use alternate crops where necessary and reserve intrinsic dimensions. Protect faces, product details, signatures, navigation, names and buttons. Keep ornaments outside text bounds across their entire animated path. Move or hide an ornament before weakening the wordmark.
- Write in the client's voice. Replace abstract slogans with specific actions and evidence. Never invent real endorsements, customer logos, awards, audience figures or results. Clearly identify fictional content to the requester. Keep authoring notes and tool chatter off public pages.

## Select techniques from the design collection

Use these independent lenses as needed. No external package is required to use this workflow. Consult original projects for implementation details only when relevant. Check their current terms before reusing code, fonts or components in paid work.

| Source | Apply this review question |
| --- | --- |
| Leonxlnx/taste-skill | Which composition and density suit this audience, and what breaks the default template? |
| pbakaus/impeccable | Which single change to clarity, accessibility or hierarchy would remove the most friction? |
| emilkowalski/skills | Does feedback begin at the point of interaction and respond naturally to interruption? |
| nextlevelbuilder/ui-ux-pro-max-skill | Do palette, typography and controls work together for this sector and reading distance? |
| DavidHDev/canvas-ui | What does the canvas communicate when motion is absent, and is its cost justified? |
| arif891/free_web_supply | Could a small native interaction achieve the same result with fewer dependencies? |
| arshawnarbabi/premium.md | Which repeatable visual detail belongs to this brand across pages and formats? |
| tammo1007/ui-design-minimal | What can disappear while affordances and hierarchy stay clear? |
| Chinto-lgtm/ui-explorer | Which alternative layout changes how someone discovers the content? |
| ybouane/liquidglass | Is translucency still legible against every moving background and with a solid fallback? |
| bradtraversy/design-resources-for-developers | Which asset fills a specific gap, and are its usage rights documented? |

## Make motion useful

- Design the static reading order first. Give one element priority per moment. As starting points use 120–200 ms for feedback, 250–450 ms for transitions and 500–800 ms for a deliberate editorial reveal. Tune to distance. Keep input responsive, interrupt transitions cleanly and avoid scroll hijacking or a mandatory intro.
- For headline reveals, wait for font metrics, preserve accessible text and reading order, and rebuild line splits on width changes after reverting old wrappers. Avoid splitting scripts with connected glyphs. Skip splits for reduced motion. Keep content visible if initialization fails.
- For an orbit gallery, derive the angle from active index and item count. Project depth into scale and stacking order. Keep the active photo unobstructed. Support touch, visible previous/next controls, keyboard and a clear selection indicator. Preserve vertical page scroll. Pause autoplay on interaction and offscreen, provide pause/resume, and avoid restarting after a user pause. Offer a flat scrollable gallery for small screens or reduced motion.
- For zoom, use true image dimensions, maintain order, contain focus in the dialog, support Escape and restore focus to the opener. Test close and reopen after navigation. Avoid competing gesture handlers.
- Consider PhotoSwipe for zoom, SplitType for editorial text and Anton for short display lines only where they suit the brief. Check actual availability, commercial terms, font coverage and notices. Distinguish downloaded, integrated, loaded and exercised. Verify the rendered font and actual interaction before claiming success. Do not install a toolkit by default.
- Reserve WebGL for effects that genuinely need depth or shaders. Cap rendering cost on mobile, stop idle loops, release resources on route changes and retain a usable static fallback.

## Finish the visitor journey

- Trace entry to proof to action. Build meaningful detail pages where warranted. Support direct URLs, refresh, browser history and sensible focus on route changes. Provide real action labels and working destinations. For a simulated form, make the local behavior explicit and never show a false delivery confirmation.
- Use semantic landmarks, descriptive headings, useful alt text, visible keyboard focus and labeled controls. Aim for 4.5:1 contrast for normal text, 3:1 for large text and meaningful controls. Prefer generous touch targets around 44 CSS pixels. Respect reduced motion and keep essential content available without hover.
- Supply route-specific titles, descriptions and share imagery where supported. Only use confirmed canonical URLs and accurate structured data. Size responsive images for display, prioritize the main visible image, lazy-load below the fold and avoid layout shifts. Inspect network failures and measure performance before claiming scores.

## Review the actual result

1. Build and run available checks. Render the changed views in a browser where possible. For full builds sample 320, 390, 768, 1024 and 1440 CSS pixels, plus intermediate widths near layout changes. Include a short landscape viewport and 200% zoom. For targeted edits prioritize affected widths and adjacent breakpoints.
2. Inspect the first screen, a content transition and footer at each key size. Look for clipped descenders, accidental horizontal scroll, isolated words, labels crossing images, lost contrast, sticky elements covering anchors and ornaments obscuring type. Check before fonts load, after settling and during motion. Fix the offending element instead of hiding page overflow.
3. Navigate with keyboard and touch where available. Exercise the main action, back/refresh, menu, gallery boundaries, overlay dismissal, reduced motion, loading and failure states. Use local test data and avoid real submissions. Compare the result with the brief and prior version. Fix observed defects and retest the affected path.
4. For an audit, report location, reproduction condition, impact and smallest effective fix in priority order. For delivery, summarize the result, tested devices or simulated sizes, assumptions and outstanding limitations. Distinguish static inspection from browser verification. When public sharing is requested, check each authorized URL independently in a signed-out context if available and disclose hosting expiry or access limits.
