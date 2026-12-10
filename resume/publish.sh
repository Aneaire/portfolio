#!/usr/bin/env bash
# Copy the latest built resume into public/ so the site serves it.
set -euo pipefail

cd "$(dirname "$0")"
src="Resume v2.pdf"
dest="../public/Resume - Angelo Santiago.pdf"

if [[ ! -f "$src" ]]; then
  echo "missing $src, build the PDF first" >&2
  exit 1
fi

cp "$src" "$dest"
# Keep the legacy filename working for links already shared.
cp "$src" "../public/Resume UPDATED.pdf"
echo "published $dest"
