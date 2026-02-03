#!/bin/bash
set -e

echo "Starting PBJ Weekend Contract Crisis Analysis..."

# Workdir should be /home/joshbot/PAYROLL_BOT
# But we run inside the vault
# The vault command is provided in instructions

STUDY_DIR="/home/joshbot/PAYROLL_BOT/studies/weekend-contract-crisis-2026-02-03"

# Run Data Prep
docker run --rm \
  --network none \
  -v "/home/joshbot/PAYROLL_BOT/ProcessedData/Data:/data:ro" \
  -v "${STUDY_DIR}:/study" \
  pbj-analysis-vault \
  python3 /study/04-analysis/scripts/data_prep.py

# Run Descriptive Stats
docker run --rm \
  --network none \
  -v "/home/joshbot/PAYROLL_BOT/ProcessedData/Data:/data:ro" \
  -v "${STUDY_DIR}:/study" \
  pbj-analysis-vault \
  python3 /study/04-analysis/scripts/descriptive_stats.py

# Run Primary Analysis
docker run --rm \
  --network none \
  -v "/home/joshbot/PAYROLL_BOT/ProcessedData/Data:/data:ro" \
  -v "${STUDY_DIR}:/study" \
  pbj-analysis-vault \
  python3 /study/04-analysis/scripts/weekend_analysis.py

# Run Sensitivity
docker run --rm \
  --network none \
  -v "/home/joshbot/PAYROLL_BOT/ProcessedData/Data:/data:ro" \
  -v "${STUDY_DIR}:/study" \
  pbj-analysis-vault \
  python3 /study/04-analysis/scripts/sensitivity.py

echo "Analysis complete. Results in ${STUDY_DIR}/04-analysis/outputs/"
