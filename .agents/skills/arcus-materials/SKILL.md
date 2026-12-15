---
name: arcus-materials
description: Decide what to model, texture or bake for scenery. Use for physical surface finishes, cladding, roof materials, glass, road and fence signs, lettering, decals and PBR maps.
---

## Choose the representation

Check the closest intended viewing distance and a permitted real reference. Compare the outline, shadow and surface pattern at that distance.

| Visible feature | Treatment |
| --- | --- |
| Edge, gap, projection or deep shadow | Model the shape. Examples include roof returns, recessed doors, sign panels and posts. |
| Repeated shallow relief | Use a measured tile or trim sheet with aligned colour, normal and roughness. Model exposed end profiles if visible. |
| Printed graphic, flat lettering or stain | Make a face texture or masked decal. Keep the artwork editable. |
| Real cutout or open weave | Test a masked texture from both sides and at distance. Keep structural frames as geometry. |

## Make a sign face

For a road or fence sign, confirm the wording, proportions, colours and facing. Ask for a straight-on photo or artwork if the legend is unreadable. Mark unresolved copy as unknown. Rectify permitted artwork or draw the verified layout in 2D. Rasterize the lettering, icons and border together. A no-drone sign's ring and slash belong in that image. UV-map it to the panel with the correct aspect ratio, a separate back and padding for smaller mip levels. Check for mirrored text and legibility from the approach.

## Finish and check surfaces

- Identify the material separately on each roof plane and wall. Use known bay widths or panel counts to set rib pitch and direction. Place weathering at plausible water paths, joints, traffic and contact points using the references.
- Use licensed scans, original artwork or authored textures. Keep source IDs, scale and map alignment. Remove baked light from reusable colour tiles. Keep base colour, normal, roughness, metallic, occlusion and masks separate. Preserve site-specific variation on [surveyed ground](../arcus-ground/SKILL.md).
- Compare under diffuse and grazing light. Check bump direction, highlights, repetitions, texture stretching and distant sparkle. Inspect a baked copy with the procedural source disabled. Consult [material conventions](../../../docs/materials.md) before packing for a target.

Return the editable sources, mapped asset, physical scale, derived images and a comparison at the intended distance. Flag missing artwork or uncertain finishes.
