#!/usr/bin/env python3
"""Writes skin/version.json from the version on the skin page. WTS Skin (1.0.3 and later) reads that file on FM's main
menu and offers the download when it is newer than the installed version. Run by .github/workflows/skin-version.yml."""
import json, pathlib, re, sys

skin = pathlib.Path(__file__).resolve().parent.parent / "skin"
page = (skin / "index.html").read_text(encoding="utf-8")
version = r"(\d+\.\d+\.\d+)"
top = set(re.findall(rf"<span>Version {version}</span>", page))
downloads = set(re.findall(rf'name:"WTS Skin {version} ', page))
if len(top) != 1 or top != downloads:
    sys.exit(f"skin/version.json not changed: the page's top bar says {sorted(top)} and its downloads say {sorted(downloads)}. "
             "Both must show the same version.")
(skin / "version.json").write_text(json.dumps({"version": top.pop()}) + "\n", encoding="utf-8")
