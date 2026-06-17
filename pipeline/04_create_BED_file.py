#!/usr/bin/env python3

import glob
import os

import pandas as pd

from config import BED_DIR, BLAST_DIR, SAMPLE_GENE_BED_DIR


def parse_blast_result(filename):
    with open(filename, "r") as file:
        first_line = file.readline().strip()
    columns = first_line.split("\t")
    chrom = columns[1]
    col9, col10 = int(columns[8]), int(columns[9])
    return chrom, min(col9, col10), max(col9, col10)


BED_colnames = [
    "chrom", "start_position", "end_position", "base_code", "score", "strand",
    "start_position2", "end_position2", "color", "Nvalid_cov", "percent_modified",
    "Nmod", "Ncanonical", "Nother_mod", "Ndelete", "Nfail", "Ndiff", "Nnocall",
]

sample_dfs = {
    "NIES_2145": pd.read_csv(
        BED_DIR / "Nanoce_2145_sorted.bed", sep="\t", header=None, names=BED_colnames
    ),
    "NIES_2146": pd.read_csv(
        BED_DIR / "Nanoce_2146_sorted.bed", sep="\t", header=None, names=BED_colnames
    ),
    "NIES_2145_bta1l": pd.read_csv(
        BED_DIR / "Nanoce_2145_bta1l_sorted.bed", sep="\t", header=None, names=BED_colnames
    ),
}

gene_coords = {}
blast_files = glob.glob(str(BLAST_DIR / "*_blast.txt"))

for blast_file in blast_files:
    gene_name = os.path.basename(blast_file).replace("_blast.txt", "")
    chrom, start, end = parse_blast_result(blast_file)
    gene_coords[gene_name] = {"chrom": chrom, "start": start, "end": end}
    print(f"Loaded {gene_name}: {chrom}:{start}-{end}")

SAMPLE_GENE_BED_DIR.mkdir(parents=True, exist_ok=True)

for sample_name, df in sample_dfs.items():
    for gene_name, coords in gene_coords.items():
        filtered_df = df[
            (df["chrom"] == coords["chrom"])
            & (df["start_position"] >= coords["start"])
            & (df["end_position"] <= coords["end"])
        ].reset_index(drop=True)

        bed_path = SAMPLE_GENE_BED_DIR / f"{sample_name}_{gene_name}.bed"
        filtered_df.to_csv(bed_path, sep="\t", index=False, header=False)

print(f"Processed {len(gene_coords)} genes for {len(sample_dfs)} samples")
