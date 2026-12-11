"""Build the exact versioned download from the checked-in tables and imagery."""

import argparse
import csv
import hashlib
import re
from pathlib import Path, PurePosixPath
from urllib.request import Request, urlopen
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
VERSION = "v2026.12.1"
TABLES = ("ghsl-built-surface.csv", "landsat-acquisitions.csv", "landsat-composites.csv",
          "release-inventory.csv", "source-register.csv")
IMAGE_PATTERN = re.compile(r"landsat/riyadh_(2016|2020|2023|2026)_true_color\.webp$")
IMAGE_BASE = "https://aalaklabi.com/riyadh/data/"
ATTRIBUTION = """Riyadh Open Data — imagery and data attribution

Landsat imagery: U.S. Geological Survey Landsat Collection 2 Level-2. Source imagery is in the public domain.
Catalogue used by the project: Microsoft Planetary Computer. The WebPs are the Riyadh study's processed display composites.
GHSL built surfaces: Pesaresi and Politis (2023), European Commission, Joint Research Centre, GHS-BUILT-S R2023A.
The study aggregated and rescaled the GHSL data; these derived values carry attribution under CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/
https://human-settlement.emergency.copernicus.eu/ghs_buS2023.php
https://www.usgs.gov/landsat-missions/landsat-collection-2-level-2-science-products
Processing and research: Abdulrahman Alaklabi, Riyadh — A Decade of Transformation.
https://aalaklabi.com/riyadh/
"""


def image_files(local):
    with (ROOT / "data/landsat-composites.csv").open(encoding="utf-8", newline="") as file:
        index = list(csv.DictReader(file))
    if sorted(item["study_year"] for item in index) != ["2016", "2020", "2023", "2026"]:
        raise ValueError("Composite index is missing a year, or contains a duplicate")
    for item in index:
        name = item["file"]
        match = IMAGE_PATTERN.fullmatch(name)
        if not match or match.group(1) != item["study_year"] or item["url"] != IMAGE_BASE + name:
            raise ValueError(f"Unexpected composite location: {name}")
        if local:
            content = (local / PurePosixPath(name).name).read_bytes()
        else:
            request = Request(item["url"], headers={"User-Agent": "curl/8.13.0"})
            with urlopen(request, timeout=30) as response:
                content = response.read(5_000_001)
        if hashlib.sha256(content).hexdigest() != item["sha256"]:
            raise ValueError(f"Unexpected content for {name}")
        yield name, content


def build(output, local):
    files = [(f"data/{name}", (ROOT / "data" / name).read_bytes()) for name in TABLES]
    files.extend([("ATTRIBUTION.txt", ATTRIBUTION.encode("utf-8")), ("DATA.md", (ROOT / "DATA.md").read_bytes())])
    files.extend(image_files(local))
    output.mkdir(parents=True, exist_ok=True)
    destination = output / f"riyadh-open-data-{VERSION}.zip"
    with ZipFile(destination, "w") as archive:
        for name, content in sorted(files):
            entry = ZipInfo(name, (2026, 12, 2, 0, 0, 0))
            method = ZIP_STORED if name.endswith(".webp") else ZIP_DEFLATED
            archive.writestr(entry, content, compress_type=method)
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    (output / "SHA256SUMS.txt").write_bytes(f"{digest}  {destination.name}\n".encode("utf-8"))
    print(f"{destination.name}: {len(files)} files, SHA-256 {digest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("release"))
    parser.add_argument("--images", type=Path, help="Offline folder with verified WebP files")
    args = parser.parse_args()
    build(args.output, args.images)
