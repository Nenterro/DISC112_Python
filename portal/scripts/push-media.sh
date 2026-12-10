#!/usr/bin/env bash
# Uploads the staged MP4s to the video server over Tailscale.
# Only files that are new or changed are sent (compared by size + time).
# Usage: npm run push-media        (after `npm run manifest`)
set -euo pipefail
HOST="${MEDIA_HOST:-huzaifa@100.97.146.42}"
DEST="${MEDIA_DEST:-~/Docker/course-media/videos}"
cd "$(dirname "$0")/../media-staging"
ssh "$HOST" "mkdir -p $DEST"
if command -v rsync >/dev/null; then
  rsync -av --progress ./*.mp4 "$HOST:$DEST/"
else
  scp ./*.mp4 "$HOST:$DEST/"
fi
