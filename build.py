"""Rebuild the licensed Riyadh extracts and metadata registers."""

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from urllib.request import Request, urlopen

BASE = "https://aalaklabi.com/riyadh/data/"
OUTPUT = Path(__file__).resolve().parent / "data"
SNAPSHOTS = {
    "riyadh-ghsl.json": ("analytics/ghsl.json", "96bf6b5bc759ed073c7c6af975bd176f5ec8f4eee08abbf3f4ddcd78a19b85d6"),
    "riyadh-landsat.json": ("landsat.json", "52ae4dbdfb086cc8c9613ac6288923eb358d901f63b1c95f5a3fc5aa8626756b"),
    "riyadh-sources.json": ("analytics/sources.json", "259818d059e8006f3a8e041c65cf69a569bc72b3272876b930b60ff492909548"),
    "riyadh-manifest.json": ("manifest.json", "015911aefa87156bf800c9af840e4dafe5d37e69b4c1873b4c5018d8a58a7ded"),
}


def snapshot(name, folder):
    source, digest = SNAPSHOTS[name]
    if folder:
        data = (folder / name).read_bytes()
    else:
        request = Request(BASE + source, headers={"User-Agent": "curl/8.13.0", "Accept": "application/json"})
        with urlopen(request, timeout=20) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"{source} differs from the 2 December 2026 release snapshot")
    return json.loads(data)


def csv_content(fields, rows):
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def build(folder):
    ghsl = snapshot("riyadh-ghsl.json", folder)
    landsat = snapshot("riyadh-landsat.json", folder)
    sources = snapshot("riyadh-sources.json", folder)
    manifest = snapshot("riyadh-manifest.json", folder)
    if len(ghsl) != 15 or len(sources) != 75:
        raise ValueError("Unexpected scope for the published Riyadh release")
    ghsl_fields = tuple(ghsl[0])
    if {row["epoch"] for row in ghsl} != {2015, 2020, 2025}:
        raise ValueError("Unexpected GHSL epochs")
    if len({(r["epoch"], r["sector"]) for r in ghsl}) != len(ghsl):
        raise ValueError("Duplicate GHSL epoch and sector")
    imagery = []
    composites = []
    for row in landsat["records"]:
        if not 0 <= row["valid_fraction"] <= 1 or row["source_id"] not in sources:
            raise ValueError(f"Invalid Landsat scope {row['year']}")
        acquisitions = row["acquisitions"]
        dates = sorted(scene["acquired_at"] for scene in acquisitions)
        width, height = row["dimensions"]
        composites.append(dict(
            study_year=row["year"], geographic_scope=row["geographic_scope"],
            imagery_class="Processed true-colour composite", source_observation_class="Actual",
            width_px=width, height_px=height, source_grid_crs=landsat["crs"],
            source_grid_resolution_m=landsat["resolution_m"],
            composite_valid_fraction=row["valid_fraction"], collection_start_utc=dates[0],
            collection_end_utc=dates[-1], scene_count=len(acquisitions),
            source_id=row["source_id"], url=BASE + row["asset"],
            sha256=row["sha256"], file=row["asset"],
        ))
        for scene in acquisitions:
            imagery.append(dict(
                year=row["year"], scene_id=scene["scene_id"],
                acquired_at_utc=scene["acquired_at"], sensor=scene["sensor"],
                geo_scope=row["geographic_scope"], composite_valid_fraction=row["valid_fraction"],
                source_id=row["source_id"], composite_url=BASE + row["asset"],
            ))
    if {r["year"] for r in imagery} != {2016, 2020, 2023, 2026}:
        raise ValueError("Unexpected Landsat acquisition cohorts")
    registers = []
    for source_id, item in sorted(sources.items()):
        if source_id.startswith("GHS"):
            decision = "Derived GHSL footprint release, CC BY 4.0 with JRC attribution"
        elif source_id in {r["source_id"] for r in imagery}:
            decision = "Landsat scene metadata and processed WebP released; public-domain USGS source with credit"
        else:
            decision = "Citation and retrieval only. Source-level republication not established here."
        registers.append(dict(source_id=source_id, title=item["dataset_name"], publisher=item["publisher"],
                              url=item["source_url"], published=item.get("publication_date"),
                              coverage_start=item.get("coverage_start"), coverage_end=item.get("coverage_end"),
                              geography=item.get("geographic_scope"), source_terms=item.get("license"),
                              decision=decision))
    tables = []
    for label, item in sorted(manifest["tables"].items()):
        tables.append(dict(table=label, rows=item["rows"], grain=item["grain"],
                           key=" | ".join(item["key"]), fields=" | ".join(item["fields"]),
                           source_ids=" | ".join(item.get("sourceIds", [])), url=BASE+item["path"]))
    return {
        "ghsl-built-surface.csv": csv_content(ghsl_fields, ghsl),
        "landsat-acquisitions.csv": csv_content(tuple(imagery[0]), imagery),
        "landsat-composites.csv": csv_content(tuple(composites[0]), composites),
        "source-register.csv": csv_content(tuple(registers[0]), registers),
        "release-inventory.csv": csv_content(tuple(tables[0]), tables),
    }


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--input", type=Path, help="Folder with the four published snapshot JSON files")
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--fetch", action="store_true", help="Regenerate CSVs using HTTPS or --input")
    mode.add_argument("--check", action="store_true", help="Compare CSVs with independently rebuilt contents")
    args = cli.parse_args()
    outputs = build(args.input)
    OUTPUT.mkdir(exist_ok=True)
    for filename, expected in outputs.items():
        target = OUTPUT / filename
        if args.check:
            if target.read_bytes() != expected.encode("utf-8"):
                raise SystemExit(f"Reproduction mismatch for {target}")
        else:
            target.write_bytes(expected.encode("utf-8"))
        print(f"{filename}: {sum(1 for _ in csv.reader(io.StringIO(expected)))-1} rows")
