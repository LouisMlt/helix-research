# Data provenance

[Manifest](manifest.tsv) records exact endpoints, byte lengths and SHA-256 digests for the six inputs retrieved on 13 December 2026. Run `bash scripts/fetch_data.sh` from the repository root to populate build/raw. Only model constants and a list of gene symbols are embedded here.

|Input|Origin and use|
|---|---|
|counts.gz, samples|[GSE157715](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157715), Mueller et al. Integer counts and GSM SOFT metadata for all 15 mouse libraries.|
|genes|[Mouse Genome Informatics](https://www.informatics.jax.org/), MRK_ENSEMBL.rpt. Symbol to stable ID mapping. GEO and MGI source redistribution permissions remain unverified.|
|models.zip|Jeremy Grignard, [Zenodo 6405774](https://doi.org/10.5281/zenodo.6405774), CC BY 4.0. [Published model](https://doi.org/10.1371/journal.pcbi.1010236). Numeric parameters transcribed in cdtp.json from models/ode_xpp/model_cdt_p_ode.xpp. Equations implemented in Python and extended with dimensionless multipliers.|
|tables.zip|[PMC8968030](https://pmc.ncbi.nlm.nih.gov/articles/PMC8968030/), CC BY. Europe PMC supplement, Tables 3–6.|
|human|[UniProt Q68EN5](https://www.uniprot.org/uniprotkb/Q68EN5/entry), CC BY 4.0. Human MATCAP1 sequence position checks.|

Live database responses and ZIP packaging can change. If a digest fails, use a matching archived copy or review the new release, mapping and result differences in a separate change. Keep the original digests intact for historical reproduction. The manifest alone cannot guarantee future availability.
