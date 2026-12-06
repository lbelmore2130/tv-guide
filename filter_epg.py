#!/usr/bin/env python3
"""Trim a full XMLTV guide to the channel IDs in channels.txt.
Usage: filter_epg.py FULL.xml channels.txt OUT.xml"""
import sys, xml.etree.ElementTree as ET
src, keep_path, out = sys.argv[1:4]
keep = {l.strip() for l in open(keep_path) if l.strip()}
root = ET.parse(src).getroot()
new = ET.Element("tv", {"generator-info-name": "tv-guide"})
new.extend(e for e in root if (e.get("id") if e.tag == "channel" else e.get("channel")) in keep)
ch = sum(1 for e in new if e.tag == "channel"); pr = len(new) - ch
if ch < 500 or pr < 10000:
    sys.exit(f"Refusing to publish: only {ch} channels / {pr} listings (source changed?)")
ET.ElementTree(new).write(out, encoding="utf-8", xml_declaration=True)
print(f"{ch} channels, {pr} listings")
