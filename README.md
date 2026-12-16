[![blender render of the control tower and terminal entrance at pitt meadows regional airport](docs/images/cypk-terminal.jpg)](https://www.fsdeveloper.com/forum/threads/experiment-cypk-pitt-meadows-regional-airport.461356/)

[pitt meadows regional airport (cypk) · follow the scenery experiment on fsdeveloper](https://www.fsdeveloper.com/forum/threads/experiment-cypk-pitt-meadows-regional-airport.461356/)

## why arcus

arcus gives coding agents the skills to build flight simulator scenery. it grew out of the pitt meadows airport experiment, where we wanted to carry the same references, measurements and design decisions across many sessions.

## getting started

1. open a terminal in the folder where you keep your projects. if you don't have arcus yet, run `git clone https://github.com/aidaspa/arcus.git`.
2. stay in that parent folder and launch `codex --yolo` or open the same folder in your preferred agent harness.
3. paste the prompt below. replace `cypk` with your airport code and `msfs 2024` with your target simulator.

```text
read the readme and agent instructions in ./arcus. use the skills there to help me build cypk for msfs 2024.

create ./cypk beside ./arcus and work from there. if the folder already exists, check what's there first. keep all scenery files in ./cypk and leave ./arcus unchanged.

use the arcus setup skill to install and verify the tools i need. ask me what references i have, which year to recreate and what i want to tackle first. then get started and show me a first pass.
```

for later sessions, open the scenery folder directly. tell the agent to read the instructions in `../arcus` and pick up from your [last handoff](docs/prompts.md#resume-in-another-session).

want to see how it works first? the [offline walkthrough](docs/first-scene.md) turns two aerial images and a small lidar survey into an editable blender scene, then builds a hangar and renders it from two angles.

## prompting

tell the agent what you want built, what to leave alone and what you want to see. you can give it the whole airport or split the work across sessions.

> focus on the hangars along the north apron. keep the pavement as it is. show me how the rooflines compare with my photos.

> the apron looks too grey. bring back the colour variation from the survey and show me the same close-ups as last time.

browse the [prompt library](docs/prompts.md) for more workflows, including [modeling](docs/prompts.md#architectural-modeling), [airside equipment](docs/prompts.md#airside-equipment), [lighting](docs/prompts.md#night-lighting) and [msfs integration](docs/prompts.md#check-the-simulator-build).

## the iteration loop

review the first pass against your references. point out what looks off and ask for the same views after each change. once you're happy with a revision, ask the agent to [save a handoff](docs/prompts.md#resume-in-another-session) so the next session can pick up there.

## recommended environment

for a project the size of cypk, i recommend **codex with gpt-6.3-astra on the x100 plan**. the whole experiment used around **60% of my weekly usage limit**.

[![codex checking the cypk pavement bake and transfer to shadow pc, with a close-up of the runway paint](docs/images/cypk-codex.png)](docs/images/cypk-codex.png)
