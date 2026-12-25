"""Construit ../index.html (un seul fichier autonome) à partir des sources. Avant : npm ci"""
import subprocess
from pathlib import Path

D = Path(__file__).resolve().parent
read = lambda p: (D / p).read_text(encoding="utf-8")
lib = lambda p: read(p).replace("</script", "<\\/script").replace("//# sourceMappingURL", "// ")

s = read("index.src.html").replace("/*VERSION*/", read("../VERSION").strip())
s = s.replace("/*QR*/", lib("node_modules/qrcode-generator/qrcode.js"))
js = subprocess.run(["node_modules/.bin/esbuild", "nostr.js", "--bundle", "--minify", "--format=iife", "--target=es2020", "--legal-comments=none"],
                    cwd=D, check=True, capture_output=True, text=True).stdout
s = s.replace("/*SCHNORR*/", js.replace("</script", "<\\/script"))
s = s.replace("/*PEER*/", lib("node_modules/peerjs/dist/peerjs.min.js"))
s = s.replace("/*SONGS*/", read("songs.txt").strip().replace("\\", "\\\\").replace("`", ""))
(D / "../index.html").write_text(s, encoding="utf-8")
