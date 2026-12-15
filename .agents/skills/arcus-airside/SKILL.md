---
name: arcus-airside
description: Inventory, model and place airport equipment, VORs, windsocks, PAPIs, approach systems, taxiway lights, runway fixtures, signs and apron objects. Use for field coverage, missing assets or wrong orientation.
---

## Establish coverage

Use the developer’s area, asset classes and target date. For an airport-wide request cover both directions of each runway, every taxi route, stands, service areas, helipads and associated sites outside the fence. Include the far ends of approach arrays and outlying clearings. For an equipment pass, cover the requested equipment across the project. Use the [survey frame](../arcus-survey/SKILL.md) and [reference workflow](../arcus-references/SKILL.md).

Compare dated airport diagrams and project records with permitted aerial views, height data and close photographs. Use diagrams to identify systems and ends. Resolve individual placements from scaled evidence. Record gaps in a run, removals and exceptions. Do not populate an airport from a generic equipment list.

Keep a row per placement or a run with explicit members. Record ID, system, source, local position, grade, facing, variant, parent, model, native simulator counterpart and confidence. Distinguish confirmed absence from an unobserved location. A total count cannot detect a duplicate at one end and a missing fixture at the other.

## Identify the system at each runway end

1. Look up the airport in the national aviation authority's publication for the target date. Where available, read the AIP aerodrome entry [AD 2.14 and 2.15](https://www.icao.int/airnavigation/information-management/Documents/Specimen%20AIP.pdf#page=190) or the local equivalent. Check airport lighting plans, approach charts and dated construction notices. Record the actual publication, effective date and page. The specimen explains the fields only.
2. Make a row for each end. Include runway ID at that date, threshold location and displacement, exact published approach system designation, extent, bars, flashers, threshold and end lighting, and separate visual slope aid type, side, count and angle where documented. Preserve the original designations. Never mirror the other end or infer an installation from runway category or a simulator default.
3. Cross-check [airport photos and timecoded approach footage](../../../docs/imagery.md#airport-photography-and-video) from daylight and darkness against plans. Verify housings, array limits, gaps and supports individually. Resolve conflicts by effective date, runway renumbering and construction history. Keep unresolved details explicit. For other objects, use the same process to identify the local equipment variant and distinguish active, removed and obscured installations.
4. Map confirmed systems to the correct primary or secondary end in the [MSFS runway properties](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/scenery-editor/objects/runway-objects/). Document any approximation. Compare native lights and custom fixtures from saved approach and reverse views. Check alignment, duplicates and changes to displaced thresholds after export.

## Model each confirmed family

| Family | Build and verify |
| --- | --- |
| Taxiways | Distinguish elevated and inset fixtures, edge and centreline runs, hold lights, stop bars and guard lights where present. Match cover, fasteners, lens, stem and turf clearance to close views. Check curves, intersections and exceptions to spacing from both taxi directions. |
| Runways | Separate edge, threshold, end, centreline and touchdown fixtures. Keep runway designator, physical end, displaced threshold and signed lateral offset explicit. Check lens direction from each approach. Retain native starts, displacement, routing and parking independently of custom paint. |
| PAPIs and approach lights | Inventory each runway end independently. Match observed side, box count, row, individual pads and support heights. Follow flashers and approach structures beyond pavement over changing terrain. Reconcile native systems with custom housings before adding lights. Check for duplicate arrays from each approach. |
| Windsocks and weather equipment | Locate every primary and secondary sock, mast, ring, pad, obstruction light and weather enclosure supported by evidence. Anchor mast feet to grade. Check the pivot, wind response if animated, near and distant silhouettes and duplicate native windsocks. |
| VORs and other navigation aids | Check the actual facility type and footprint. Fit the platform, central structure, antenna array, equipment shelters, access and fence where present. Verify terrain and clearing boundaries. Keep the visual model separate from navigation data. Include confirmed localizer, glide slope, DME and other installations in the inventory. |
| Signs and markers | Match each face to its intended viewer. Check holding positions, location and direction signs, runway distance or midpoint markers and apron identification. Bake verified graphics using [materials](../arcus-materials/SKILL.md). Check the reverse, legibility and illumination. |
| Aprons, fuel and service areas | Reconcile stand markings with tie-downs, wheel stops, service cabinets, fuel pumps, hoses, bollards, floodlights, ground vehicles and helipad fixtures. Compare occupied and empty references to distinguish transient clutter from installed equipment. |

## Place and reconcile

1. Give each reusable model a local ground anchor and a visible forward axis. Instance the correct variant per surveyed position. Measure support height from the local pad. Use explicit anchors on every luminous face for [lighting](../arcus-lighting/SKILL.md).
2. For repeated runs, project placements onto the agreed centreline. Sort by distance along it, compare the signed side and flag isolated gaps, reversed heads and overlapping entries. Inspect exceptions against the source before filling gaps.
3. Overlay planned, modeled and exported placements by ID. Inspect grade in profile and check approach, taxi, reverse and stand views. For stock duplicates identify the actual layer using [exclusions](../arcus-exclusions/SKILL.md). Test distant visibility and native behaviour in [MSFS](../arcus-msfs/SKILL.md).

Return coverage by family and area, missing or uncertain IDs, and views supporting the result. Distinguish geometry, visible light and simulator behaviour in the report.
