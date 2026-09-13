# Abell 2744 X-ray point-source catalog

`Abell2744_catalog.csv` contains 327 sources and 37 columns. A source is
included in the main catalog when it satisfies $\Delta C \geq 25$ in at least
one of the full (0.5--7 keV), soft (0.5--2 keV), or hard (2--7 keV) bands.

## Column definitions

| Column | Unit | Description |
| --- | --- | --- |
| `XID` | --- | Unique X-ray source identifier. |
| `RA`, `DEC` | deg | X-ray position in ICRS coordinates. |
| `OFFAXIS_ARCMIN` | arcmin | Off-axis angle relative to the exposure weighted mean aim point. |
| `POS_ERR_ARCSEC` | arcsec | 1-sigma X-ray positional uncertainty. |
| `FLAG_IN_ICM` | boolean | `True` for a source within 3 arcmin of the adopted ICM center. |
| `DELTA_C_BROAD`, `DELTA_C_SOFT`, `DELTA_C_HARD` | --- | Source-specific $\Delta C$ values in the full, soft, and hard bands. `BROAD` denotes the full band. |
| `F_DET`, `S_DET`, `H_DET` | boolean | Full-, soft-, and hard-band detection flags indicating $\Delta C \geq 25$. |
| `F_NET_COUNTS`, `S_NET_COUNTS`, `H_NET_COUNTS` | counts | Net counts for a detected band or the 90% confidence-level upper limit for an undetected band. |
| `F_NET_LO68`, `F_NET_HI68`, `S_NET_LO68`, `S_NET_HI68`, `H_NET_LO68`, `H_NET_HI68` | counts | 68% lower and upper bounds on net counts. These fields are blank for an undetected band. |
| `HR`, `HR_LO68`, `HR_HI68` | --- | Hardness ratio and its 68% lower and upper bounds. |
| `GAMMA`, `GAMMA_LO68`, `GAMMA_HI68` | --- | Effective photon index and its 68% lower and upper bounds. Bounds are blank when $\Gamma=1.4$ is fixed or when the corresponding bound is unconstrained. |
| `F_FLUX`, `S_FLUX`, `H_FLUX` | erg cm^-2 s^-1 | Observed flux for a detected band or the 90% confidence-level upper limit for an undetected band. |
| `F_FLUX_LO68`, `F_FLUX_HI68`, `S_FLUX_LO68`, `S_FLUX_HI68`, `H_FLUX_LO68`, `H_FLUX_HI68` | erg cm^-2 s^-1 | 68% lower and upper bounds on the observed flux. These fields are blank for an undetected band. |
| `W/DOF` | --- | W statistic divided by the number of degrees of freedom for an absorbed power-law fit. |

The prefixes `F`, `S`, and `H` denote the full, soft, and hard bands,
respectively. Blank entries are represented by empty CSV fields.

