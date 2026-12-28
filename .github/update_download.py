import json
import os
import pathlib
import re
import sys
import urllib.request

REPO = "Sanggi18/SRMusic"
FILES = [
    ("arm64-v8a", "Almost every phone from recent years. Choose this one if unsure."),
    ("armeabi-v7a", "Older 32-bit phones"),
    ("universal", "Works on both"),
]

request = urllib.request.Request(
    f"https://api.github.com/repos/{REPO}/releases/latest",
    headers={"User-Agent": "srmusic-readme"},
)
if token := os.environ.get("GITHUB_TOKEN"):
    request.add_header("Authorization", f"Bearer {token}")
release = json.load(urllib.request.urlopen(request, timeout=30))

rows = ["| File | For | Size | Download |", "|---|---|---|---|"]
for abi, use in FILES:
    asset = next((a for a in release["assets"] if a["name"].endswith(f"{abi}.apk")), None)
    if asset is None:
        sys.exit(f"{release['tag_name']} has no {abi} APK, README unchanged")
    size = f"{asset['size'] / 1048576:.1f} MB"
    rows.append(f"| `{abi}` | {use} | {size} | [Download]({asset['browser_download_url']}) |")

table = "\n".join(["", *rows, ""])
readme = pathlib.Path(__file__).parent.parent / "README.md"
text = readme.read_text(encoding="utf-8")
new, count = re.subn(
    r"(<!-- download:start -->\n).*?(\n<!-- download:end -->)",
    lambda m: m[1] + table + m[2],
    text,
    flags=re.S,
)
if count != 1:
    sys.exit("The download markers are missing in README.md")
readme.write_text(new, encoding="utf-8", newline="\n")
