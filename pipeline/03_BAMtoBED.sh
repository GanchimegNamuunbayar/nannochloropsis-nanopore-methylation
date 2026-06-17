#!/bin/bash
set -euo pipefail

source "$(dirname "${BASH_SOURCE[0]}")/config.sh"

mkdir -p "${BED_DIR}"

for file in "${SORT_BAM_DIR}"/*.bam; do
  [ -e "$file" ] || continue
  filename=$(basename "$file" .bam)
  ${MODKIT} pileup "$file" "${BED_DIR}/${filename}.bed"
done
