#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/site"
exec bundle exec jekyll serve --livereload "$@"
