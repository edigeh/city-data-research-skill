---
name: city-data-research
description: Repeatable city and municipal data research. Use when Codex needs to research one city or a list of cities, gather economic, demographic, infrastructure, market, public-sector, or social indicators, extract data from official portals or repositories, automate browser exploration, build sourced tables, compare municipalities, or produce concise city intelligence reports. Supports web research, browser automation, visual inspection of pages, ad hoc scraping, API/HTML/CSV/JSON extraction, and reproducible notes.
---

# City Data Research

## Core rule

Make the research reproducible. For each indicator, record the source, access path, extraction method, date accessed, unit, geography, year/reference period, and caveats.

## Workflow

1. Clarify the requested geography and output.
   - Identify city names, states/regions/countries, administrative codes, and comparison universe.
   - If names are ambiguous, resolve them with official identifiers before extracting indicators.
   - Match the output to the request: raw CSV, comparison table, ranked table, narrative report, or both.

2. Build an indicator plan.
   - Convert the user's research goal into measurable indicators.
   - Mark each indicator as required, proxy, optional, or manual-validation.
   - Prefer official and primary sources for public statistics; use reputable secondary sources only when primary data is unavailable or impractical.

3. Discover sources.
   - Search the web for current source locations when the data may have changed.
   - Prioritize official statistical agencies, government open-data portals, research institutes, regulators, public registries, and source-owner APIs.
   - Read `references/source-playbook.md` when working with unfamiliar portals, repository downloads, API-like requests, or interactive pages.

4. Extract programmatically where possible.
   - Inspect network requests, links, embedded JSON, CSV downloads, API endpoints, and query parameters.
   - Use `curl`, browser automation, local scripts, HTML parsing, CSV/JSON readers, or ad hoc scraping based on source structure.
   - Use visual/browser inspection when the page is interactive, map-based, captcha-free but UI-driven, or when data layout must be understood visually.
   - Avoid hand-copying except for small values or sources that block practical extraction; label manual values.

5. Normalize and validate.
   - Standardize city names, codes, units, currencies, years, and missing values.
   - Check totals/ranges against source metadata.
   - Add confidence flags: high, medium, low.
   - Preserve raw downloaded files or note exact request URLs when possible.

6. Deliver.
   - Include a compact methodology.
   - Provide a table with one row per city and one column per indicator unless the user asks otherwise.
   - Include source links and access dates.
   - Separate measured indicators from inferred proxies.
   - State gaps and recommended next data collection steps.

## Extraction ladder

Use this order, adapting as needed:

1. Official bulk download or documented API.
2. Undocumented JSON/CSV request observed in browser/network flow.
3. Static HTML tables or embedded data.
4. Browser automation for interactive filtering/export.
5. PDF/table extraction when no structured source exists.
6. Manual capture for a small number of values, clearly labeled.

## Bundled resources

- Use `scripts/inspect_source.py` to inspect local files or URLs and identify likely formats, columns, tables, and links.
- Use `scripts/merge_indicators.py` to combine multiple indicator CSVs into a city-level table.
- Read `references/reporting-patterns.md` when shaping a report, ranking table, or source log.

## Quality bar

- Do not present scraped or inferred values as official unless the source supports that claim.
- Do not mix years silently; include reference periods in column names or metadata.
- Do not hide missing data. Use empty values or `NA`, and explain why.
- Do not overfit to one source. Cross-check surprising values.
- Do not include private credentials, session cookies, or user-specific tokens in saved scripts, logs, reports, or repositories.

