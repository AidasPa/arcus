# Scenery prompts

Start in the airport folder. If your agent cannot discover skills in another folder, include this line with your request.

> Read ../arcus/AGENTS.md and open the skill file it links for my task. Keep the work in this airport project.

Use one prompt at a time or combine the parts you need. Replace the subjects and dates with yours.

## Research an existing building

> Use $arcus-references for the terminal as it stood in 2025. Check my photos and project notes first. Ask me about missing airside views. Search for independent photos of the rear and both returns, including older names for the building. Show which source supports each face and what we can use it for.

## Start the survey

> Use $arcus-survey to align the orthophoto, footprints and height data. Show the overlay at both ends of the runway and at a building corner. Report any disagreement in metres before moving the scene.

## Match the architecture

> Use $arcus-architecture to check the hangar against the roof survey and oblique photos. Match the stepped roof, door bays and office projection first. Show a clay render beside the closest reference and flag anything we still cannot see.

## Fix a paved junction

> Use $arcus-ground on the repair between the apron and taxiway. Keep the surveyed colours, stains and paving direction. Restore sharp aggregate, distinguish the construction joint from sealed cracks, and check the paint against the source. Show the same junction up close and from the cockpit.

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

## Check night lighting

> Compare the same approach by day and at dusk. Count the physical light housings, native lights and custom emitters separately. Find the source of the doubled lights and show whether the corrected array stays visible from a distance.

## Prepare a shareable build

> Find the newest successfully compiled package for this project. Check its version, texture coverage, manifest and layout. Give me a Community ZIP of that build and its checksum. Tell me if the editable source is newer. Leave the running simulator alone.
