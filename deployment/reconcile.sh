#!/usr/bin/env bash
set -euo pipefail
: "${IMAGE:?Define IMAGE con la etiqueta del commit}"
docker compose -f deployment/compose.yml up -d --no-build --remove-orphans
for i in $(seq 1 30); do
  if curl -fsS http://127.0.0.1:8001/health; then exit 0; fi
  sleep 2
done
exit 1
