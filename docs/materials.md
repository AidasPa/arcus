# Ground and building materials

Research snapshot · 13 December 2026 · see the [portable commands](toolbox.md) and [pilot lessons](pilot-lessons.md) for implemented methods

**Start with a physically scaled material library and editable masks.** Reuse the aggregate of a pavement across many surfaces. Keep the shape of each repair, joint and painted line independently editable. This lets an agent revise the paving without changing surveyed markings, or replace one simulator's texture packing without repainting anything.

## Build the surface in layers

For surveyed pavement follow the [ground build recipe](paving.md). Preserve the entire cleaned survey as the opaque site colour. Keep repeated chips, normal and roughness on a metric UV layer and mask only the witnessed changes. The broader scales below are starting points for material studies.

These are starting scales for experiments. Replace them with measurements when available.

| Layer | Source and controls | Future MSFS 2024 mapping |
| --- | --- | --- |
| Base | Separate seamless sets for aged asphalt, fresh asphalt, brushed concrete, gravel and grass. Start with 2048² over 8 m, about 3.9 mm per source texel. Match paving direction and share a local metric origin across adjoining polygons. | [Apron](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/scenery-editor/objects/apron-objects/) surface material, tiling, rotation and falloff. Avoid stretching tiles to polygon bounds. |
| Large variation | Low-frequency colour and roughness masks spanning 20–80 m. Place resurfacing boundaries and drainage paths from approved evidence. | Separate polygons and material variants for broad changes. Test feathering at transitions. |
| Fine relief | Repeat the scanned aggregate at measured physical scale. Derive a subtle normal from a calibrated height map. Vary roughness independently from colour. | Use a shared detail map at native resolution. Check the projected result at cockpit height. Check for shimmer after minification. |
| Wear and edges | Use curves for expansion joints, sealed cracks and tyre tracks. Use local masks for chips, oil, dirt, grass encroachment and repairs. | Evaluate [airport archetype overrides](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/scenery-editor/objects/airport-archetype-overrides/) for generic wear and [projected meshes](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/scenery-editor/objects/projectedmesh-objects/) for unique shapes. Set draw order explicitly and check for duplicate automatic wear. |
| Paint | Separate measured centreline paths, widths, dashes, letters and arrows from procedural erosion. Reuse the same erosion mask for colour and roughness. | [Painted lines](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/scenery-editor/objects/paintedline-objects/) are visual. Keep taxi routing separate. Test complex artwork as projected meshes. |

For buildings, share trims for door frames, roof caps, gutters and seams. Use tileable panels aligned to measured rib spacing. Put signs and distinctive weathering in small independent decals. Model silhouettes and deep recesses, then [bake](https://docs.blender.org/manual/en/latest/render/cycles/baking.html) finer relief to tangent normals with UV padding. Keep AO separate from base colour so changing sunlight works.

## How the agent should create a material

1. **Select an approved source.** Start with original procedural nodes, owned photographs or CC0 sets from [ambientCG](https://docs.ambientcg.com/license/) and [Poly Haven](https://polyhaven.com/en/license). Check API terms separately. Record asset URL, licence, author, input hashes, capture scale and allowed transformations. Exclude viewer-only imagery from generation, projection and baking.
2. **Prepare one aligned stack.** Correct lens distortion and rectify an approved flat surface against measured dimensions. Remove cast shadows and specular highlights. Exclude painted symbols and unique cracks from the repeating tile. Repair boundaries using wraparound offsets and apply the same spatial edits to each map. For asphalt, concrete and ordinary paint, start metallic at zero.
3. **Generate candidates only where useful.** Give a model a specific task, such as proposing three seamless fine-grain variants of weathered grey asphalt with no markings or shadows. Record the workflow, model revision, licence, seed, prompt and output hash. Preserve the selected pixels since reruns can differ. Use the same underlying pattern for height and normal. Review AI-inferred roughness under moving light.
4. **Store independent masters.** Keep sRGB base colour, linear roughness (1 = rough), metallic, AO, optional opacity and masks, 16-bit height with relief in metres, and a non-colour tangent-space +Y normal for Blender. Record tile dimensions, orientation, UV scale, source IDs and parameter values in a recipe. Use non-colour reads for all data channels. Preview in Blender before producing simulator-specific files.
5. **Compare and review.** Render a 4 × 4 repeat, a grazing view under light from opposite directions, and views from eye level and altitude. Inspect seams in each channel, visible repeats, scale, shadow contamination, direction of bumps, wet-looking dry pavement and distant aliasing. Compare at half resolution before accepting larger maps. Save the contact sheet and review notes with the recipe.

## Two distinct export paths

| Destination | Required distinction |
| --- | --- |
| Standard model material | Use a separate DirectX normal and a COMP image with R = AO, G = roughness, B = metallic. Convert +Y to −Y exactly once across packing and export. [MSFS glTF requirements](https://docs.flightsimulator.com/msfs2024/retail/models-and-textures/msfs-2024-gltf-format/) specify external image URIs. [FlightSim materials](https://docs.flightsimulator.com/msfs2024/retail/models-and-textures/textures/materials/flightsim-materials/) define linear roughness. |
| Scenery Material Editor ground surface | The [Material Editor](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/material-editor/the-material-editor/) supports albedo and an optional Normal Roughness Metal texture. For that NRM slot the [Inspector](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/material-editor/inspector-menus/) labels RGBA as metalness, X-normal, roughness and Z-normal. Preserve alpha as data. Use power-of-two PNG inputs. |

**Validation to defer until Windows is available.** The Inspector describes brighter blue as smoother for NRM. Keep roughness polarity and the tangent-to-ground normal axis conversion explicit in the ground exporter. Test a ramp from matte to glossy, a raised directional arrow and a recessed groove against known SDK materials in the sim. Confirm sign, alpha preservation, UV orientation, layer order, wet response and distant mip behaviour. Local checks can verify bytes and Blender appearance. Only the target renderer can confirm the final interpretation.
