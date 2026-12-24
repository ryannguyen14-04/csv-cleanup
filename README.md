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

---

Standalone reconstruction using sample inputs. [More projects by Ryan Nguyen](https://github.com/ryannguyen14-04)
