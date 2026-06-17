# Nanno — *Nannochloropsis* DNA methylation analysis

Oxford Nanopore sequencing–based analysis of **6mA, 4mC, and 5mC methylation** across **8 *Nannochloropsis* strains** (4 species). The project compares genome-wide modification patterns and gene-level methylation at **LPAT / DGAT** loci involved in triacylglycerol (TAG) biosynthesis.

**Central strain:** *Nannochloropsis oceanica* **NIES-2145** — used in TAG overproduction experiments, compared with sibling strain NIES-2146, *bta1l* knockout mutant, and other species.

## Strains analyzed

| Species | Strain | Role |
|---------|--------|------|
| *N. oceanica* | **NIES-2145** | Primary — TAG production strain |
| *N. oceanica* | NIES-2145 *bta1l* | *bta1l* gene knockout mutant |
| *N. oceanica* | NIES-2146 | Sibling comparison |
| *N. oceanica* | NBRC 102738 | *N. oceanica* reference / outgroup |
| *N. gaditana* | NIES-2587 | Cross-species panel |
| *N. granulata* | NBRC 102713, NIES-2588 | Cross-species panel |
| *N. salina* | NBRC 102719 | Cross-species panel |

Full run IDs, merged BAM mappings, and modification types → [docs/samples.md](docs/samples.md).

## Highlights

- End-to-end pipeline: Dorado BAM → modkit pileup → gene-level BED → visualization
- **LPAT** and **DGAT** gene families targeted for TAG-pathway methylation profiling
- CWL workflow for BLAST-based gene coordinate extraction
- Genome-wide comparison of 4 *N. oceanica* strains reveals exon-enriched **6mA** and distinct clustering of NIES-2145 / NIES-2146 vs. NBRC 102738

## Example results

### Genome-wide methylation (*N. oceanica*)

| Regional mean methylation | Hierarchical clustering |
|:---:|:---:|
| ![Mean methylation by region](docs/figures/mod_average_pileup.png) | ![Clustering heatmap](docs/figures/clustering_methylation_pileup.png) |

**6mA** is strongly enriched in exons (top-right panel). NIES-2145 and NIES-2146 cluster together; NBRC 102738 is an outlier.

### Assembly QC & gene-level

| Dinucleotide PCA | Sequencing depth |
|:---:|:---:|
| ![Dinucleotide PCA](docs/figures/dinucleotide-PCA.png) | ![Depth per assembly](docs/figures/depth-per-assembly.png) |

| LPAT1 methylation | Contig-average methylation |
|:---:|:---:|
| ![LPAT1 methylation](docs/figures/LPAT1-methylation.png) | ![Contig methylation](docs/figures/contig-average-methylation.png) |

## Repository structure

```
nanno/
├── pipeline/              # Analysis scripts (run in order 01 → 06)
├── workflows/             # CWL BLAST workflow + input YAML
├── notebooks/             # Local Jupyter notebooks (gitignored, large outputs)
├── docs/
│   ├── samples.md         # Strain panel, runs, key observations
│   └── figures/           # Curated figures for this README
├── data/                  # Local sequencing data (gitignored)
└── results/               # Analysis outputs (gitignored)
```

### `data/` — local inputs (not in git)

```
data/
├── raw/bam.d/          # Per-run Dorado BAM files (r0037n.bam, …)
├── sample/
│   ├── bam/            # Merged sample BAMs (step 01)
│   ├── sort_bam/       # Sorted & indexed BAMs (step 02)
│   └── bed/            # modkit pileup BED files (step 03)
├── ref/                # Reference genome (e.g. Nanoce_C018.fna)
├── query_genes/        # Gene sequences for BLAST (LPAT1.fna, …)
├── blast/              # BLAST results (*_blast.txt)
├── sample_gene_bed/    # Per-gene methylation BED (step 04)
└── assemblies/         # Genome assemblies (optional, large)
```

### `results/` — local outputs (not in git)

```
results/
├── genome-wide/          # Clustering, regional means, PCA, motif summaries
├── assembly/             # Depth, composition, QC
├── genes/                # LPAT, DGAT, BTA1, strain panels, basecalling-prob
├── methylation_landscape/  # Output of pipeline/05
└── motif_analysis/         # Output of pipeline/06
```

Curated figures shown above are copied to `docs/figures/` for GitHub display.

## Pipeline

| Step | Script | Description |
|------|--------|-------------|
| 01 | `pipeline/01_merge_sample_BAM.sh` | Merge replicate BAMs per strain |
| 02 | `pipeline/02_prep_sample_BAM.sh` | Sort, index, and IGV-index BAMs |
| 03 | `pipeline/03_BAMtoBED.sh` | modkit pileup → whole-genome BED |
| 04 | `pipeline/04_create_BED_file.py` | Extract per-gene BED from BLAST coords |
| 05 | `pipeline/05_visualize_methylation_landscape.py` | Gene-level methylation plots |
| 06 | `pipeline/06_baseinfo_motif_analysis.py` | Motif context & dinucleotide analysis |

### Prerequisites

- [samtools](http://www.htslib.org/)
- [IGV tools](https://igv.org/doc/igvtools/)
- [modkit](https://github.com/nanoporetech/modkit)
- [bedtools](https://bedtools.readthedocs.io/) (step 06)
- [BLAST+](https://blast.ncbi.nlm.nih.gov/) + [cwltool](https://github.com/common-workflow-language/cwltool) (gene coordinate step)
- Python 3.10+ (`pip install -r requirements.txt`)

Tool paths can be overridden via environment variables:

```bash
export SAMTOOLS=samtools
export IGVTOOLS=igvtools
export MODKIT=modkit
```

### Quick start

1. Place Dorado BAM files in `data/raw/bam.d/` (see [docs/samples.md](docs/samples.md))
2. Add reference genome to `data/ref/` and query sequences to `data/query_genes/`
3. Run BLAST workflow to obtain gene coordinates:

   ```bash
   cwltool workflows/blast.cwl workflows/LPAT_C018.yaml
   ```

4. Execute pipeline steps in order:

   ```bash
   bash pipeline/01_merge_sample_BAM.sh
   bash pipeline/02_prep_sample_BAM.sh
   bash pipeline/03_BAMtoBED.sh
   python pipeline/04_create_BED_file.py
   python pipeline/05_visualize_methylation_landscape.py
   python pipeline/06_baseinfo_motif_analysis.py
   ```

## Data policy

Sequencing reads, assemblies, and intermediate files are **not included** in this repository. Place local data under `data/` and outputs under `results/` as shown above.

## License

MIT — see [LICENSE](LICENSE).
