#!/bin/bash
set -euo pipefail

source "$(dirname "${BASH_SOURCE[0]}")/config.sh"

mkdir -p "${SORT_BAM_DIR}"

for file in "${SAMPLE_BAM_DIR}"/*.bam; do
  [ -e "$file" ] || continue
  filename=$(basename "$file" .bam)
  ${SAMTOOLS} sort -o "${SORT_BAM_DIR}/${filename}_sorted.bam" "$file"
  ${SAMTOOLS} index "${SORT_BAM_DIR}/${filename}_sorted.bam"
done

for file in "${SORT_BAM_DIR}"/*.bam; do
  [ -e "$file" ] || continue
  ${IGVTOOLS} index "$file"
done
