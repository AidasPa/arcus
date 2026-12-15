## what this is

arcus is a collection of skills and prompts for agents that help you build flight simulator scenery. each skill covers one job, like researching a hangar, matching its roof and doors to photos, or adding pavement detail without losing the colours in the survey.

## how to use it

keep arcus and your airport in separate folders next to each other. open your airport project, give your agent access to both folders and try this prompt.

> read the agent instructions in the arcus folder. start with the terminal in this project. check which photos and plans we already have, then ask me for any missing views that would change the model. show me the building from the same angles as the photos before adding surface detail.

you can start at any stage. pick a [prompt for your task](docs/prompts.md) and name the area, the references you have and what you want back.

the [python helpers](docs/toolbox.md) are optional. they handle repeatable jobs like checking map alignment, building pavement from traced outlines and rendering the same views after a change.
