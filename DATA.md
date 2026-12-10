# Riyadh data dictionary

The dashboard snapshot lists **2 December 2026** as its reporting date. Its primary framing is 2016–2026. Date meanings differ by series.

## Built surfaces

| Field | Meaning |
| --- | --- |
| source_id | One or more source-register IDs joined by a pipe |
| epoch | GHSL reference year, including the 2015 pre-period comparison |
| sector | Total or one of the four directional sectors of the fixed research mask |
| geo_scope | Fixed research mask around Riyadh, distinct from municipal and administrative boundaries |
| value_type | Estimated or Projected. The 2025 GHSL epoch is a projection. |
| measure, built_surface_km2 | Summed estimated building footprint converted from m² to km² |

The study clips the relevant GHSL tiles to one fixed study mask and sums building-surface values within its sectors. Building footprint, municipal built-up area, and urban population are separate concepts. Overlapping series must not be added together. Credit **Pesaresi and Politis (2023), European Commission JRC, GHS-BUILT-S R2023A**. The derived values carry attribution under CC BY 4.0. [Product and DOI](https://human-settlement.emergency.copernicus.eu/ghs_buS2023.php) · [JRC reuse terms](https://human-settlement.emergency.copernicus.eu/faq.php)

## Landsat acquisitions

| Field | Meaning |
| --- | --- |
| year | Study comparison year |
| scene_id | USGS scene identifier |
| acquired_at_utc, sensor | Actual acquisition timestamp and sensor |
| geo_scope | Fixed Riyadh image frame |
| composite_valid_fraction | Fraction of valid pixels in the year’s composite, on a 0–1 scale |
| source_id | Citation key joining to the public catalogue |
| composite_url | URL of the study’s public processed preview |

The published comparison uses masked, co-registered 30 m true-colour composites in EPSG:32638. Supplementary dates can fill gaps. Sensor or seasonal differences and mask coverage affect comparability. The release contains scene identifiers and descriptive metadata. Credit **USGS Landsat** and the **Microsoft Planetary Computer** catalogue used for access. [USGS Landsat Collection 2](https://www.usgs.gov/landsat-missions/landsat-collection-2) · [Catalogue](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2)

## Inventory and data quality

The full dashboard inventory preserves each table’s grain, row count, keys, field names, and source joins. The source register includes the original publisher, geographic scope, published date and available coverage interval. A blank date is unknown. The published project distinguishes reported/actual, estimated, projected, derived, missing, partial and conflicting values. No values have been interpolated or reconstructed for this release. A zero in an upstream series remains distinct from missing coverage.

Population, rent, sale prices, Ministry of Justice transactions, point-of-sale series, metro and project registers have different geographic and reporting definitions. Their values stay at the official publisher or published dashboard until source-specific redistribution rights are established. The reference index records a decision for every source and does not grant rights to those underlying data.
