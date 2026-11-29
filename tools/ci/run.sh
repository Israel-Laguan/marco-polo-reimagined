#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
dockerfile="${DOCKERFILE:-tools/ci/Dockerfile}"
tag="${IMAGE_TAG:-million-publishing}"
docker build --pull --tag "$tag" -f "$dockerfile" tools/ci
docker run --rm --user "$(id -u):$(id -g)" --tmpfs /tmp:exec \
  --env HOME=/tmp --env SOURCE_DATE_EPOCH --volume "$PWD:/book" \
  "$tag" python3 tools/ci/build_edition.py "$@"