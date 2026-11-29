# Story

As a Meridian operations analyst, I want a single command that validates trade CSV files against trusted reference data, so that I can find data-quality issues and produce a file containing only records that pass validation.

# Acceptance Criteria

1.  Run the validator: Given the trade and reference CSV files are available, when I run `meridian --validate`, the tool validates them using the default paths. I can optionally provide different paths.
2.  Handle malformed rows: Given a CSV contains a row with the wrong number of fields, when validation runs, it records the row’s number and problem in the error log and continues processing later rows.
3.  Check completeness and validity: The tool flags missing required values and values that fail the agreed format or range rules, such as malformed trade IDs, non-ISO dates, and invalid prices.
4.  Check consistency: The tool flags trade instrument IDs that cannot be found in the trusted reference data and trade instrument types that don’t match the reference.
5.  Check uniqueness: The tool flags exact duplicate rows. Repeated `trade_id` values alone are not treated as duplicates when the rest of the trade data differs.
6.  Create outputs: The tool creates a categorized issue report, a separate error log, and a cleaned CSV containing records that pass validation. It does not overwrite the source CSV.
7.  Verify behavior: Unit tests cover at least three important cases, including malformed rows, a validation issue, and cleaned-output behavior.
