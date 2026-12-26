"""Build a FileVault package using Python's standard library."""
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZIP_DEFLATED, ZipFile

base = Path(__file__).resolve().parent
source = base / "src"
vault = source / "META-INF/vault"
properties = ElementTree.parse(vault / "properties.xml")
metadata = {entry.get("key"): entry.text for entry in properties.findall("entry")}
root = ElementTree.parse(vault / "filter.xml").find("filter").attrib["root"]
component = source / "jcr_root" / root.lstrip("/") / ".content.xml"
ElementTree.parse(component)

output = base / "dist" / f"{metadata['name']}-{metadata['version']}.zip"
output.parent.mkdir(exist_ok=True)
with ZipFile(output, "w", ZIP_DEFLATED) as package:
    for path in (vault / "properties.xml", vault / "filter.xml", component):
        package.write(path, path.relative_to(source))
print(output)
