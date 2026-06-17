#!/bin/bash
set -euo pipefail

source "$(dirname "${BASH_SOURCE[0]}")/config.sh"

mkdir -p "${SAMPLE_BAM_DIR}"

${SAMTOOLS} merge -o "${SAMPLE_BAM_DIR}/Nanoce_2145.bam" \
  "${RAW_DIR}/r0039n.bam" "${RAW_DIR}/r0041n.bam" "${RAW_DIR}/r0043n.bam"

${SAMTOOLS} merge -o "${SAMPLE_BAM_DIR}/Nanoce_2145_bta1l.bam" \
  "${RAW_DIR}/r0037n.bam" "${RAW_DIR}/r0038n.bam"

${SAMTOOLS} merge -o "${SAMPLE_BAM_DIR}/Nanoce_2146.bam" \
  "${RAW_DIR}/r0040n.bam" "${RAW_DIR}/r0042n.bam"
