"""Restore article modification times for Hexo's updated_option: mtime."""
import json
import os
import subprocess
from datetime import datetime
from pathlib import Path

# Before the import, GitHub only stored rendered pages. Their Open Graph
# modified_time values preserve the original timestamps of these articles.
IMPORT = "c4029895531ee187843eaf889ea75f20d5e7fd96"
original = json.loads(Path(__file__).with_name("imported-post-times.json").read_text())

for post in Path("source/_posts").rglob("*.md"):
    commit, timestamp = subprocess.check_output(
        ["git", "log", "-1", "--format=%H %ct", "--", post], text=True
    ).split()
    if commit == IMPORT:
        timestamp = datetime.fromisoformat(original[post.name].replace("Z", "+00:00")).timestamp()
    os.utime(post, (post.stat().st_atime, float(timestamp)))
