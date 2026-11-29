# Alexey’s Dev World

An original animated pixel-art theme for the Jekyll blog. Articles remain in Markdown with their existing permalinks.

## Where to change things

- `assets/main.scss`: palette, layout, story scenery, responsive rules, animation, code styling.
- `_layouts/default.html`: shared navigation, metadata, footer, motion control.
- `_layouts/home.html`: homepage, island scene, five topic-world links.
- `_layouts/post.html`: readable article layout with an archive notice.
- `_layouts/page.html`: Writing, About, and legacy archive pages.
- `_includes/pixel-world.svg`: original inline SVG island illustration.
- `_includes/post-list.html`: article cards, generated automatically from posts.
- `assets/world.js`: persistent pause/play preference and reduced-motion support.
- `assets/search.js`: search and category filtering, including `?topic=Python` links.

The map links filter existing categories. AI Spaceport deliberately shows a coming-stories message while AI articles are still unpublished drafts. There is no audio or mandatory game interaction. Navigation works with normal links and keyboards. Without JavaScript, the Writing page displays every article.

## Switch to another theme

The Minima dependency remains available as the underlying Jekyll theme, but the local `_layouts` override its presentation. To return to standard Minima, remove or move the four local layout files and `assets/main.scss`, then restore the Minima-style `index.md` front matter (`layout: home`). To use a different theme, update the theme gem in `Gemfile`, `theme:` in `_config.yml`, and use the layout names the new theme supports. Post bodies and permalinks do not change.

## Preview and publish

See `README.md`. The theme needs no frontend build, image service, JavaScript framework, or external font CDN. Jekyll compiles Sass and renders SVG/HTML during the existing GitHub Pages workflow.
