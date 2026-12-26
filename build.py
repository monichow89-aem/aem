"""Build individual and combined FileVault application packages."""
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

base = Path(__file__).resolve().parent
source = base / "src/jcr_root"
vault = base / "src/META-INF/vault"
output = base / "dist"
output.mkdir(exist_ok=True)
components = sorted(source.glob("apps/moni/components/*/.content.xml"))
properties = (vault / "properties.xml").read_text()
version = ET.fromstring(properties).find("entry[@key='version']").text


def build(name, files):
    package = "aem-" + name
    filters = ET.Element("workspaceFilter", version="1.0")
    entries = {}
    for file in files:
        ET.parse(file)
        root = "/" + file.parent.relative_to(source).as_posix()
        ET.SubElement(filters, "filter", root=root)
        entries["jcr_root" + root + "/.content.xml"] = file.read_bytes()
    entries["META-INF/vault/filter.xml"] = ET.tostring(filters, encoding="utf-8")
    entries["META-INF/vault/properties.xml"] = properties.replace("aem-components", package)
    with ZipFile(output / f"{package}-{version}.zip", "w") as archive:
        for path, data in entries.items():
            archive.writestr(ZipInfo(path), data, compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    if not components:
        raise SystemExit("No component definitions found")
    for component in components:
        build(component.parent.name, [component])
    build("components", components)
