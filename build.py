"""Builds www/ (Android app + installable web app) from the Bachat page."""
import re, json, hashlib, sys
src = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/bachat.html'
s = open(src).read()
s = s.replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n', '')
s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>\n', '', s)
s = s.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
s = s.replace('https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js', 'xlsx.full.min.js')
s = s.replace('<script src="xlsx.full.min.js"></script>', '<script src="capacitor.js"></script>\n<script src="xlsx.full.min.js"></script>')
head = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0F4652">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Bachat">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="stylesheet" href="fonts.css">
<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>
'''
i = s.index('</style>') + len('</style>')
sw = '''<script>
if ("serviceWorker" in navigator && location.protocol === "https:" && !(window.Capacitor && window.Capacitor.isNativePlatform && window.Capacitor.isNativePlatform())) {
  var hadCtrl = !!navigator.serviceWorker.controller;
  navigator.serviceWorker.register("sw.js").then(function(reg){
    document.addEventListener("visibilitychange", function(){ if(!document.hidden) reg.update().catch(function(){}); });
  }).catch(function(){});
  navigator.serviceWorker.addEventListener("controllerchange", function(){
    if(!hadCtrl){ hadCtrl = true; return; }
    var b = document.getElementById("updBanner"); if(!b) return;
    document.getElementById("updTitle").textContent = "Bachat has been updated";
    document.getElementById("updText").textContent = "Tap Refresh to start using the new version.";
    var btn = document.getElementById("updBtn"); btn.textContent = "Refresh"; btn.removeAttribute("href");
    btn.onclick = function(e){ e.preventDefault(); location.reload(); };
    b.hidden = false;
  });
}
</script>'''
s = head + s[:i] + '\n</head><body>\n' + s[i:] + '\n' + sw + '\n</body></html>\n'
open('www/index.html', 'w').write(s)
fonts = [('Noto Nastaliq Urdu', 700, 'nastaliq-700'), ('Figtree', 400, 'figtree-400'), ('Figtree', 500, 'figtree-500'),
         ('Figtree', 600, 'figtree-600'), ('Figtree', 700, 'figtree-700'), ('Bricolage Grotesque', 600, 'bricolage-600'), ('Bricolage Grotesque', 800, 'bricolage-800')]
open('www/fonts.css', 'w').write(''.join(f'@font-face{{font-family:"{f}";font-weight:{w};font-style:normal;font-display:swap;src:url(fonts/{n}.woff2) format("woff2")}}\n' for f, w, n in fonts))
json.dump({"name": "Bachat", "short_name": "Bachat", "start_url": "./", "scope": "./", "display": "standalone",
           "background_color": "#F5F2EA", "theme_color": "#0F4652", "description": "Simple money tracker",
           "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
          open('www/manifest.webmanifest', 'w'), indent=1)
files = ['./', 'index.html', 'fonts.css', 'xlsx.full.min.js', 'capacitor.js', 'manifest.webmanifest',
         'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png'] + [f'fonts/{n}.woff2' for _, _, n in fonts]
ver = hashlib.md5(s.encode()).hexdigest()[:10]
open('www/sw.js', 'w').write(f'''const CACHE = "bachat-{ver}";
const FILES = {json.dumps(files)};
self.addEventListener("install", e => {{ e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); }});
self.addEventListener("activate", e => {{ e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); }});
self.addEventListener("fetch", e => {{ if (e.request.method !== "GET") return;
  e.respondWith(caches.match(e.request, {{ignoreSearch: true}}).then(r => r || fetch(e.request).then(res => {{ const copy = res.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); return res; }}).catch(() => caches.match("index.html")))); }});
''')
print('built www, cache', ver)
