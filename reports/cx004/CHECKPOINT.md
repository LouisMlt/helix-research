# CX-004 · Research checkpoint for the palbociclib comparison

**Analysis complete for review.** [Scientific report](scientific-report.md) · [Figure](../../results/cx004/cdk46.pdf) · [Exact effects](../../results/cx004/cdk46.tsv) · [Acquisition and coverage](schema.md).

The final human screen contains palbociclib in both backgrounds. The authors' threshold rejects its classification as a sensitizing hit in both. Trilaciclib crosses both cutoffs in H838. The two-run endpoint and absolute growth criterion remain unassessable. No new experimental or clinical validation. No exact mouse estimates recovered.

Research base at initiation was e76c94c790623c46cb79bc1fc3994c602c1c2caa. Subsequent public CX-003 integration is separate. This branch carries the original comparison, without mathematical branch changes. Assignment digest 4b50f26dca6f078ab954c0cfe6417ce0129d19b999fa1a7d4e6761845c7dab56. Frozen protocol 51ae3b124bf9bad7fbc7cee20aebd57e64781bcb, pre-outcome workbook inventory fabe8ade4f9aa7db4ffc889a4edcf776743035ff, extraction 7451c64fd20244178156abebedeab2094a184c76, figure fb5b1544a7d44005a4fb4204609ba6cab70ee817.

## Resume

```bash
git clone --branch cx004/palbociclib-response --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
sha256sum -c reports/cx004/SHA256SUMS
bash scripts/cx004.sh --fetch
sha256sum -c reports/cx004/SHA256SUMS
```

Use the pre-existing Python environment pinned in environment/requirements.txt. Run without --fetch to use the verified local workbook only. Two targeted tests pass. Offline extraction, checks and plotting used 1.58 CPU seconds and peak child RSS 85 MiB. Development and verification used an estimated under one CPU minute in total, without a session-wide CPU meter. The source ledger records 4.16 MB of measured HTTP traffic within the 40 MB budget. Network overhead and repository operations are unmetered. The CPU allowance is 900 seconds. No raw material is required in Git.

The unresolved inputs are individual paired concentrations, arm responses, valid growth-reference data and a precise definition of the published statistic. No reason to impute them or substitute another agent. Any follow-up belongs on this branch with fresh provenance.
