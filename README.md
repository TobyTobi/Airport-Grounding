# The Great Grounding

An interactive poster of US flight cancellations from 11 to 14 November 2026, built from FlightAware data. Cancelled departures at the 24 busiest airports in the contiguous US fan out to the airports those flights were bound for.

- **Portrait poster:** `index.html`
- **Landscape poster (1600 × 1200):** `landscape.html`

Hover or tap any airport or route to highlight it, see a tooltip with a map and details, and watch planes fly the routes. Use the day buttons to switch between the four days, and the sun/moon button to switch between light and dark mode. The page starts in your system's mode and remembers your choice.

## Publish with GitHub Pages

1. Create a new repository on GitHub and push the contents of this folder to its `main` branch.
2. In the repository, open **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**, choose `main` and `/ (root)`, then click **Save**.
4. After a minute or two the site is live at `https://<your-user>.github.io/<repo-name>/`, and the landscape version at `.../landscape.html`.

The pages are plain static HTML with the data built in, so no build step runs on GitHub. The `.nojekyll` file tells Pages to serve the files as they are.

## Editing

The published pages are generated. Edit the templates in `src/` or the data in `data/`, then rebuild:

```
python build.py
```

This rewrites `index.html` and `landscape.html`. Commit those along with your source changes.

| Path | What it holds |
|---|---|
| `src/portrait.html` | Template for the portrait poster |
| `src/landscape.html` | Template for the landscape poster |
| `data/flights.json` | Daily cancellations and delays by airport and airline |
| `data/airports.json` | Map position and latitude/longitude for each airport |
| `data/states-path.txt` | Lower-48 state outlines as one SVG path, for the tooltip map |

## Notes on the data

- The figures were audited against the source workbook: every daily total and every airport and airline row (counts and percentages) matches.

- FlightAware reports cancellations by departure airport and by arrival airport, but not by route. The routes are therefore **modelled**: an origin × destination matrix is fitted so each airport's departure and arrival totals match the data (iterative proportional fitting, no flights to self).
- "Elsewhere" collects every other airport in each day's top 100: non-US airports, plus Alaska, Hawaii and Puerto Rico, which fall outside the contiguous-US map.
- On Wednesday 11 November only 16 contiguous-US airports had cancellations in the top-100 lists, so that day shows 16 rather than 24.
- Only the top 100 airports appear per day, so an airport missing on a day counts as zero.
- Routes are drawn when the model puts at least one cancelled flight on them; strands for routes under 10 flights are drawn fainter. Routes estimated at under one flight are not drawn (on the quietest days this is up to about 14% of modelled flights).

## Credits

- **Concept:** Tobiloba Babajide, built with Claude Code for Makeover Monday.
- **Inspiration:** [Catalogtree](https://www.catalogtree.net/information_design).
- **Data:** FlightAware.
- **State outlines:** [us-atlas](https://github.com/topojson/us-atlas) (ISC licence), derived from the US Census Bureau.
- **Fonts:** Archivo and Space Mono (light mode), Playfair Display and JetBrains Mono (dark mode), via Google Fonts (SIL Open Font Licence). They load from Google Fonts, so the pages fall back to system fonts offline.
