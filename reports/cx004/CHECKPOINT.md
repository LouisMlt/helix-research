# CX-004 checkpoint

The base is research at e76c94c790623c46cb79bc1fc3994c602c1c2caa. Work is isolated on cx004/palbociclib-response. The separate mathematical branch at 76b160f42749b4ec25c511a271e92acffd82c6bf and the original manuscript are outside this comparison.

The [retrospective protocol](protocol.md) is frozen before access to the Fu outcome tables. No source download yet. Next inspect the final supplement, using bounded public requests and a transfer ledger. Record the workbook inventory and run/dose eligibility before inspecting response values. Prefer stable, public URLs and never commit third-party raw files. The cumulative source allowance is 40,000,000 bytes including failed measurable transfers and 900 CPU seconds. No GPU or new costs. Preserve scientific progress on this branch and verify its remote head after each push.

The [final workbook inventory](schema.md) and [request ledger](access.tsv) are now complete. Both human tables are aggregate-only. Each contains the named drug. Next extract the prespecified labels and audit the direction against the known controls, retaining exact workbook precision. No reconstruction of missing replicates, clinical inference or reranking. To recover the workbook join the two archived byte ranges in increasing order and extract only the last XLSX after checking the hashes.

Published effects extracted from the final workbook with the original numeric strings. See results/cx004/cdk46.tsv and orientation.tsv. Both prespecified palbociclib effects point toward sensitization. Neither meets the authors' dual threshold. The H838 class hit is trilaciclib. The original run-level criterion is unassessable. Rebuild with python3 -m src.cx004 --fetch and run python3 -m unittest discover -s tests -p test_cx004.py -v. Next add the aggregate comparison figure and report. Two tests passed.

The aggregate [figure](../../results/cx004/cdk46.pdf) is ready. It contains two separate panels for the two backgrounds, no inferred doses or error bars. Rebuild with bash scripts/cx004.sh --fetch on a fresh checkout. Next finalize the scientific interpretation and check the exported materials.
