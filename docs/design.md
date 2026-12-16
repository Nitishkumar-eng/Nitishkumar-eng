# A visual system for hardware READMEs

[Profile](../README.md) · [Project catalog](projects.md) · [Source data](../projects.json) · [Renderer](../scripts/build.py)

![Example project banner with a dirty writeback path and clean bypass](../assets/banners/cache.svg)

## Publish a project update

1. Edit the project record and measurements together in `projects.json`. Use the public repository name, the full reviewed commit and paths at that revision. Keep the experiment conditions with the result.
2. Run `python3 scripts/build.py` from the profile checkout. This regenerates the profile, directory, both sets of cards, charts and the cache example. It uses only the Python standard library.
3. Run `python3 scripts/check.py` to check local paths and structure. Run `python3 scripts/check.py --reports` to recalculate headline results from public GitHub files. Network access is needed only for that extra check.
4. Inspect the Markdown diff and preview on the review branch. Use a narrow viewport and both themes. Check alternate text with images disabled. A GitHub profile uses the default branch once merged.

## Apply the system to an individual repository

Run `python3 scripts/build.py cache` with any project ID in place of `cache`. Copy the resulting banner from `assets/banners/` into the project. The featured banners reuse their architecture drawings. Other banners use the initials until a project-specific diagram is added. Keep the existing README title, commands, test evidence, licenses and design notes. Add the banner under the title. Use the following cache example to organize the introduction.

### Architecture

Follow one transaction through the diagram. A clean miss goes straight to refill. A dirty victim must complete the AXI write and receive a successful response before the four-beat refill. Draw the uncached route separately in a detailed system view.

### Key result

State the verification method and workload next to the result. Link to the [cache sweep in the directory](projects.md) and preserve the raw CSV in the project. A request count measures test volume. It does not measure throughput or coverage.

### Verification and reproduction

For each requirement, link the stimulus, the independent oracle and the checked output. Document negative controls. In the cache checkout, run `make test` for the matrix, SoC checks and waveform. Keep the separate UVM instructions and expected mismatch test. Record the tool versions, seed and revision alongside each run.

### Performance and limitations

Use equal units and zero-based bars for direct comparisons. State which direction is better. For PPA include the library, constraints, implementation stage, corner and activity source. Retain regressions. List excluded modes, untested behavior and physical assumptions. The cache blocks on a miss, and the dedicated staging SRAM avoids a need for hardware coherence.

## Drawing conventions

| Element | Convention |
| --- | --- |
| Canvas | Navy `#11283e` or cool paper `#f2f6f9`. Leave room around the main path. |
| Type | Local Arial, Helvetica and sans-serif fallbacks. Sentence case titles and small uppercase domain labels. |
| Data paths | Steel `#476682` for routing. Use arrows for direction and plain lines for bidirectional links. |
| Emphasis | Teal `#006e62` on light panels and mint `#78e3c5` on dark panels. Name each series in text. |
| Cards | One architecture, one result and a short scope line. Link the full image to source and add a text link to evidence. |

The project rows use 55% and 43% of the available column, reversing the order on the supporting row. The remaining space accommodates GitHub inline whitespace. The `picture` media query estimates when the README has less than 680 px available. It uses compact art through 743 px in a single column and from 768 through 1079 px to account for GitHub’s sidebar. These are viewport estimates. The percentage widths and SVG viewBoxes still scale with the actual content column. Edge and L1 diagrams reserve 20 SVG units on each side of the node row. Charts wrap independently. Opaque panels keep contrast on light and dark pages. The exploded package in the header is an illustration, independent of the RTL measurements.
