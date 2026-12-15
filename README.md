[![blender render of the control tower and terminal entrance at pitt meadows regional airport](docs/images/cypk-terminal.jpg)](https://www.fsdeveloper.com/forum/threads/experiment-cypk-pitt-meadows-regional-airport.461356/)

[pitt meadows regional airport (cypk) · follow the scenery experiment on fsdeveloper](https://www.fsdeveloper.com/forum/threads/experiment-cypk-pitt-meadows-regional-airport.461356/)

## why arcus

arcus gives coding agents the skills to build flight simulator scenery. it grew out of the pitt meadows airport experiment, where we wanted to carry the same references, measurements and design decisions across many sessions.

## getting started

keep arcus beside your airport project. open the airport in codex or your preferred agent harness and give it access to both folders. the harness connects the agent to your tools. arcus supplies the scenery workflows.

if you're starting from scratch, use [$arcus-setup](docs/prompts.md#set-up-the-environment) to have the agent install and check the tools you need.

## prompting

tell the agent what you want built, what to leave alone and what you want to see. you can give it the whole airport or split the work across sessions.

> read the agent instructions in the arcus folder. build this airport for msfs using my survey and photos. ask me for missing references and show me a first pass before detailing it.

> focus on the hangars along the north apron. keep the pavement as it is. show me how the rooflines compare with my photos.

> the apron looks too grey. bring back the colour variation from the survey and show me the same close-ups as last time.

browse the [prompt library](docs/prompts.md) for more workflows, including [modeling](docs/prompts.md#architectural-modeling), [airside equipment](docs/prompts.md#airside-equipment), [lighting](docs/prompts.md#night-lighting) and [msfs integration](docs/prompts.md#check-the-simulator-build).

## the iteration loop

review the first pass against your references. point out what looks off and ask for the same views after each change. once you're happy with a revision, ask the agent to [save a handoff](docs/prompts.md#resume-in-another-session) so the next session can pick up there.

## recommended environment

for a project the size of cypk, i recommend **codex with gpt-6.3-astra on the x100 plan**. i run `codex --yolo` on my main machine for faster iteration. the whole experiment used around **60% of my weekly usage limit**.

[![codex checking the cypk pavement bake and transfer to shadow pc, with a close-up of the runway paint](docs/images/cypk-codex.png)](docs/images/cypk-codex.png)
