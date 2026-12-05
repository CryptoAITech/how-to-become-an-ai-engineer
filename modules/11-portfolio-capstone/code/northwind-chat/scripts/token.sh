#!/usr/bin/env bash
# Prints an access token for the eval runner (machine-to-machine client credentials). Reads .env.
set -euo pipefail
cd "$(dirname "$0")/.." && set -a && . ./.env && set +a
curl -s -d grant_type=client_credentials -d client_id=northwind-eval -d "client_secret=$EVAL_CLIENT_SECRET" \
  "$OIDC_ISSUER/protocol/openid-connect/token" | python3 -c "import json,sys; print(json.load(sys.stdin)['access_token'])"
