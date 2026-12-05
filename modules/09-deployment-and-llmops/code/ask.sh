#!/usr/bin/env bash
# Ask the running API one question: ./ask.sh "How long is a password reset link valid?"
curl -s localhost:${PORT:-8080}/ask -H 'content-type: application/json' \
  -d "$(jq -n --arg q "$1" '{question: $q}')" | jq '{answer, source, model, cached}'
