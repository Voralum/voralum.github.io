# -*- coding: utf-8 -*-
"""Copies the three prebuilt Firebase modules the private page uses, so that no script comes from another site.

    python -I src/privado/vendor.py <folder of node_modules/firebase>
"""
import json, re, sys
from pathlib import Path

src, out = Path(sys.argv[1]), Path(__file__).resolve().parents[2] / "privado/firebase"
version = json.loads((src / "package.json").read_text("utf-8"))["version"]
out.mkdir(parents=True, exist_ok=True)
for name in ("app", "auth", "firestore-lite"):
    text = (src / f"firebase-{name}.js").read_text("utf-8")
    text = text.replace(f"https://www.gstatic.com/firebasejs/{version}/firebase-app.js", "./firebase-app.js")
    text = re.sub(r"\n?//# sourceMappingURL=\S+\s*$", "\n", text)
    if re.search(r"""(from|import)\s*\(?["']https:""", text):
        sys.exit(f"firebase-{name}.js still imports from another site")
    (out / f"firebase-{name}.js").write_bytes(text.encode("utf-8"))
(out / "README.md").write_bytes(f"Firebase JS SDK {version}, Apache License 2.0, (c) Google LLC. Written by src/privado/vendor.py.\n".encode())
print("firebase", version)
