# CSV cleanup pipeline

Merge CSV batches, normalize IDs and isolate invalid records with source line numbers.

**Python 3.10+ · Standard library** · Project milestone March 2026

## Run locally

From the repository directory, run

~~~sh
python cleanup.py
python -m unittest -v
~~~

## What to check

The second batch updates A1 to 86. Three IDs survive and two rows are rejected. Redirect stdout to a CSV to keep error messages separate. The last valid score for each ID wins.

## Data flow

```mermaid
flowchart LR
  A["Two CSV batches"] --> B["Normalize and merge"] --> C["Rows and exceptions"]
```

## Validation

The test retained three IDs and rejected two rows. A1 ended at 86.

## Design decision

Repeated IDs have different casing. Keys are normalized before the latest valid value replaces an earlier one.

## Next step

Provide configurable duplicate policies and a change report.

---

Standalone reconstruction using sample inputs. [Engineering portfolio](https://ryannguyen14-04.github.io/)
