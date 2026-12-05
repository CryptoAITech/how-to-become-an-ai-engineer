"""Used by Docker's HEALTHCHECK: exit 0 if /health answers, otherwise exit 1."""
import os, sys, urllib.request
try:
    urllib.request.urlopen(f"http://127.0.0.1:{os.environ.get('PORT', '8080')}/health", timeout=3)
except Exception:
    sys.exit(1)
