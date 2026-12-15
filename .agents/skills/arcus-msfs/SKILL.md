---
name: arcus-msfs
description: Iterate in a running MSFS 2024 session. Use for DevMode hot reload, Live Asset Reloading, Build and Mount, stale packages, remote simulator logs and checking what actually changed in the sim.
---

## Pick up the running session

Find the requested feature, last known good view, simulator and SDK versions, active project XML, package name and build location. Use the developer's current flight and tools when available. A remote build host can have several extracted revisions with identical package names. Check the project path on that host. Keep unfinished editor changes safe. If the request is only for a ZIP, use [delivery](../arcus-delivery/SKILL.md) directly.

## Hot reload a small change

1. Capture the current viewpoint, heading, time and weather. Pick a visible comparison such as a changed door bay or a cleared patch. Note which files should change and the start time for the log.
2. In DevMode open the intended project XML in the [Project Editor](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/project-editor/the-project-editor/). For a first build or an uncertain mount, right-click the affected package and choose **Build and Mount**. Use **Load In Editor** on a supported asset group when editing its contents. For placement work choose the scenery group that owns the placement.
3. For save-driven iteration check **Options → Simulation → Live Asset Reloading**. The [SDK options](https://docs.flightsimulator.com/msfs2024/retail/devmode/menus/options/) describe an automatic package rebuild on save. Update the active package sources. A Blender save, an archive upload or a change in a different staging folder can leave them untouched.
4. For a model change export its matching geometry, buffers and images. For a placement or exclusion change check the scene XML. For a batch, prepare the files together outside the watched tree. To avoid repeated partial builds, temporarily pause live reload during the copy if appropriate, run **Build and Mount** once and restore the previous setting.
5. Read the fresh Console and build log on the simulator machine. Match the package, asset group and changed file to the build. Investigate the first relevant error, rejected attribute, skipped asset or stale library. Check the compiled output and layout for the expected textures as well as the BGLs.
6. Revisit the same view after streaming settles. Check one unchanged neighbour. For disappearing assets repeat the approach from a distance. For a vegetation change use the [exclusions checks](../arcus-exclusions/SKILL.md). Report what the view confirms.

## When nothing changes

- **No new build event** — compare the edited file path and hash with the source referenced by the open package. Check live reload and try an explicit package build and mount.
- **Build succeeds, old result remains** — check mounted packages and load order for an older Community copy or duplicate project. Compare the active placement and model IDs. Save edits before reopening a project. Prefer a targeted remount over restarting a running flight.
- **Correct revision, missing surface** — trace the material and texture through [delivery](../arcus-delivery/SKILL.md). Compare source, compiled and mounted files before rebaking anything.

Return the package and revision, relevant log lines, observed before/after and any unverified stage. If only the source machine is reachable, leave the exact project path, changed files and next check for the simulator session. Keep host credentials out of notes.
