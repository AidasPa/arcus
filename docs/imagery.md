# Finding building and ground references

Research checked 13 December 2026. For façades, prioritize **real directional photographs** over a rotated view of a textured mesh. For dimensions, pair a footprint with surveyed heights or roof returns from LiDAR. For ground materials, seek close, evenly lit photos with a scale reference. Each source solves a different problem.

## Computer use with Google Maps and Google Earth

Start from a list of questions and a dated site plan. Use the browser to find coverage and source links. Keep a separate set of photos, plans and survey data cleared for modeling. Read the [Google imagery guidelines](https://about.google/brand-resource-center/products-and-services/geo-guidelines/) and [Earth terms](https://www.google.com/help/terms_maps-earth/) for the intended use. Street View restricts screenshots, digitizing and application-based extraction. Google Earth output cannot be used to reconstruct 3D models. Keep viewer-only sources as links for human review. When a computer-use harness sends screen captures to a model, use it for public search results, share links and permitted sources, leaving restricted imagery in the human viewer.

### Find coverage in Street View

1. Search [Google Maps](https://maps.google.com/) for the airport, tenants, former names and public access roads. Confirm the municipality. Work around the perimeter and include service entrances, adjacent industrial streets and the opposite sides of public roads. Maintain a short list of streets already checked.
2. In the [Street View viewer](https://support.google.com/maps/answer/3093484?co=GENIE.Platform%3DDesktop&hl=en), drag Pegman to coverage on a road or a panorama point. Follow the road arrows in both directions. Turn toward the subject and check the approaches to each corner. A viewpoint further down the road may clear a fence or parked vehicle.
3. Use **See more dates** where available to find coverage near the project year. Check the capture date again after changing position. Use Share to copy the public link and reopen it to check the destination. Keep a link, date and the question for the reviewer. Mark airside gaps explicitly.
4. Find independently usable views through the operator, architects, planning files, historic galleries, flying clubs and owner photographs. Ask for a specific missing angle, such as a view from the apron showing the end wall and door tracks. Run camera matching and measurements on the permitted set.

### Explore the site in Earth

1. Search [Google Earth](https://earth.google.com/web/) for the site. Begin north-up in 2D, with the approaches, public roads and surrounding terrain in view. Use the compass to recover orientation after rotating.
2. Where 3D is available, tilt and orbit for orientation. Return to 2D for dates. Google's [imagery notes](https://support.google.com/earth/answer/6327779?hl=en) explain why a 3D view can combine several dates.
3. Use [historical imagery](https://support.google.com/earth/answer/148094?hl=en) where available to look for coverage around the target year. Resolve conflicting construction dates with permits, independently dated photos or municipal survey releases. Keep different construction periods separate.
4. Return the viewer links alongside the independent sources that support geometry and texture decisions. If coverage is unavailable, look for municipal obliques, public LiDAR and photographer originals. Keep researching the remaining area.

## Local orthophotos

For licensed local imagery, follow [survey preparation and tiling](first-scene.md#prepare-the-survey) to select the source tiles, check their georeferencing, align them on a shared grid and load them into Blender.

## Live 3D reference

When area context would help, check the project's existing viewer and ask once alongside the photo request. “Do you have a Google Maps Platform project with Map Tiles API enabled, or would you like help obtaining a restricted key for a live 3D view? Do you also have a local mesh or survey licensed for Blender import?” Continue the browser and independent photo research while waiting.

- **Live viewer.** For a requested integration, follow [Google's setup](https://developers.google.com/maps/documentation/tile/get-api-key) in the developer's chosen project. Confirm billing authorization and quota before paid use. Restrict the key to the API and viewer origin. Have the owner supply it through local configuration. Keep keys and signed request URLs out of chat, logs, project files and Git.
- **Detail.** Use a compatible [Photorealistic 3D Tiles viewer](https://developers.google.com/maps/documentation/tile/3d-tiles) with visible Google and provider credits. Open the airport at the project's coordinates alongside Earth. Zoom into the relevant area, allow visible tiles to refine, then inspect several oblique angles. Aim for the finest available level of detail in view. Record coverage gaps and useful camera positions. Detail varies by place and won't establish a survey date or measured height.
- **Editable import.** Under the [standard tile policies](https://developers.google.com/maps/documentation/tile/policies), keep Google tiles in the live viewer. Avoid bulk downloads, mesh extraction, tracing, baking and automated analysis. For Blender, obtain an independently licensed city mesh, photogrammetry or LiDAR. Select the highest useful source LOD for the area, retain the original transform, convert to the project's local metres and import into a separate reference collection excluded from export. Check scale, vertical datum and control points against the survey. Use a viewport proxy if needed. Without a key or 3D coverage, continue with Earth links and permitted sources.

## Airport photography and video

For pavement and installed equipment, search even when the aerial survey looks complete. Use the airport's codes, local name, runway designators, tenant names and target year. Try these queries with the actual identifiers and repeat in the local language.

| Search | Inspect |
| --- | --- |
| `site:jetphotos.com "<airport>" "<icao>"` and the [JetPhotos](https://www.jetphotos.com/) location results | Foreground below parked aircraft, wheel shadows, paint edges, tie-downs, inset lights, repaired joints and the background behind the aircraft. Check the photo location and date taken. |
| `"<icao>" taxi apron walkaround` and `"<airport>" ramp tour` | Slow turns, stops and ground-level passes that show seams, aggregate, stains, drains, surface changes, light housings and sign faces. |
| `"<icao>" "<runway>" landing rollout` and `"<airport>" "<runway>" final approach night` | Follow the view from outside the fence through the threshold to the exit. Cross-check the runway end, approach array, slope lights, pavement transitions and wheel tracks with daytime views. |

Watch relevant portions of accessible videos. Use an establishing view to locate the close detail, then note both timestamps. Reject mirrored or mislabelled footage, heavy compression and views too blurry to resolve the feature. Separate wet, shadowed or freshly resurfaced pavement from dry older surfaces. Confirm position with at least two identifiable features such as an exit sign and a hangar corner. Record the evidence ID, link or photo ID, photographer, capture date or uncertainty, location, facing, timecode, visible detail and permitted use. Treat a public link as a reference only unless you have rights for further use. Use permitted imagery for comparisons and licensed material sources for texture maps. If access fails, check operator or flying club archives and request the missing angle from the developer.

## What happened to Bing Bird’s Eye?

**Try [Vexcel Viewer](https://vexceldata.com/platform/viewer/) first.** A [Microsoft employee identified Vexcel as the supplier](https://learn.microsoft.com/en-us/answers/questions/2101402/when-will-azure-maps-support-bing-birds-eye-view). Its viewer offers four compass views and a timeline, with a 30-day evaluation for selected areas in the US, Spain, UK and Australia. Check the site location, date and viewing directions before buying access. The exact historical Bing frames may be missing.

- The old [Bing availability demo](https://www.bing.com/api/maps/sdkrelease/mapcontrol/isdk/checkbirdseyev2availability) mentioned in [Microsoft’s issue tracker](https://github.com/microsoft/Maps/issues/11) redirected to the [Azure migration guide](https://learn.microsoft.com/en-us/azure/azure-maps/migrate-from-bing-maps-web-app) in a live HTTP check. [Azure Maps explicitly excludes Birdseye](https://learn.microsoft.com/en-us/azure/azure-maps/migrate-get-imagery-metadata). I found no reliable free Microsoft route.
- For an existing eligible Enterprise account only, [Bing Imagery Metadata](https://learn.microsoft.com/en-us/bingmaps/rest-services/imagery/get-imagery-metadata) lists `BirdseyeV2` and `Birdseye`, through **30 June 2028**. Basic access has ended. Check `/REST/v1/Imagery/Metadata/BirdseyeV2/{lat},{lon}` on `dev.virtualearth.net` with an authorized key, using orientations 0, 90, 180 and 270. Confirm returned coverage and vintage for each. Do not record key-bearing URLs. This route has not been tested with credentials.

### Optional Codex integration

[Vexcel’s official MCP server](https://vexceldata.com/platform/vexcel-mcp/mcp-get-started/) supports oriented imagery, including obliques and overhead captures. It needs a Vexcel API key and the relevant product entitlement. Viewer access alone does not establish either. If licensed, put the following in [local Codex settings](https://developers.openai.com/codex/mcp/) and supply the secret via the process environment. No credentials or provider configuration are included in Arcus.

```toml
[mcp_servers.vexcel]
url = "https://api.vexcelgroup.com/v2/mcp"
env_http_headers = { "X-API-KEY" = "VEXCEL_API_KEY" }
```

Start with discovery only. Review the server’s exposed tools and limit access to those needed. An example request follows.

> For this bounding box, list available capture dates, viewing directions, ground sample distance and collection IDs. Group by capture campaign. Flag missing views and unknown fields. Do not request image pixels or paid extracts.

Before using any paid imagery, confirm permitted storage, external AI processing, geometry derivation, texture baking and distribution of the resulting scenery separately. Neither commercial service was tested with an account.

## Where to look next

| Source | How to use it | What to carry into Arcus |
| --- | --- | --- |
| [Denmark Skråfoto viewer](https://skraafoto.dataforsyningen.dk/) | Search an address, compare overhead and four oblique views, switch between odd-year collections from 2017–2025. | [Public dataset](https://dataforsyningen.dk/data/skrfoto) specifically mentions 3D city modeling. Save the item’s license link, camera parameters and capture date. |
| [County Pictometry portals](https://aims.jocogov.org/AIMSData/Oblique.aspx) | Search for `"<county>" "Pictometry" oblique GIS` and `"<city>" "oblique imagery" assessor`. Johnson County, Kansas offers current and historical public viewing. | Record a viewer link unless the local agreement grants more. [Eagleview’s discovery API](https://www.eagleview.com/blog/developer-demo-see-the-imagery-api-in-action/) is a commercial route for historical obliques. |
| [Google Earth](https://earth.google.com/web/) and [Google Maps](https://maps.google.com/) | Use the interactive 3D view for orientation. [Earth can import a GLB experimentally](https://developers.google.com/maps/documentation/earth/release-notes) to display an independently authored model if sharing it with that service is appropriate. | Store a link only. [Earth terms](https://www.google.com/help/terms_maps-earth/) limit copying and bulk downloads. [Map Tiles policy](https://developers.google.com/maps/documentation/tile/policies) prohibits tracing and deriving models from the tiles, including manually. Exclude these pixels from reconstruction, AI analysis, baking and offline caches. |
| [Mapillary](https://www.mapillary.com/app/) and [KartaView](https://kartaview.org/landing/open-imagery) | Follow approach roads and perimeter streets for doors, cladding, signs, pavement edges and curb profiles. Check capture dates for renovations. | Preserve image ID, contributor and URL. Review [Mapillary’s CC BY-SA terms](https://help.mapillary.com/hc/en-us/articles/115001770409-CC-BY-SA-license-for-open-data), KartaView’s applicable license and platform access rules. Adapted images can trigger share-alike obligations. |
| [Wikimedia Commons](https://commons.wikimedia.org/wiki/Commons:Reuse) and original photographers | Search by building name, local name, airport code, operator and event. Check whether an image actually shows the requested building. | Use the individual file’s terms and credit. Prefer owned photos, CC0 and clearly documented permissions for texture sources. Record other web results as links pending review. |
| [USGS 3DEP](https://www.usgs.gov/3d-elevation-program), [Vancouver LiDAR](https://opendata.vancouver.ca/explore/assets/lidar-2022/), [Dutch 3DBAG](https://api.3dbag.nl/api.html) | Use classified point clouds for roof and nearby ground heights. The Dutch API provides building models at multiple levels of detail. | Keep source CRS, vertical datum, acquisition year, resolution, attribution and license. A bare-earth DEM loses roofs. 3DBAG specifies CC BY 4.0. |

### Reproducible oblique search

Denmark is particularly useful for testing the **data connector** independently of any scenery project. [Skråfoto STAC v2](https://docs.dataforsyningen.dk/skraafoto/skraafoto-stac-api) requires a Dataforsyningen token. Use a small WGS84 bounding box in west, south, east, north order. This documented example queries metadata only and requires environment variables for credentials and coordinates.

```sh
curl --fail --silent --show-error --get \
  'https://api.dataforsyningen.dk/rest/skraafoto_api/v2/search' \
  -H "token: ${DATAFORSYNINGEN_TOKEN:?set a token}" \
  --data-urlencode "bbox=${BBOX:?set west,south,east,north}" \
  --data-urlencode 'limit=25'
```

Follow pagination, filter items by actual footprint overlap, then group by collection and `properties.direction`. Keep the best unobstructed view per direction and a second overlapping frame for any ambiguous roofline. Read each `rel=license` link before processing. Report missing views explicitly. The provider describes positional accuracy as better than five metres, so use independent control points for dimensions and registration.

## From search to a modeling brief

1. Assign stable subjects to structures and surface patches. Search both the local name and alternate names. Include historical images only when the target date is clear.
2. Put each source in the reference inventory. Use `python3 tools/refs.py link URL --subject ID --title TITLE` for viewer links. Keep authentication parameters out. Label **camera looking direction** separately from **visible façade**. A south-looking camera typically shows the north wall.
3. For each structure, list roof shape, roof and eave heights, façade bay counts, door and window dimensions, materials and missing evidence. Cite source IDs for every dimension and distinguish measured, inferred and unknown values. Verify against a withheld view where possible.
4. For each surface, separate large-scale features such as joints, repair patches and painted lines from fine material grain. Orthophotos help locate permitted layout features. A license-cleared close-up with a ruler or known dimension supports repeatable texture scale. Avoid baked shadows and vehicles.
5. Before passing an image to a model or Blender, check the exact intended use. Keep link-only entries out of image processing. When permission is uncertain, preserve the gap and use an independent source.
