"""Build Five Letters from src/ into the site files at the repository root.

Run from the repository root:
    npm install
    pip install -r requirements.txt
    python3 src/build.py

Bump VERSION (and add a CHANGELOG entry) before each release. The service
worker cache name follows VERSION, so phones pick up the new version.
"""
import base64
import json
import os

from PIL import Image, ImageDraw

VERSION = "1.4.0"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
FONT = os.path.join(ROOT, "node_modules", "@fontsource", "atkinson-hyperlegible", "files",
                    "atkinson-hyperlegible-latin-%s-normal.woff2")


def b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def build_html():
    with open(os.path.join(SRC, "lists.json")) as f:
        lists = json.load(f)
    with open(os.path.join(SRC, "template.html")) as f:
        html = f.read()
    html = (html.replace("__FONT400__", b64(FONT % "400"))
                .replace("__FONT700__", b64(FONT % "700"))
                .replace("__WORDS__", json.dumps(lists, separators=(",", ":")))
                .replace("__VERSION__", VERSION))
    with open(os.path.join(ROOT, "index.html"), "w") as f:
        f.write(html)


def build_manifest():
    manifest = {
        "name": "Five Letters",
        "short_name": "Five Letters",
        "start_url": "./",
        "scope": "./",
        "display": "standalone",
        "background_color": "#FFFFFF",
        "theme_color": "#FFFFFF",
        "icons": [
            {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }
    with open(os.path.join(ROOT, "manifest.webmanifest"), "w") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")


def build_service_worker():
    sw = """const CACHE = 'five-letters-%s';
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))); self.clients.claim(); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(fetch(e.request).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); return r; })
    .catch(() => caches.match(e.request).then(r => r || caches.match('index.html'))));
});
""" % VERSION
    with open(os.path.join(ROOT, "sw.js"), "w") as f:
        f.write(sw)


def build_icons():
    size = 2048
    im = Image.new("RGB", (size, size), "#FFFFFF")
    d = ImageDraw.Draw(im)
    colours = [["#1B7F3B", "#F2B705"], ["#5F6368", "#1B7F3B"]]
    margin, gap = int(size * 0.2), int(size * 0.04)
    tile = (size - 2 * margin - gap) // 2
    for r in range(2):
        for c in range(2):
            x, y = margin + c * (tile + gap), margin + r * (tile + gap)
            d.rounded_rectangle([x, y, x + tile, y + tile], radius=int(tile * 0.12), fill=colours[r][c])
    for s in (512, 192):
        im.resize((s, s), Image.LANCZOS).save(os.path.join(ROOT, "icon-%d.png" % s))


if __name__ == "__main__":
    build_html()
    build_manifest()
    build_service_worker()
    build_icons()
    print("Built Five Letters", VERSION)
