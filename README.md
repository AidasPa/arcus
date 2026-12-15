[![blender render of the control tower and terminal entrance at pitt meadows regional airport](docs/images/cypk-terminal.jpg)](https://www.fsdeveloper.com/forum/threads/experiment-cypk-pitt-meadows-regional-airport.461356/)

[pitt meadows regional airport (cypk) · follow the scenery experiment on fsdeveloper](https://www.fsdeveloper.com/forum/threads/experiment-cypk-pitt-meadows-regional-airport.461356/)

## why arcus

arcus is a collection of skills, prompts and tools for building flight simulator scenery with agents. it grew out of the pitt meadows airport experiment. the same survey that sets the height of a hangar also tells you where its doors should meet the apron. arcus helps agents carry those decisions from the first blender model through to the scenery you fly in msfs.

you choose the scope. build an entire airport, split the work by area, or give a session a discipline like architecture, pavement or lighting across the whole field.

## getting started

keep arcus beside your airport project. open the airport in your agent harness and give it access to both folders. the harness runs the agent and connects it to your browser, files, blender or simulator. arcus gives it the scenery instructions to use with those tools.

if your harness discovers skills, you can call them by name, like `$arcus-architecture` or `$arcus-lighting`. otherwise, start with the [file-based prompt](docs/prompts.md). the [python helpers](docs/toolbox.md) are optional.

## scenery workflows

**research and survey** — choose the date you want to represent. gather your own photos, plans, aerial imagery and height data. use [google maps street view and google earth](docs/imagery.md#computer-use-with-google-maps-and-google-earth) to explore coverage and find missing angles. for a closer look, ask the agent to set up a [live 3d view](docs/imagery.md#live-3d-reference) or import a licensed area model into blender. align the survey in local metres and check it against landmarks across the field.

**architectural modeling** — inventory the buildings and block out their footprints, roof levels and setbacks in blender. [check heights](docs/modeling.md#verify-building-heights) against local ground and measured roof points. match the silhouettes to photos, then build the openings, stairs, glazing, cladding, entrances and rooftop equipment. check the airside and landside elevations separately.

**ground polygons and markings** — [research the pavement](docs/paving.md#match-the-real-surface-up-close) in jetphotos images and airport videos. match the stone, paint wear and repairs at 1:1 scale up close. trace the runways, taxiways, aprons, helipads, repairs and roads. [preserve the survey colours](docs/paving.md), add real-scale aggregate and place joints where materials meet. trace markings, wear, rubber, oil and sealant as editable layers.

**airside equipment** — identify the actual approach lighting system and slope indicators for each runway end from dated publications and photos. [map and model the fixtures](docs/prompts.md#airside-equipment) along every route in scope. include taxiway and runway lights, papis, approach lights, signs, markers, windsocks, vors, weather stations, tie-downs, fuel facilities and ground equipment where present. check placement, facing and visibility from both directions.

**materials and site detail** — [build textures](docs/materials.md) at real scale. model the depth of a sign and bake its printed face. connect fences, gates, paths, curbs, parking, drainage, terrain, vegetation and shoreline features to the buildings and pavement.

**night lighting** — [attach each emitter to its lamp](docs/prompts.md#night-lighting). check wall fixtures, canopy lights and every head on each pole against the exported model. compare day and night views in msfs for misplaced lights, duplicate sources and light leaking through walls.

**msfs integration** — export the models, materials and placements. check [vegetation and stock scenery exclusions](docs/prompts.md#remove-unwanted-trees), parking, starts and taxi routes. [hot reload the package](docs/prompts.md#hot-reload-one-change) and confirm which revision is visible in the sim.

**optimization and delivery** — [compare builds offline](docs/production.md#performance-and-delivery). look for duplicate textures, expensive meshes and overlapping lights. check the compiled package and compare near and distant views before sharing a community build.

## the iteration loop

1. agree on the area, target date and what you want back. save the starting scene and useful camera angles.
2. build from the available evidence. keep track of what was measured, what was estimated and which areas still need references.
3. compare the result against the survey and photos. inspect the exported model and the same views in the sim when those are part of the job.
4. fix the first place the result diverges. repeat the comparison, keep the better revision and record what still needs work.

## prompting

give the agent the scope, what it may change, what you want to keep and how you want to review the result.

> read the agent instructions in the arcus folder. build the airport for the year covered by my survey. check my references first and ask about missing views. divide the work across architecture, pavement, equipment and lighting. keep a shared coverage map and show me what is built, what is estimated and what is missing.

> focus this session on modeling all buildings. verify roof and eave heights against the lidar, compare each elevation with dated photos and deliver an editable blender scene with matched views. leave the pavement unchanged.

> audit night lighting across the current build. compare every exported emitter with its fixture, fix the misplaced ones and show the same views by day and at night.

use the [prompt library](docs/prompts.md) for more starting points. the [production guide](docs/production.md) covers how to divide work between sessions and bring it back together. the [cypk field notes](docs/pilot-lessons.md) cover problems we ran into along the way.

## recommended environment

run `$arcus-setup` or use the [setup prompt](docs/prompts.md#set-up-the-environment). the agent checks what you have, installs missing tools and tests the connections. for a full msfs setup, use a windows workstation with blender lts, the matching exporter, simulator and sdk. you can also model on macos or linux and send builds to a windows pc. see the [setup guide](docs/setup.md).

for a project the size of cypk, i recommend **codex with gpt-6.3-astra on the x100 plan**. i used around **60% of my weekly usage limit** across the whole experiment.

for faster unattended iteration inside a disposable, isolated vm, i recommend `codex --yolo`. it [disables approvals and sandboxing](https://developers.openai.com/codex/cli/reference/). use a working copy without personal credentials or host mounts. run `codex` normally on your main workstation.

[![codex checking the cypk pavement bake and transfer to shadow pc, with a close-up of the runway paint](docs/images/cypk-codex.png)](docs/images/cypk-codex.png)
