#!/bin/bash
# Install the Python packages of the scan-to-ebook-heyz skill in cloud sessions.
set -euo pipefail

if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

cd "${CLAUDE_PROJECT_DIR:-.}"
req=.claude/skills/scan-to-ebook-heyz/requirements.txt
[ -f "$req" ] || exit 0

# Run the install only if a listed file has changed since the install last succeeded
hashes="$(python3 -I -c 'import sysconfig; print(sysconfig.get_path("purelib"))')/.session-start.sha256"
if ! sha256sum --check --status "$hashes" 2>/dev/null; then
  rm -f "$hashes"
  python3 -m pip install --quiet -r "$req"
  sha256sum .claude/hooks/session-start.sh "$req" > "$hashes" || rm -f "$hashes"
fi
