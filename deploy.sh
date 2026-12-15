#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if [[ "$(git branch --show-current)" != main ]]; then
  echo "请从 main 分支发布。" >&2
  exit 1
fi
if [[ -n "$(git status --porcelain --untracked-files=normal)" ]]; then
  git status --short
  echo "还有未提交的改动。请确认要公开的文件并提交，再执行 npm run deploy。" >&2
  exit 1
fi

git push origin main
echo "查看构建与发布进度 https://github.com/gaoguodong03/gdBlog/actions/workflows/pages.yml"
