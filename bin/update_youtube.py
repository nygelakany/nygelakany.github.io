#!/usr/bin/env python3
"""Refresh _data/youtube.json from the public YouTube RSS feeds listed in _data/youtube_sources.yml.

No API key is needed. If YouTube cannot be reached, the existing youtube.json is kept unchanged.
Run from the repository root:  python3 bin/update_youtube.py
"""
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "_data" / "youtube_sources.yml"
OUTPUT = ROOT / "_data" / "youtube.json"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
FEED = "https://www.youtube.com/feeds/videos.xml?{}={}"


def fetch(kind, ident):
    req = urllib.request.Request(FEED.format(kind, ident), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        root = ET.fromstring(resp.read())
    videos = []
    for entry in root.findall("a:entry", NS):
        videos.append(
            {
                "id": entry.find("yt:videoId", NS).text,
                "title": entry.find("a:title", NS).text,
                "published": entry.find("a:published", NS).text[:10],
                "channel": entry.find("yt:channelId", NS).text,
            }
        )
    return videos


def main():
    src = yaml.safe_load(SOURCES.read_text())
    try:
        latest = fetch("channel_id", src["channel"]["id"])[: src.get("latest_count", 9)]
        playlists = []
        for pl in src.get("playlists", []):
            vids = fetch("playlist_id", pl["id"])
            if not vids:
                continue
            own = [v for v in vids if v["channel"] == src["channel"]["id"]] or vids
            playlists.append(
                {
                    "id": pl["id"],
                    "title": pl.get("title"),
                    "first_video": own[0]["id"],  # first of the channel's own videos, in playlist order
                    "count": len(own),  # the feed returns at most 15
                    "updated": max(v["published"] for v in own),
                }
            )
    except Exception as err:  # keep the last good data if YouTube is unreachable
        print(f"update_youtube: keeping existing data ({err})", file=sys.stderr)
        return 0
    for v in latest:
        v.pop("channel", None)
    OUTPUT.write_text(json.dumps({"channel": src["channel"], "latest": latest, "playlists": playlists}, indent=2, ensure_ascii=False) + "\n")
    print(f"update_youtube: {len(latest)} latest videos, {len(playlists)} playlists")
    return 0


if __name__ == "__main__":
    sys.exit(main())
