[![blender render of the control tower and terminal entrance at pitt meadows regional airport](docs/images/cypk-terminal.jpg)](https://www.fsdeveloper.com/forum/threads/experiment-cypk-pitt-meadows-regional-airport.461356/)

[pitt meadows regional airport (cypk) · follow the scenery experiment on fsdeveloper](https://www.fsdeveloper.com/forum/threads/experiment-cypk-pitt-meadows-regional-airport.461356/)

## why arcus

arcus gives your agents a shared set of skills, prompts and tools for building flight simulator scenery. we put it together while developing cypk so each new session could pick up the techniques that worked, from matching a roof to survey data to finding out why a texture disappeared in msfs.

you decide how much of the airport to work on. one agent can spend a session getting the doors of a hangar right while another works on the apron outside. they share the survey and the height of the doorstep. each can finish its part independently.

## recommended environment

for a project the size of cypk, i recommend **codex with gpt-6.3-astra on the x100 plan**. i used around **60% of my weekly usage limit** across the whole experiment.

[![codex checking the cypk pavement bake and transfer to shadow pc, with a close-up of the runway paint](docs/images/cypk-codex.png)](docs/images/cypk-codex.png)

*partway through the build, the meter still showed 60% left. click the screenshot to see the full session view.*

## how to start

keep arcus beside your airport project. open the airport in your agent harness and give it access to both folders. try this first.

> read the agent instructions in the arcus folder. focus on the hangar facing the fuel pumps. compare its doors with the photos we already have. ask me for any missing angle that would change your answer. show me the mismatches before editing anything.

## how harnesses work

the harness is the app or command line where you run the agent. it supplies the model, file access and any connected tools. arcus supplies the instructions. your airport folder holds the work and the decisions that need to survive a new chat.

if your harness lists skills, select one like `$arcus-ground`. otherwise, use the [starter prompt](docs/prompts.md) to point it at the skill files directly. reading them needs no installation. for hands-on work, give the session the tools it needs, such as blender for a model or access to the running sim for a live check. the [python helpers](docs/toolbox.md) automate repeatable jobs.

## workflows

| focus | skills to combine | useful result |
| --- | --- | --- |
| [research](docs/prompts.md#research-an-existing-building) | references + survey | dated views, scale and the gaps in coverage |
| [one building](docs/prompts.md#match-the-architecture) | architecture + materials | a shell matched to photos, then a finished façade |
| [one junction](docs/prompts.md#fix-a-paved-junction) | ground + review | surveyed colour, sharp aggregate and visible repair edges |
| [site details](docs/prompts.md#walk-the-site) | site + materials | a gate, signs, lights and paths that meet the ground |
| [trees in a clearing](docs/prompts.md#remove-unwanted-trees) | exclusions + msfs | a clear interior with the nearby treeline intact |
| [a simulator change](docs/prompts.md#hot-reload-one-change) | delivery + msfs | a checked build and a comparison from the same viewpoint |

## the iteration loop

1. **pick a comparison.** save the current view and name the feature that looks wrong.
2. **change one thing.** for flat asphalt, compare the survey colour and stone detail separately.
3. **look again.** repeat the view at the same scale and light. check the fix from the cockpit too if that is where it matters.
4. **keep or revise.** save the version you prefer. leave the next session a file path, the decision and the remaining question.

## prompting

give the agent **a subject, what it can change, what to preserve and what to bring back**. here is how to split one apron between sessions.

> building session — fix the hangar door spacing using the airside photos. keep the footprint fixed. save a separate building collection and send the sill height and two matched views.

> ground session — trace the repair in front of that hangar. keep the survey colours and existing paint. save a separate pavement layer and show both ends of the joint.

> integration session — bring both revisions into a copy of the scene. check the sill against the apron from ground level. hot reload the change in msfs and tell me which revision you actually saw.

run those sessions separately or give the split to a harness that supports multiple agents. use [more prompts](docs/prompts.md) to adapt the work or [the cypk field notes](docs/pilot-lessons.md) to see why these checks matter.
