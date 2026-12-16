# Scenery production

Use the developer's scope and requested deliverable. For “model the buildings”, cover the building stock in scope and the interfaces needed to place it. For “build the airport”, include the land, structures, operating areas, equipment, surroundings, lighting and delivery. A sample can settle an artistic decision. Continue across the requested extent once it works.

## Establish what belongs

For a new airport use the [first scene workflow](first-scene.md) to turn the area of interest into measured guides and editable geometry. Use the existing scene and survey where available.

Read the project's latest accepted scene, evidence index, target date and export record. Confirm the active paths because a newer source can coexist with an older installed package. Build on the existing inventory. When starting from scratch, give features and areas stable names that carry through the survey, scene and export.

Use an overhead coverage map and an exception list. Mark each feature as observed, inferred, unknown or confirmed absent. Track what is modeled, exported and seen in the simulator separately. An area with no photographs remains a gap. Ask for missing references that would resolve a decision while continuing the rest of the scope.

| Work | What to reconcile against the evidence | Review |
| --- | --- | --- |
| Base and terrain | Orthophoto, relief, drainage, slopes, ditches, raised foundations, water edges and off-airport landmarks | Distant controls, ground sections, shoreline and grade at connections |
| [Architecture](modeling.md) | Terminal, tower, hangars, offices, service and fuel buildings, shelters and annexes | Roof residuals, elevation coverage, doors and access on both sides |
| [Ground](paving.md) | Runways, intersections, shoulders, taxiways, helipads, stands, parking, roads and tracks | Edges, markings, repairs, material direction, weathering and close surface detail |
| [Airside](../.agents/skills/arcus-airside/SKILL.md) | Both runway ends, every taxi route, apron services, signs, fixtures, weather and navigation equipment | Locations, direction, support height, empty areas and visibility on approach |
| [Site](../.agents/skills/arcus-site/SKILL.md) | Perimeter, entrances, gates, fences, signs, access roads, curbs, paths, vehicles, planting, grass and site-specific features such as docks | Walk the routes in both directions and check the transitions between surfaces |
| [Lighting](../.agents/skills/arcus-lighting/SKILL.md) | Every building face, soffit, pole head, airfield array and illuminated sign | Fixture-to-emitter offsets, aim, spill and duplicates by day and night |
| [Simulator](../.agents/skills/arcus-msfs/SKILL.md) | Active placements, ground layers, native airport data, stock objects, exclusion masks and custom assets | Check actual mounted files, routing, starts, stand access, distant visibility and night views |

## Divide and integrate

For parallel work, share a read-only scene revision, survey transform, terrain convention, evidence IDs, asset names and saved cameras. Split by area or discipline according to the request. Give each writer separate collections and output paths. A single agent can use the same arrangement without delegation.

- Architecture supplies entrance positions, sill elevations and lamp attachment points. Ground supplies pavement outlines and local grades. Equipment supplies placement IDs and fixture variants. Lighting resolves those exact IDs against the integrated scene.
- Merge into a fresh copy. Check scale and orientation against an asymmetric landmark. Compare planned features with actual collections and exported IDs. Inspect contacts at doors, raised pads, ramps, poles and grass edges. Trace unresolved gaps back to the responsible layer.
- When geometry changes, regenerate the affected placements, light attachments, exclusion masks, UV pages and dependent exports. Record revision-specific paths. Preserve artist overrides and keep working imagery separate from deliverables.

## Performance and delivery

1. **Start with the files.** Compare the two builds’ mesh and LOD counts, material slots, texture dimensions, duplicate assets, shadow casters and installed bytes. Reuse existing profiler captures if available. These counts identify candidates for improvement. They cannot establish a frame rate.
2. **Use stationary views for requested live profiling.** Leave the aircraft controls alone. Use saved cameras looking at the changed area, with matching weather, time, settings and resolution. Let streaming settle and compare equal sampling windows on the same machine. Record available CPU and GPU timings and texture memory. Skip live profiling for ordinary asset work.
3. **Optimize the expensive part.** For dense meshes, instance repeats, simplify hidden geometry and preserve silhouettes across LODs. For material cost, share measured tiles, reuse trims and atlas compatible unique art with mip padding. For memory, identify duplicated maps and reduce low-value pages first. For night cost, isolate overlapping light ranges and shadow casters. Preserve the geometry, light origins and texture quality needed at the intended viewing distance.
4. **Recheck the compiled result.** Check near and distant saved views for disappearing buildings or windsocks, shifting emitters, unreadable signs, fence transparency, shimmering paint and ground tiling. Pair any available measurements with their views. A smaller ZIP alone says little about performance.
5. **Verify the requested handoff.** Use the [delivery skill](../.agents/skills/arcus-delivery/SKILL.md) to distinguish editable source, compiled package and Community ZIP. Check package identity, referenced textures, mip levels and exclusions. For a running project use [hot reload](../.agents/skills/arcus-msfs/SKILL.md) and confirm the mounted revision. Keep the last working build available.

Report the requested scope, completed coverage, exceptions and file paths. Keep quick diagnostic shots separate from the full named review set. For a visual revision return the relevant comparison and preserve the project's established framing.
