#!/usr/bin/env python3
"""Write youtube.json: the STiMUL-i channel's public videos, newest first, as [[videoId, title], ...].
A web page can't read YouTube's feed itself, so the website reads this copy instead."""
import json, re, sys, urllib.request, xml.etree.ElementTree as ET
CHANNEL = 'UCf-XvQ1pnJwpZ81Tv7xkr2g'
url = f'https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL}'
xml = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read()
ns = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015', 'media': 'http://search.yahoo.com/mrss/'}
out = []
for e in ET.fromstring(xml).findall('a:entry', ns):
    vid = e.findtext('yt:videoId', '', ns); t = e.findtext('media:group/media:title', '', ns) or e.findtext('a:title', '', ns)
    if vid: out.append([vid, re.sub(r'^STiMUL-i\s*\|\s*', '', t).strip()])
if not out: sys.exit('feed had no videos; keeping the old list')
json.dump(out, open('youtube.json', 'w'), ensure_ascii=False, indent=0); print(len(out), 'videos')
