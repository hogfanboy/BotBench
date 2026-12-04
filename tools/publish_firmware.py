#!/usr/bin/env python3
"""Used by the GitHub Actions build. Copies a built project into the firmware
site (the gh-pages branch checkout) and adds it to firmware/list.json, newest first.

  publish_firmware.py <pages_dir> <project> <build_dir> <commit_sha> <commit_message>
"""
import json, shutil, sys
from datetime import datetime, timezone
from pathlib import Path

pages, project, build_dir, sha, message = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), sys.argv[4], sys.argv[5]
merged = sorted(build_dir.glob("*.merged.bin"))
if not merged:
    sys.exit(f"No merged .bin found in {build_dir}")

now = datetime.now(timezone.utc)
fw_id = now.strftime("%Y%m%d-%H%M%S") + "-" + project
dest = pages / "firmware" / fw_id
dest.mkdir(parents=True)
shutil.copy(merged[0], dest / "firmware.bin")

title = message.strip().splitlines()[0][:120] if message.strip() else project
(dest / "manifest.json").write_text(json.dumps({
    "name": f"BotBench: {project}",
    "version": now.strftime("%Y-%m-%d %H:%M UTC"),
    "new_install_prompt_erase": False,
    "builds": [{"chipFamily": "ESP32-S3", "parts": [{"path": "firmware.bin", "offset": 0}]}],
}, indent=2))

list_file = pages / "firmware" / "list.json"
items = json.loads(list_file.read_text()) if list_file.exists() else []
items.insert(0, {
    "id": fw_id,
    "project": project,
    "built": now.isoformat(timespec="seconds"),
    "message": title,
    "commit": sha[:7],
    "manifest": f"firmware/{fw_id}/manifest.json",
    "bytes": (dest / "firmware.bin").stat().st_size,
})
items.sort(key=lambda i: i["built"], reverse=True)
list_file.write_text(json.dumps(items, indent=2))
print(f"Added {fw_id} ({len(items)} firmware builds in the list)")
