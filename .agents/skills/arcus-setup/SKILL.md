---
name: arcus-setup
description: Prepare or repair a scenery workstation, install Blender LTS and runtimes, configure MSFS SDK tools and exporters, connect a Windows build host and test the authoring workflow.
---

## Prepare the environment

Use the [installation guide](../../../docs/setup.md). For a full MSFS 2024 setup aim for a Windows workstation with SSD space for source, staging, builds and rollback, a supported GPU, Git, Python 3.13, uv, the Arcus authoring environment, Blender LTS, the matching SDK exporter, simulator and SDK Core. A Mac or Linux authoring machine can share the work with a Windows build host. For narrower requests set up the tools the requested work uses.

1. Read the target project, current host and any remote build notes. Identify the simulator edition, installed versions, architecture, storage, active scene, package paths and available file, browser and desktop access. Test tool discovery from the actual agent session.
2. When asked to set up the environment, **perform the installations and configuration**. Reuse compatible installs. Resolve missing tools with official releases or the host package manager. Keep project-specific dependencies isolated. If sign-in, licence acceptance, a purchase or administrator interaction is required, ask for that step privately and continue independent setup. Resume and verify afterward.
3. Connect the authoring tools and exporter. Run portable checks, a temporary Blender render and an export through the intended exporter. On the Windows host verify the SDK and compile an isolated sample. Test a small revision through [MSFS](../arcus-msfs/SKILL.md) if live integration is in scope. Never move the aircraft for performance checks.
4. For research, test browser access and check [imagery options](../../../docs/imagery.md#live-3d-reference) when 3D context helps. Keep keys in local configuration. For survey or texture work verify a representative file opens in the chosen tool.
5. Recheck paths from a fresh session. Leave a short project-local note with the host, tool versions, executable paths, launch commands, test results and remaining blockers. Separate installed, exported, built and visually verified states. On a rerun repair only missing or failed pieces.
