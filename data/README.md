# Data directory

This folder holds **local sequencing data and intermediate files**. It is not tracked in git.

## Expected layout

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


## Sample metadata

See [docs/samples.md](../docs/samples.md) for run IDs and strain information.
