# Riyadh Open Data

Trace Riyadh’s urban growth with downloadable satellite imagery and building-footprint data.

![Published Riyadh dashboard with satellite imagery and urban growth indicators](assets/dashboard.webp)

**Riyadh · A Decade of Transformation · 2016–2026**

[Interactive experience](https://aalaklabi.com/riyadh/) · [English case study](https://aalaklabi.com/en/work/riyadh/) · [Methods and sources](https://aalaklabi.com/riyadh/methodology/)

**Data preview · Building footprint in the fixed Riyadh study area**

| Year | Footprint (km²) | GHSL value type |
| --- | ---: | --- |
| 2015 | 304.55 | Estimate |
| 2020 | 419.54 | Estimate |
| 2025 | 434.50 | Projection |

[Source CSV](data/ghsl-built-surface.csv). The study also tracks population, transport, property, payments, and projects. Follow the dataset inventory for coverage and reuse terms.

## Download the data

[Download Riyadh Open Data v2026.12.1](https://github.com/aalaklabi/riyadh-open-data/releases/download/v2026.12.1/riyadh-open-data-v2026.12.1.zip) · [SHA-256 checksums](https://github.com/aalaklabi/riyadh-open-data/releases/download/v2026.12.1/SHA256SUMS.txt) · [Release notes](https://github.com/aalaklabi/riyadh-open-data/releases/tag/v2026.12.1)

The ZIP contains the four original published true-colour WebP composites, five CSV tables and the data dictionary. Extract it and start with the composite index if you are comparing imagery. For GIS analysis, retrieve the georeferenced original scene bands using the acquisition identifiers.

## Dataset availability

| File | Coverage and classification | Redistribution basis |
| --- | --- | --- |
| [Built surfaces](data/ghsl-built-surface.csv) | 15 rows, 2015, 2020 and 2025, fixed Riyadh research mask. Aggregated building-surface estimates and projections. | European Commission, Joint Research Centre GHSL R2023A, CC BY 4.0. This study aggregated and rescaled the source. |
| [Landsat acquisitions](data/landsat-acquisitions.csv) | Published scene IDs in four cohorts: 2016, 2020, 2023 and 2026. These are observed image acquisitions. The valid-pixel fraction belongs to the composite. | USGS Landsat public domain. Access via Microsoft Planetary Computer. |
| [Landsat composite index](data/landsat-composites.csv) and ZIP imagery | Four downloadable processed true-colour composites, 2016, 2020, 2023 and 2026. Each includes the source URL, image dimensions, valid-pixel coverage and checksum. | Derived from USGS Landsat Collection 2 Level-2 public-domain imagery. |
| [Table inventory](data/release-inventory.csv) | Keys, row counts, field names, source IDs and published URLs for the full dashboard. | Reference metadata. Follow the source-specific terms before reuse. |
| [Source register](data/source-register.csv) | 75 sources with publisher, geography, reporting period, licence evidence and a publication decision. | Citation index. Underlying source files retain their own terms. |
| Population, property, POS, transport and project data | Reference-only in this repository. Use the source register or published table URLs for the applicable geography, periods, and evidence classes. | Distribution is source-specific. A public project page or source URL does not grant republication rights. |

[Data dictionary, methods and limitations](DATA.md)

## Reproduce the released tables

With Python 3.10+, run:

~~~sh
python build.py --fetch
python build.py --check
~~~

The first command loads the study’s published, hash-verified snapshots and regenerates the CSVs. The second checks the checked-in data against the same source snapshots. To work offline, pass a folder containing the four published JSON inputs with **--input**. The program emits only columns used in this release. For the underlying GHSL rasters and Landsat observations, follow the data dictionary’s original source links.

To rebuild the downloadable ZIP from the versioned CSVs and the original public composites, run **python package_release.py**. The script verifies the imagery against the published SHA-256 digests and produces the ZIP and checksum file in a directory that you specify.
