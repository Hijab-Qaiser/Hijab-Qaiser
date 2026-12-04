"""Remove the language pie and radar overlays from a github-profile-3d-contrib SVG,
leaving only the 3D contribution calendar and its totals."""

import sys
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")

# Classes that only appear inside the radar chart and the language pie chart.
OVERLAY_CLASSES = {"radar", "stroke-bg"}


def is_overlay(element: ET.Element) -> bool:
    return any(
        OVERLAY_CLASSES & set((node.get("class") or "").split())
        for node in element.iter()
    )


def main(path: str) -> None:
    tree = ET.parse(path)
    root = tree.getroot()
    overlays = [c for c in root if c.tag == f"{{{SVG_NS}}}g" and is_overlay(c)]
    if not overlays:
        sys.exit(f"{path}: no overlay groups found, SVG layout may have changed")
    for group in overlays:
        root.remove(group)
    tree.write(path, encoding="utf-8", xml_declaration=False)
    print(f"{path}: removed {len(overlays)} overlay group(s)")


if __name__ == "__main__":
    main(sys.argv[1])
