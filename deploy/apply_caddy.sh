#!/bin/bash
# Adds the /since/ block to the sentientsystems.live site in the Caddyfile, once.
# Run as root on the Consortium. Backs up first, validates before reloading, and
# puts the backup back if the new file is not valid.
set -e
CADDY=/etc/caddy/Caddyfile
BLOCK=/tmp/since_caddy_block.txt
if grep -q "handle_path /since/\*" "$CADDY"; then echo "already there, nothing to do"; exit 0; fi
BACKUP="$CADDY.bak-$(date +%Y%m%d-%H%M)-since"
cp "$CADDY" "$BACKUP"
python3 - "$CADDY" "$BLOCK" <<'PY'
import sys
path, block = sys.argv[1], open(sys.argv[2], encoding="utf-8").read()
text = open(path, encoding="utf-8").read()
anchor = "\t# Ren's Desk: cards waiting on Ren"
assert text.count(anchor) == 1, "anchor line not found exactly once"
open(path, "w", encoding="utf-8").write(text.replace(anchor, block + anchor))
PY
if caddy validate --config "$CADDY" --adapter caddyfile >/tmp/since_caddy_validate.log 2>&1; then
  systemctl reload caddy && echo "reloaded; backup at $BACKUP"
else
  cp "$BACKUP" "$CADDY"; echo "NOT VALID, backup restored:"; tail -5 /tmp/since_caddy_validate.log; exit 1
fi
