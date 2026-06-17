# Samples & strains

Nanopore methylation analysis across **8 *Nannochloropsis* strains** from 4 species.  
**Primary focus:** *N. oceanica* NIES-2145 — TAG (triacylglycerol) overproduction experiments and *bta1l* knockout mutant.

## Strain panel

| # | Species | Strain ID | Code name | Role in this study |
|---|---------|-----------|-----------|-------------------|
| 1 | *N. granulata* | NBRC 102713 | `nanno_713` | Multi-species comparison |
| 2 | *N. salina* | NBRC 102719 | `nanno_719` | Multi-species comparison |
| 3 | *N. oceanica* | NBRC 102738 | `nanno_738` | *N. oceanica* outgroup |
| 4 | *N. gaditana* | NIES-2587 | `nanno_2587` | Multi-species comparison |
| 5 | *N. granulata* | NIES-2588 | `nanno_2588` | Multi-species comparison |
| 6 | *N. oceanica* | NIES-2146 | `nanno_2146` | Sibling strain of NIES-2145 |
| 7 | *N. oceanica* | **NIES-2145** | `nanno_2145` | **Central strain** — TAG production |
| 8 | *N. oceanica* | NIES-2145 *bta1l* | `nanno_2145-bta1l` | *bta1l* mutant of NIES-2145 |

### *N. oceanica* comparison set (genome-wide methylation)

The genome-wide summary figures (`clustering_methylation_pileup`, `mod_average_pileup`) compare these four strains:

| Sample label | Strain |
|--------------|--------|
| `N_oceanica_NIES2145` | Wild-type NIES-2145 |
| `N_oceanica_NIES2146` | NIES-2146 (sibling) |
| `N_oceanica_NIES2145_bta1l` | *bta1l* mutant |
| `N_oceanica_NBRC102738` | NBRC 102738 (*N. oceanica* reference) |

### Gene-level analysis (pipeline steps 04–06)

Methylation landscape and motif analysis target **LPAT** and **DGAT** gene families (TAG biosynthesis) in three merged BAM samples:

| Merged BAM | Strain(s) | Source runs |
|------------|-----------|-------------|
| `Nanoce_2145.bam` | NIES-2145 | r0039n, r0041n, r0043n |
| `Nanoce_2146.bam` | NIES-2146 | r0040n, r0042n |
| `Nanoce_2145_bta1l.bam` | NIES-2145 *bta1l* | r0037n, r0038n |

## Sequencing runs

| Run ID | Date | Genome ID | Strain |
|--------|------|-----------|--------|
| r0093 | 2025-10-22 | d0005 | nanno_2588-NIES2588 |
| r0092 | 2025-10-22 | d0004 | nanno_2587-NIES2587 |
| r0091 | 2025-10-22 | d0003 | nanno_738-NBRC102738 |
| r0090 | 2025-10-17 | d0002 | nanno_719-NBRC102719 |
| r0089 | 2025-10-17 | d0001 | nanno_713-NBRC102713 |
| r0043n | 2025-01-31 | d0007 | nanno_2145 |
| r0042n | 2025-01-30 | d0006 | nanno_2146 |
| r0041n | 2025-01-30 | d0007 | nanno_2145 |
| r0040n | 2025-01-29 | d0006 | nanno_2146 |
| r0039n | 2025-01-29 | d0007 | nanno_2145 |
| r0038n | 2025-01-29 | d0008 | nanno_2145-bta1l |
| r0037n | 2025-01-28 | d0008 | nanno_2145-bta1l |

## Modification types analyzed

| Type | Context | Notes |
|------|---------|-------|
| **6mA** | Genome-wide | Strong enrichment in exons |
| **4mC** | Genome-wide | Relatively uniform across regions |
| **5mC** | CpG, CpH | Higher in intergenic / downstream regions |

## Key observations

- **NIES-2145** and **NIES-2146** cluster together in hierarchical clustering of regional mean methylation; **NBRC 102738** forms a distinct branch.
- **6mA** shows the highest absolute levels and is markedly enriched in **exons** across all four *N. oceanica* strains.
- Gene-level plots (LPAT, DGAT, BTA1) reveal strain-specific methylation patterns at lipid-biosynthesis loci.
