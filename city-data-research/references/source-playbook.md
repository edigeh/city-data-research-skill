# Source Playbook

## Source hierarchy

Prefer sources in this order:

1. Official statistical agency or municipal/state/federal open-data portal.
2. Government registry, regulator, or administrative dataset.
3. University, research institute, development bank, or established non-profit.
4. Reputable commercial source with clear methodology.
5. Search result snippets, news, maps, or social platforms as directional evidence only.

## Discovery queries

Use combinations of:

- `site:<domain> <city> <indicator>`
- `<indicator> municipio csv`
- `<agency> API <dataset>`
- `<portal> dados abertos <indicator>`
- `<dataset name> dicionario de dados`
- `<city> prefeitura dados abertos`

For non-English countries, search in the local language.

## Portal extraction

When a page looks like a data portal:

1. Look for downloads, API buttons, metadata, and data dictionaries.
2. Inspect page links and scripts for dataset IDs.
3. Use browser devtools or automation to observe requests made by filters/search/export.
4. Recreate requests with `curl` or a short script.
5. Save the endpoint, query parameters, and response format in the source log.

## File handling

- CSV/TSV: inspect delimiter, encoding, decimal separator, and header rows.
- XLS/XLSX: inspect sheet names and skip rows before parsing.
- JSON: identify the city key, pagination, and nested records.
- HTML: prefer table parsing before regex; capture page URL and table index.
- PDF: extract tables only after checking if the same data exists as CSV/XLS.

## City identity

Always keep stable geographic identifiers when available:

- country code;
- state/province/region code;
- official city/municipality code;
- city name as written by source;
- normalized city name used in the working table.

## Source log columns

Recommended columns:

```text
indicator,city_scope,source_name,source_url,accessed_at,reference_period,unit,method,confidence,caveats
```

