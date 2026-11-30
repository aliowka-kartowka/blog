# Robot Workshop theme

The live Jekyll theme follows the selected Robot Workshop concept: near-black navy, mint neon panel edges, monospace navigation and article cards, and a detailed pixel-art robot workbench.

- `_layouts/home.html`: artwork, clickable topic shelf, information panels, latest articles.
- `assets/robot-workshop.png`: original generated artwork based on the approved visual concept. Keep source originals in `generated_images/` when editing.
- `assets/main.scss`: all visual styles, responsive layouts, glow/spark animations, reading styles.
- `_includes/story-art.svg`: category-specific vector illustrations used above article titles.
- `_includes/post-list.html`: cards from real post metadata and publication dates.
- `_layouts/default.html`, `page.html`, `post.html`: shared navigation, pages, article presentation.
- `assets/world.js`: persistent motion preference and reduced-motion support.
- `assets/search.js`: article search and topic filtering.

The artwork is static; sparks and status-bar glow are CSS overlays. Shelf labels are real keyboard-accessible links. The robot itself is not a skeletal animation or video. All text, dashboard panels, cards, and controls are HTML, not text embedded in the image. Notebook status is derived from the posts; the build log is decorative workshop copy, not live CI telemetry.

Posts remain Markdown with original URLs. AI stories remain unpublished drafts. `/projects/` introduces DeltaTest and links to the public project.

To replace the theme later, change the layout files and stylesheet. Minima remains an installed fallback; moving the local layouts and stylesheet out of the source restores its defaults. Article bodies do not need to change.
