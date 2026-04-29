# Reporting Patterns

## Comparison table

Use one row per city:

```text
city,state,country,official_code,population,median_income,gdp_per_capita,employment_rate,source_notes
```

Prefer source-specific suffixes when years differ:

```text
population_2022,gdp_per_capita_2021,income_2023
```

## Indicator catalog

Before extraction, create a compact catalog:

```text
indicator,why_it_matters,preferred_source,fallback_source,unit,expected_year,priority
```

## Report structure

For short reports:

1. Scope and methodology.
2. Key findings.
3. Comparison table.
4. Indicator notes and caveats.
5. Source log.
6. Recommended next checks.

## Confidence labels

- `high`: official source, direct indicator, current enough, clear geography.
- `medium`: official but older, proxy indicator, or minor transformation required.
- `low`: unofficial source, manual extraction, ambiguous geography, or incomplete coverage.

## Ranking notes

If creating a ranking:

- specify normalization method;
- specify weights;
- show raw indicators and normalized scores separately when practical;
- state that scores are relative to the analyzed city set;
- do sensitivity checks when weights materially affect the top results.

