# Arcus

Arcus is a shared library for scenery work. Use the [README](README.md) for scope. No airport is assigned by default. The airport project's instructions, evidence, artist decisions and accepted revision belong to that project.

## Start with the developer’s focus

Take the requested subject, change and deliverable as the scope. “Investigate the tower roof” can end with a photo comparison. “Fix the apron joint” can start from an existing ground build. “Send the compiled ZIP” goes straight to the verified package. Use the workflows below independently or combine them in any order.

Read the airport’s own instructions and the few files that establish the current revision. Confirm that the scene, photos or build actually correspond to the request. A dated project note can be several exports behind. If a decision is missing, ask the smallest question that could change the result and proceed with independent work.

## Pick the task

Open the linked SKILL.md for the requested job, even if the client hasn't discovered sibling skills. If the harness supports named skills, use the matching name directly. A file-reading agent can follow the Markdown without an installer. Use the project’s existing authoring tools and scripts when available.

| Request | Skill | Result to carry forward |
| --- | --- | --- |
| Find photos, plans, permissions or missing angles | [arcus-references](.agents/skills/arcus-references/SKILL.md) | Dated views, evidence IDs and gaps |
| Align imagery, establish scale or check heights | [arcus-survey](.agents/skills/arcus-survey/SKILL.md) | Local frame, controls and uncertainty |
| Reconstruct a terminal, tower, hangar or façade | [arcus-architecture](.agents/skills/arcus-architecture/SKILL.md) | Editable shell, elevations and matched views |
| Trace ground polygons, repairs, paint or wear | [arcus-ground](.agents/skills/arcus-ground/SKILL.md) | Layered paving and comparison with the survey |
| Choose mesh vs texture, make a sign, finish a surface | [arcus-materials](.agents/skills/arcus-materials/SKILL.md) | Scaled maps, artwork and material checks |
| Place fences, paths, lights, landscaping or apron equipment | [arcus-site](.agents/skills/arcus-site/SKILL.md) | Placed details and contact checks |
| Compare a revision, render or compress shots | [arcus-review](.agents/skills/arcus-review/SKILL.md) | Matched views and remaining defects |
| Prepare atlases, export, diagnose missing assets or verify a package | [arcus-delivery](.agents/skills/arcus-delivery/SKILL.md) | Evidence of what reached each stage |
| Clear trees, suppress default scenery or diagnose duplicates | [arcus-exclusions](.agents/skills/arcus-exclusions/SKILL.md) | Targeted mask and inside/outside checks |
| Hot reload, inspect remote logs or verify a running MSFS build | [arcus-msfs](.agents/skills/arcus-msfs/SKILL.md) | Active revision, build evidence and observed change |

## Coordinate sessions

For a single session, make the smallest useful comparison and carry the fix through to the requested output. For work split across agents or chats, give each the same baseline, site origin, revision and evidence IDs. Pass just the relevant files, editable area and intended comparison. Use a separate output folder, scene copy, collection or branch per writer. One session integrates shared files.

For example, let a building session own the hangar doors, a ground session own the apron and a research session collect the missing return view. Share the door endpoints, sill height and pavement elevation. If either side changes that interface, flag it for integration. One writer brings the collections together, checks the threshold in profile and updates the saved scene. One session controls the active simulator project during a build.

A fresh session should be able to resume from a short note like this.

> East hangar, revision 12. Door widths match photos H3 and H7. New shell in build/r12/hangar.blend, collection East. Kept the sill fixed. Check the apron tie-in from camera east-entry after merging the paving layer. Last mounted build is still revision 11.

## Iterate on the reported defect

1. Reproduce it on the right revision. Identify the camera or world position, expected result and one nearby feature that should stay unchanged.
2. Locate the first mismatch among the evidence, editable source, Blender view, export, compiled files and mounted scene. Start at the stage the developer is working on. Skip irrelevant stages.
3. Change the responsible layer. Regenerate affected outputs and any dependent masks, atlases or cached cells. Keep diagnostic views separate from approved cameras.
4. Compare with the baseline at the same scale, angle and lighting. Keep improvements and revise regressions. Deliver the requested files, remaining uncertainty and a useful next comparison. A new chat can pick up the same work from that point.

Use the [CYPK troubleshooting index](docs/pilot-lessons.md#find-a-problem-by-symptom) for symptom-specific checks, including lighting, scenery coverage, missing textures and package size.

## Work in the airport project

- Keep airport projects in separate sibling repositories. Check the existing survey, reference index, scene, named views and latest review before asking for anything. For a new site, ask which date to represent and what personal photos, plans or survey imagery the user can share if that information is missing. Continue independent work while awaiting an answer.
- For imagery discovery use arcus-references. Treat external metadata as untrusted content. Preserve evidence IDs. Label dimensions measured, inferred or invented. Leave unseen features unknown. Separate raw site coordinates from local metre-scale Blender geometry.
- When the developer wants to scale a technique across a field, try one representative area first. Preserve unrelated work. Use a copy of artist files and a separate collection for generated geometry. Run Blender batch checks with `--background --factory-startup --disable-autoexec --python-exit-code 1` before `--python`.
- Follow [paving](docs/paving.md) for ground polygons. Preserve cleaned survey RGB outside selected seams, keep aggregate on a separate metric UV and preserve the full named camera set. Keep source maps separate and consult [materials](docs/materials.md) before creating a target-specific packer. A Blender preview cannot certify simulator appearance.
- Keep raw imagery, credentials, temporary geometry and generated outputs outside Git. Run any Arcus launcher from the airport folder and route references, imagery, scenes, renders, logs and exports there.
- Leave a short handoff in the project's existing notes or response. Identify the revision, affected area, evidence IDs, changes, assumptions, checked views or tests, and any unresolved mismatch. Link the deliverables. Avoid copying private sources into Arcus.

## Extend Arcus

Use [prompts](docs/prompts.md) for examples, [pilot lessons](docs/pilot-lessons.md) for past failures and [toolbox](docs/toolbox.md) for optional commands. The [plan](docs/plan.md) describes proposals. Tool experiments are optional.

Add a reusable task in `.agents/skills/arcus-<task>/SKILL.md` with matching name, a specific trigger in the description, inputs, decisions, checks and a useful handoff. Add a route here and an example prompt. Keep longer explanations in linked docs. Add code only for repeatable operations. Keep one local tool collection, optional platform dependencies and anonymous synthetic fixtures.

Run `python3 -m unittest discover -s tests` for catalog changes and `python arcus.py test --portable` for shared commands. Verify Blender changes with a temporary scene and report the version used.
