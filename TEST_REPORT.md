# Implementation and QA report

Tested 27 November 2026 with Node syntax check and headless Chromium via Playwright. The browser's administrative policy blocks file and localhost navigation, so the exact standalone HTML was rendered with page.set_content; actual GitHub Pages hosting, browser storage across reload, and full-screen permissions were not validated. Network DNS failed in the development container. No external basemap content was verified.

## Results
| Requirement | Status | Evidence / limitation |
|---|---|---|
| Cluster & spiderfy | Implemented / tested | A 4-member group expanded on click; prominent thematic glyph retained for film clusters. |
| Marker alignment | Implemented | Centered DOM markers use screen projection and transform. True coordinates are unchanged by spiderfy. |
| Collision-aware labels | Implemented / tested | Actual bounding boxes, priorities, six alternate offsets, UI exclusion, hide unresolved labels. No label-label intersection in initial 1440×900 view. Not exhaustive for every pan/zoom. |
| Layer hierarchy | Implemented, alternative | Canvas and DOM panes rather than Leaflet panes. |
| Legend and controls | Implemented / tested | Legend in sidebar; scene notes in location card. Default map control bounding boxes do not intersect in seven test sizes. |
| Scale-dependent visibility | Implemented | `minZoom`, `maxZoom`, priorities and clustering. Local geographic data generalized, no true multi-resolution vector tile pyramid. |
| Custom art basemap | Implemented | Local geography vectors, relief, sea and paper textures, stylized coastline, frame and original icons. |
| DEM mountains | Partial | Raster shade conversion + schematic mountain glyphs at landscape references; no DEM-derived slope/hachures. |
| Forest symbols | Partial | Original forest glyph for a known film landscape; no verified LCDB forest polygon mask or woodland density layer. |
| SVG icons | Implemented | 10 original symbol styles; some related locations share symbols. All visible images loaded in standalone check. |
| Coast/ocean/typography | Implemented / partial | Rounded coastline and coastal bands, waves, serif hierarchy, dual labels; no curved text paths or guaranteed specific webfonts. |
| GeoJSON and provenance | Implemented / partial | 31 records; 6 DOC estimated coordinates incorporated, other records carry explicit confidence and source limitations. No complete Gazetteer audit. |
| Dynamic graticule | Implemented / tested | Toggle displayed edge labels; interval changes with zoom. |
| Ellipsoidal measurement | Implemented / tested | Multi-point total/last segment, undo and clear. Wellington–Christchurch result 305350.7292216793 m vs Python GeographicLib 305350.72922258574 m for the supplied city points. Elevation profile not available. |
| Search/filter and cards | Implemented / tested | Rivendell search and selection, film filter, card and child entries. No licensed photos. |
| Saved places | Implemented / partly tested | Add to notebook works in browser; localStorage integration exists with fallback. Persistence after reload was not verified due to test origin policy. |
| Story trail | Implemented / partly tested | Trail toggle and next stop verified; animation controls implemented but full timed tour not exhaustively tested. |
| Basemap switches | Implemented / partly tested | Satellite selection and offline fallback confirmed; live Esri tiles and Terrain tile imagery not checked. |
| Responsive layout | Tested | 7 viewport sizes; no horizontal scroll or intersections of seven main map UI blocks in initial view. |
| Accessibility | Partial | Labeled controls, keyboard zoom/pan, focus preservation and reduced-motion handling; no comprehensive screen-reader audit. |
| Offline / deployment | Partial | Self-contained main mode rendered and tested. Static files prepared for GitHub Pages; actual hosting not tested. |

## Viewport test (default view)
| Resolution | Horizontal overflow | Intersections of main controls | JS errors |
|---|---|---|---|
| 1920×1080 | None | None | None |
| 1440×900 | None | None | None |
| 1366×768 | None | None | None |
| 1024×768 | None | None | None |
| 768×1024 | None | None | None |
| 390×844 | None | None | None |
| 360×800 | None | None | None |

Additional tests: search, selection, notebook add, grid, two-point measurement, undo/clear, story next, film filter, labels visibility toggle, about dialog, cluster expansion, offline satellite fallback, initial label intersections, loaded local images. No uncaught page JavaScript errors reported. These tests are not a claim of zero bugs across all combinations or devices.

## Engraved edition — regression check

New standalone HTML was loaded using Playwright/Chromium set_content (file:// and external navigation are restricted by the test browser). Tested initial overview on 1920×1080, 1440×900, 1366×768, 1024×768, 768×1024, 390×844 and 360×800: no JS page errors, horizontal document overflow or pairwise label overlaps in the initial state. On desktop search for Rivendell opened its card, grid toggled and a two-point measurement returned a WGS84 distance. Mobile initial view rendered without errors. This is not an exhaustive overlap check across every pan/zoom, nor validation of external online tiles, storage persistence, fullscreen or live GitHub Pages deployment.
