"""Shared paths for pipeline Python scripts."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"

RAW_DIR = DATA_DIR / "raw" / "bam.d"
SAMPLE_BAM_DIR = DATA_DIR / "sample" / "bam"
SORT_BAM_DIR = DATA_DIR / "sample" / "sort_bam"
BED_DIR = DATA_DIR / "sample" / "bed"
REF_GENOME = DATA_DIR / "ref" / "Nanoce_C018.fna"
QUERY_GENES_DIR = DATA_DIR / "query_genes"
SAMPLE_GENE_BED_DIR = DATA_DIR / "sample_gene_bed"
BLAST_DIR = DATA_DIR / "blast"

RESULTS_DIR = REPO_ROOT / "results"
VIS_METHYLATION_DIR = RESULTS_DIR / "methylation_landscape"
VIS_MOTIF_DIR = RESULTS_DIR / "motif_analysis"
