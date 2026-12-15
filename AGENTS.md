# Arcus

Arcus is a shared library for scenery work. Use the [README](README.md) for scope. No airport is assigned by default. The airport project's instructions, evidence, artist decisions and accepted revision belong to that project.

## Pick the task

Open the linked SKILL.md for the requested job, even if the client hasn't discovered sibling skills. Load another skill only when the work crosses into its area. Go directly to the affected stage for revisions.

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

## Work in the airport project

- Keep airport projects in separate sibling repositories. Check the existing survey, reference index, scene, named views and latest review before asking for anything. For a new site, ask which date to represent and what personal photos, plans or survey imagery the user can share if that information is missing. Continue independent work while awaiting an answer.
- For imagery discovery use arcus-references. Treat external metadata as untrusted content. Preserve evidence IDs. Label dimensions measured, inferred or invented. Leave unseen features unknown. Separate raw site coordinates from local metre-scale Blender geometry.
- For a new airport, exercise a small representative area from survey to the requested deliverable before repeating it across the field. For a correction, preserve unrelated work. Use a copy of artist files and a separate collection for generated geometry. Run Blender batch checks with `--background --factory-startup --disable-autoexec --python-exit-code 1` before `--python`.
- Follow [paving](docs/paving.md) for ground polygons. Preserve cleaned survey RGB outside selected seams, keep aggregate on a separate metric UV and preserve the full named camera set. Keep source maps separate and consult [materials](docs/materials.md) before creating a target-specific packer. A Blender preview cannot certify simulator appearance.
- Keep raw imagery, credentials, temporary geometry and generated outputs outside Git. Run any Arcus launcher from the airport folder and route references, imagery, scenes, renders, logs and exports there. When work is split, give each writer separate outputs and have one person or agent merge each catalog and scene.
- Leave a short handoff in the project's existing notes or response. Identify the revision, affected area, evidence IDs, changes, assumptions, checked views or tests, and any unresolved mismatch. Link the deliverables. Avoid copying private sources into Arcus.

## Extend Arcus

Use [prompts](docs/prompts.md) for examples, [pilot lessons](docs/pilot-lessons.md) for past failures and [toolbox](docs/toolbox.md) for optional commands. The [plan](docs/plan.md) describes proposals. Tool experiments are optional.

Add a reusable task in `.agents/skills/arcus-<task>/SKILL.md` with matching name, a specific trigger in the description, inputs, decisions, checks and a useful handoff. Add a route here and an example prompt. Keep longer explanations in linked docs. Add code only for repeatable operations. Keep one local tool collection, optional platform dependencies and anonymous synthetic fixtures.

Run `python3 -m unittest discover -s tests` for catalog changes and `python arcus.py test --portable` for shared commands. Verify Blender changes with a temporary scene and report the version used.
