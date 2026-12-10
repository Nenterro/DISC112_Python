#!/usr/bin/env bash
# Build and (re)start the portal on the home server. Run from the repo root on the server:
#   ./portal/deploy/deploy.sh
# Videos: released finals live on the external drive in $VIDEOS (named like u1_01_first_program.mp4).
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
VIDEOS="${VIDEOS:-/media/huzaifa/JJHHNR/DISC112/videos}"
export PATH="$HOME/.local/node/bin:$PATH"

cd "$REPO/portal"
npm ci --no-audit --no-fund
# Only videos present on the drive are listed as released; nothing is copied off the drive.
FINAL_DIR="$VIDEOS" MEDIA_STAGE=0 node scripts/build-manifest.mjs
VITE_MEDIA_BASE=/media VITE_TUTOR_URL=/ npx vite build

cd "$HOME/Docker"
docker compose up -d --build disc112-tutor disc112-site
docker compose ps disc112-tutor disc112-site
