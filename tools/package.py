from __future__ import annotations
import hashlib, os, zipfile
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XML = os.path.join(ROOT, "packaging", "template.xml")
OUT = os.path.join(ROOT, "dist", "XtremeExtensionPack-1.3.0.999-MP139.mpe1")

def main():
    root = ET.parse(XML).getroot()
    entries = root.findall("./Groups/Items/GroupItem/Files/Items/FileItem")
    uniq = root.findall("./UniqueFileList/Items/FileItem")
    if len(entries) != len(uniq): raise SystemExit(f"entries {len(entries)} != unique {len(uniq)}")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for e in entries:
            local = e.findtext("LocalFileName") or ""
            src = os.path.join(ROOT, local.replace("/", os.sep))
            if not os.path.isfile(src): raise SystemExit("missing payload " + local)
            name = (e.findtext("ZipFileName") or "").replace("\\", "/")
            z.writestr(name, open(src, "rb").read())
        z.writestr("MediaPortalExtension.xml", ET.tostring(root, encoding="utf-8", xml_declaration=True))
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    open(OUT + ".sha256", "w", encoding="utf-8").write(f"{digest}  {os.path.basename(OUT)}\n")
    print("package", OUT, os.path.getsize(OUT), "files", len(entries), "sha", digest)
if __name__ == "__main__":
    main()
