# Changing the theme

The active design is **Engineering Notebook**, a dark green skin on the gem-based Minima 2.5 theme. Jekyll takes its `home`, `page`, `post`, and `default` layouts from the gem. There are no local layout overrides tying posts to this theme.

- Main settings: `_config.yml` (`title`, `description`, navigation, `theme`).
- Design skin: `assets/main.scss` (accent color, font size, width).
- Content: `_posts/*.md`; drafts: `_drafts/*.md`.
- The old custom HTML design is retained in `dist/` as a reference, excluded from Jekyll builds. `build.py` is the legacy archive generator; do not run it to publish the new blog.

To switch to another gem-based Jekyll theme:

1. Replace `minima` in `Gemfile` with the theme's gem and supported version.
2. Update `theme:` in `_config.yml`.
3. Remove or adapt `assets/main.scss`, which imports Minima's stylesheet.
4. Check the new theme's layout names. The homepage uses `home`, articles use `post`, and other pages use `page`; adapt these names if necessary.
5. Run `bundle install`, then `bundle exec jekyll build` and preview.

Changing a theme never requires rewriting article bodies. Some themes use different configuration keys and layouts, so switching is not always a single setting.

The standard theme replaces the previous custom homepage and dark-mode toggle. Search and topic filtering remain on the Writing page. The previous design's files remain available in `dist/`.
