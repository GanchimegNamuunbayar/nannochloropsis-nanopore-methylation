#!/bin/bash
# Shared paths for pipeline shell scripts. Source from repo root after cd.

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DATA_DIR="${REPO_ROOT}/data"

RAW_DIR="${DATA_DIR}/raw/bam.d"
SAMPLE_BAM_DIR="${DATA_DIR}/sample/bam"
SORT_BAM_DIR="${DATA_DIR}/sample/sort_bam"
BED_DIR="${DATA_DIR}/sample/bed"

# Override via environment if tools are not on PATH
SAMTOOLS="${SAMTOOLS:-samtools}"
IGVTOOLS="${IGVTOOLS:-igvtools}"
MODKIT="${MODKIT:-modkit}"
