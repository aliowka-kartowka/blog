# Alexey Vishnevsky's blog

Jekyll + the original **Alexey’s Dev World** pixel-art theme, ready for GitHub Pages. Article content and presentation are separate. Nine recovered posts retain their dates, original URLs, images, and code examples.

## Write a post

Create `_posts/YYYY-MM-DD-your-slug.md`:

```markdown
---
title: "Your title"
date: 2026-11-29 12:00:00 +0200
categories: [Python]
description: "A short summary for search results and the Writing page."
---

Write Markdown here.
```

Layout and author come from `_config.yml`. New posts use `/year/month/slug/`; recovered posts have explicit permalinks. Use a date at or before publication time: future posts stay unpublished. Drafts belong in `_drafts/` and are excluded from production.

For images, use `![Description]({{ '/assets/your-image.png' | relative_url }})`.

## Run locally

Use Ruby 3.3 and Bundler:

```sh
cd site
bundle install
bundle exec jekyll serve --livereload
```

Open http://localhost:4000. Add `--drafts` to preview drafts. A production build is `JEKYLL_ENV=production bundle exec jekyll build`; output goes to `_site/`.

## Publish with GitHub Pages

The repository-root `.github/workflows/pages.yml` builds this folder, then deploys `_site`. It runs on pushes to the existing `master` branch and manually via Actions. Pull requests build without deployment. If you rename the default branch, update the workflow trigger.

1. Push these files to the existing repository.
2. In repository Settings → Pages, choose **GitHub Actions** as the source.
3. Run the workflow and confirm it succeeds.
4. Set `alexeyvishnevsky.com` as the custom domain in Pages settings before changing DNS. The `CNAME` file already contains that domain.
5. Point the domain's apex and `www` DNS records to GitHub Pages, then enable Enforce HTTPS when available. Keep unrelated mail records.

`url` is the canonical custom-domain origin. The workflow uses Pages' `base_path` for project-site previews before the custom domain is connected. Generated page links, images and search assets respect that path.

The local GitHub CLI login was invalid at migration time; no deployment or DNS change has been made.

## Design and archive

See `THEME.md` for changing the theme. Search and topic filters are on `/blog/`. RSS (`/feed.xml`) and the sitemap (`/sitemap.xml`) are generated automatically from posts. Legacy taxonomy and date archive pages remain available.

`dist/` and `build.py` belong to the previous static implementation and are excluded from Jekyll publication. The original recovery archive is untouched. Do not run `build.py` for normal editing; edit Markdown directly.
