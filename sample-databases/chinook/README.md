# Chinook Sample Database

## Overview

Chinook is a sample digital music store database used for developing and testing SQL applications.

It is used in QueryWise as a sample data source for testing natural-language-to-SQL generation, schema inspection, joins, and query validation.

## Source and Attribution

- Project: Chinook Database
- Author: Luis Rocha
- Version: 1.4.5
- Source: https://github.com/lerocha/chinook-database
- Original licence: MIT
- Licence text: CHINOOK-LICENSE.md

## PostgreSQL Dataset

File: `Chinook_PostgreSql_AutoIncrementPKs.sql`

The script creates and populates the PostgreSQL database tables. Run it in an empty, separately created PostgreSQL database using pgAdmin Query Tool or another compatible PostgreSQL client.

Do not run it against the QueryWise application database.

## Verified Dataset Statistics

| Table | Rows |
|---|---:|
| album | 347 |
| artist | 275 |
| customer | 59 |
| employee | 8 |
| genre | 25 |
| invoice | 412 |
| invoice_line | 2240 |
| media_type | 5 |
| playlist | 18 |
| playlist_track | 8715 |
| track | 3503 |
| **Total** | **15607** |

These counts were verified after importing the dataset locally.

## QueryWise Usage

This dataset supports testing of:

- Database schema discovery
- Table and column relationships
- Foreign-key-aware SQL generation
- JOIN and aggregate queries
- Filtering, sorting, and grouping
- Read-only query execution
- SQL validation and guardrails

## Important

The PostgreSQL database itself is not included in this repository. Only the original SQL setup script and its licence are stored here.
