#!/usr/bin/env bash
# Idempotent Cloud Agent install for the A*A platform.
#
# The repository ships no compiled application; "running the app" means
# validating that the portable AI-agent artifacts load and resolve correctly.
# This script therefore installs the single runtime dependency (PyYAML) and
# then runs the platform validation harness so the environment build is
# verified end to end and future agents boot from a confirmed-good snapshot.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Ensure PyYAML is available for the validation harness.
if ! python3 -c "import yaml" >/dev/null 2>&1; then
  python3 -m pip install --user --break-system-packages pyyaml
fi

# Validate that the A*A platform artifacts are structurally sound.
python3 "${SCRIPT_DIR}/validate_platform.py"
