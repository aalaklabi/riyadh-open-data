# Riyadh Open Data

**Riyadh · A Decade of Transformation · 2016–2026**

Companion to the interactive study of population, urban growth, transport, property, payments, and projects across Riyadh. This release includes verified building-surface estimates and Landsat acquisition metadata. The wider study’s source and table inventories point to the published originals.

[Interactive experience](https://aalaklabi.com/riyadh/) · [English case study](https://aalaklabi.com/en/work/riyadh/) · [Methods and sources](https://aalaklabi.com/riyadh/methodology/)

![Published Riyadh interactive dashboard](assets/dashboard.webp)

## Data releases

| File | Coverage and classification | Redistribution basis |
| --- | --- | --- |
| [Built surfaces](data/ghsl-built-surface.csv) | 15 rows, 2015, 2020 and 2025, fixed Riyadh research mask. Aggregated building-surface estimates and projections. | European Commission, Joint Research Centre GHSL R2023A, CC BY 4.0. This study aggregated and rescaled the source. |
| [Landsat acquisitions](data/landsat-acquisitions.csv) | Published scene IDs in four cohorts: 2016, 2020, 2023 and 2026. These are observed image acquisitions. The valid-pixel fraction belongs to the composite. | USGS Landsat public domain. Access via Microsoft Planetary Computer. |
| [Table inventory](data/release-inventory.csv) | Keys, row counts, field names, source IDs and published URLs for the full dashboard. | Reference metadata. Follow the source-specific terms before reuse. |
| [Source register](data/source-register.csv) | 75 sources with publisher, geography, reporting period, licence evidence and a publication decision. | Citation index. Underlying source files retain their own terms. |

[Data dictionary, methods and limitations](DATA.md)

## Reproduce the released tables

With Python 3.10+, run:

~~~sh
python build.py --fetch
python build.py --check
~~~

The first command loads the study’s published, hash-verified snapshots and regenerates the CSVs. The second checks the checked-in data against the same source snapshots. To work offline, pass a folder containing the four published JSON inputs with **--input**. The program emits only columns used in this release. For the underlying GHSL rasters and Landsat observations, follow the data dictionary’s original source links.
