# Scenery prompts

For a new airport, start in the folder containing Arcus and use the [first session prompt](../README.md#getting-started) to create the scenery folder. For an existing project, start in the airport folder. If your agent cannot discover skills in another folder, include this line with your request.

> Read ../arcus/AGENTS.md and open the skill file it links for my task. Keep the work in this airport project.

Set the project, area, disciplines and output in your own words. Replace the examples below with your scope. Combine them, run them in separate sessions or ask the harness to divide the work.

## Set up the environment

> Use $arcus-setup to prepare this machine for scenery production. Detect existing tools, install missing dependencies, connect Blender LTS, the exporter and the target MSFS SDK, and run a small export and build check. Use the existing Windows build host if available. Tell me which steps you actually verified.

## From imagery to Blender

> Use $arcus-scene to build the airport in Blender from our survey and photos. Check what we already have and ask for missing views that affect the design. Join and tile the aerials, show me the alignment against known landmarks, then use terrain and roof measurements to develop the buildings. Keep the editable scene and give me matching ground-level and overhead views. Flag any estimated heights.

> Run the [offline example](first-scene.md#try-the-workflow-offline) in a separate sample folder. Show me how the tile edges line up and how the block becomes a hangar. Leave my airport files alone.

> Check the SDK export against our material list. Find models that lost UVs or image bindings, including models with some textured parts and a flat main surface. Tell me where the first mismatch occurs before rebuilding.

## Airport production

> Read the [production guide](production.md). Build the airport for the date of the project survey. Inventory the field and its surroundings from our evidence. Divide the work by discipline, keep a coverage map and integrate the results into an editable scene. Deliver the requested simulator build with day and night comparisons, an asset cost summary and outstanding gaps.

## Reference research

> Use $arcus-references to research the airport. Start with my survey, plans and photos. Ask for useful missing views. Use the [computer-use workflow](imagery.md#computer-use-with-google-maps-and-google-earth) for Google Maps, Street View and Google Earth coverage. Ask whether I have a restricted key for a live [3D reference viewer](imagery.md#live-3d-reference) or a licensed model we can import. Check the public approaches, perimeter and earlier capture dates. Find independent dated sources for the roofs, airside elevations and ground equipment. Distinguish links for review from material we can model and texture from.

## Survey and building heights

> Use $arcus-survey to align the imagery, footprints, LiDAR and terrain. Report residuals across the field. Check each structure’s ground, floor, eave and ridge levels in the same datum. Map roof differences and missing samples by building. Show sections where slopes, annexes or raised slabs make the fit uncertain.

## Architectural modeling

> Use $arcus-architecture to model the buildings across the agreed area. Check every footprint and roof section against the survey. Compare the blockout with independent photos, then finish openings, cladding, glazing, roof equipment, signs and entrances. Save editable collections, matched views and a list of elevations that still lack evidence.

## Ground polygons and markings

> Use $arcus-ground for the paved areas in scope. Research airport-specific JetPhotos images and timestamped taxi, rollout and apron footage first. Match each surface to its real close-up appearance at 1:1 scale. Keep cleaned survey colours and wear. Build directionally mapped pavement, physical transitions and independently editable markings. Check intersections, parking, helipads, tie-downs, shoulders and surface edges. Show the same areas overhead, at taxi height and close up.

## Airside equipment

See the [placement and coverage workflow](../.agents/skills/arcus-airside/SKILL.md) for checks by equipment family.

> Use $arcus-airside to reconcile the field with the diagrams and dated references. Verify the exact approach lighting and visual slope aids for each runway end from dated publications and images. Cover taxiway and runway lights, approach systems, PAPIs, windsocks, VORs and other navigation aids, weather equipment, markers, signs, stands and fuel areas. Match each confirmed installation to the scene and exported placements. Check both runway directions, outlying equipment, facing, grade and distant visibility. Return the missing and duplicate IDs.

## Night lighting

See the [lighting workflow](../.agents/skills/arcus-lighting/SKILL.md) for attachment points, export transforms and emitter checks.

> Use $arcus-lighting across the project. Check every wall light, canopy fixture, pole head, apron flood and airfield system. Compare each exported light position and aim against its own lens. Correct displaced sources, check for duplicate native systems and compare the same cameras in daylight and darkness. Show before and after views and unresolved IDs.

## Performance

> Use $arcus-delivery to compare both builds offline. Rank heavy meshes, duplicate textures, material batches and light counts. Optimize the largest contributors, preserve silhouettes and lamp positions, then show the asset and size changes. Use any profiler captures I supplied. Leave the aircraft parked.

## Finish a material or sign

> Use $arcus-materials to finish the gate sign from the approved photo. Model the panel and mounting hardware. Bake the lettering and symbol into a face texture. Give me the editable artwork, the texture and a view from the driveway.

## Walk the site

> Use $arcus-site to follow the path from the driveway to the apron. Compare the fence, gate, curb cuts, paths, grass and parking stands to the photos. Fix broken connections and show anything still uncertain on an overhead view.

## Review a change

> Use $arcus-review to rerender every approved camera with the same framing and light. Keep my screenshots as issue references. Compare against the last accepted revision and deliver full-size copies under 5 mb each in a separate folder.

## Check the simulator build

> Use $arcus-delivery to find out why the fence and pavement look different in the simulator. Trace each from the saved scene through the exported materials and compiled package. Report the first mismatch, what you fixed and which checks actually ran in the simulator.

## Remove unwanted trees

> Use $arcus-exclusions around the VOR clearing. Identify which trees come from the sim and which are ours. Check the strip between the fields and preserve our hedges and grass. Show the exclusion outline and verify one point inside and one outside after the reload.

## Hot reload one change

> Use $arcus-msfs on the running simulator. Check which project and package are mounted. Apply the updated placement file for the east hangar. Watch the current build log, then compare the doorway from the same spot. Leave the rest of the flight alone. If the old doorway persists, tell me which file the active project loaded.

## Split a feature between agents

> Use the same saved revision for both agents. Have one match the terminal entrance to the street photos and another trace the curb and sidewalk from the survey. Share the entrance endpoints and elevation. Save separate collections. Bring them together in one scene copy and show me the threshold in profile.

## Resume in another session

> Pick up the previous apron handoff. Check the revision and named views it refers to. Keep the accepted repair shape and change only the tar finish. Compare the original and revised views. Leave the scene path, material name and any unresolved seam in the project notes.

## Prepare a shareable build

> Find the newest successfully compiled package for this project. Check its version, texture coverage, manifest and layout. Give me a Community ZIP of that build and its checksum. Tell me if the editable source is newer. Leave the running simulator alone.
