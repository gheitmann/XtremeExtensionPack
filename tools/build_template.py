from __future__ import annotations
import os, uuid, zipfile
import xml.etree.ElementTree as ET
from xml.dom import minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIN = os.path.join(ROOT, "tree", "skin", "Xtreme")
ORIG = os.path.join(ROOT, "_incoming", "XtremeExtensionPack-1.3.0.0.mpe1")
OUT = os.path.join(ROOT, "packaging", "template.xml")
NS = uuid.UUID("0656bca5-afe1-4da8-a616-81391d4b73ff")
VERSION = (1, 3, 0, 999)

def ver(parent, v):
    for tag, val in zip(("Major","Minor","Build","Revision"), v):
        ET.SubElement(parent, tag).text = str(val)
    return parent

def main():
    with zipfile.ZipFile(ORIG) as z:
        orig = ET.fromstring(z.read("MediaPortalExtension.xml"))
    files = []
    for dp, _, ns in os.walk(SKIN):
        for n in sorted(ns):
            full = os.path.join(dp, n)
            rel = os.path.relpath(full, SKIN)
            files.append((rel.replace(os.sep, "/"), r"%Skin%\Xtreme" + "\\" + rel))
    files.sort(key=lambda x: x[1].lower())
    root = ET.Element("PackageClass")
    ET.SubElement(root, "Version").text = "2.0"
    deps = ET.SubElement(ET.SubElement(root, "Dependencies"), "Items")
    for kind, mn, mx, warn, msg in (
        ("MediaPortal", (1,4,0,0), (1,999,999,999), True, "Xtreme eXtension Pack targets MediaPortal 1.39. Other MP1 releases are unverified."),
        ("Installer", (1,4,0,0), (1,999,999,999), True, "Installer compatibility warning."),
        ("Skin", (1,4,0,0), (1,4,0,0), False, "Requires MediaPortal skin engine 1.4.0.0."),
    ):
        d = ET.SubElement(deps, "DependencyItem")
        ET.SubElement(d, "Type").text = kind
        ET.SubElement(d, "Id")
        ver(ET.SubElement(d, "MinVersion"), mn)
        ver(ET.SubElement(d, "MaxVersion"), mx)
        ET.SubElement(d, "WarnOnly").text = "true" if warn else "false"
        ET.SubElement(d, "Message").text = msg
        ET.SubElement(d, "Name").text = kind
        ET.SubElement(d, "Condition").text = "None"
    secs = orig.find("Sections")
    if secs is None:
        raise SystemExit("original sections missing")
    root.append(secs)
    g = ET.SubElement(root, "GeneralInfo")
    ET.SubElement(g, "Name").text = "Xtreme eXtension Pack"
    ET.SubElement(g, "Id").text = str(NS)
    ET.SubElement(g, "Author").text = "Gianni aka Marduk65; 1.39 repack by gheitmann"
    ET.SubElement(g, "HomePage").text = "https://github.com/gheitmann/XtremeExtensionPack"
    ET.SubElement(g, "ForumPage").text = "https://forum.team-mediaportal.com/threads/themes-mods-addons-for-skin-xtreme.112445/"
    ET.SubElement(g, "UpdateUrl")
    ver(ET.SubElement(g, "Version"), VERSION)
    ET.SubElement(g, "ExtensionDescription").text = (
        "Xtreme eXtension Pack: additional themes, backdrops, icons, analog clocks and home overlays for the Xtreme 1.39 skin. Original by Marduk65.")
    ET.SubElement(g, "VersionDescription").text = (
        "1.3.0.999: MediaPortal 1.39 repack for Xtreme 1.9.2. Keeps all original add-on files; package metadata refreshed for MediaPortal 1.39 (x86 and x64).")
    ET.SubElement(g, "DevelopmentStatus").text = "Stable"
    ET.SubElement(g, "OnlineLocation")
    ET.SubElement(g, "ReleaseDate").text = "2026-12-20T00:00:00"
    ET.SubElement(g, "Tags").text = "skin,xtreme,themes,addon"
    ET.SubElement(g, "Location")
    ET.SubElement(g, "PlatformCompatibility").text = "AnyCPU"
    params = ET.SubElement(ET.SubElement(g, "Params"), "Items")
    for name, value, kind in (("Icon", "", "File"), ("Online Icon", "", "String"), ("Configuration file", "", "Template"), ("Online Screenshots", "", "String"), ("Force to uninstall on update", "no", "Bool")):
        p = ET.SubElement(params, "SectionParam", Name=name)
        ET.SubElement(p, "Value").text = value
        ET.SubElement(p, "ValueType").text = kind
    groups = ET.SubElement(ET.SubElement(root, "Groups"), "Items")
    grp = ET.SubElement(groups, "GroupItem", Name="Skin Files")
    ET.SubElement(grp, "DisplayName").text = "Skin Files"
    ET.SubElement(grp, "DefaulChecked").text = "true"
    ET.SubElement(grp, "Description").text = "Xtreme eXtension Pack add-on files"
    fitems = ET.SubElement(ET.SubElement(grp, "Files"), "Items")
    uniq = ET.SubElement(ET.SubElement(root, "UniqueFileList"), "Items")
    for i, (rel, dest) in enumerate(files):
        local = "tree/skin/Xtreme/" + rel
        zname = r"Installer{CopyFile}\{" + str(uuid.uuid5(NS, rel)) + "}-" + os.path.basename(rel)
        for parent in (fitems, uniq):
            fi = ET.SubElement(parent, "FileItem", {"InstallType":"CopyFile","SystemFile":"false","Modified":"true","Condition":"None"})
            ET.SubElement(fi, "Param1")
            ET.SubElement(fi, "UpdateOption").text = "AlwaysOverwrite"
            ET.SubElement(fi, "LocalFileName").text = local
            ET.SubElement(fi, "ZipFileName").text = zname
            ET.SubElement(fi, "DestinationFilename").text = dest
    ET.indent(root, space="  ")
    OUT_DIR = os.path.dirname(OUT); os.makedirs(OUT_DIR, exist_ok=True)
    ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
    print("entries", len(files), "->", OUT)

if __name__ == "__main__":
    main()
