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
