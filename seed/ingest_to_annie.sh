#!/usr/bin/env bash
# Ingest the seeded president markdown files into Annie (us_presidents domain).
# Run on the Linode after seed_presidents.py has been run.
#
# Usage (on Linode):
#   cd /opt/presidents
#   bash seed/ingest_to_annie.sh

set -euo pipefail

ANNIE_URL="${ANNIE_URL:-http://localhost:8403}"
DOMAIN="us_presidents"
MD_DIR="/opt/noted/tools/doc/knowledge_base/us_presidents/markdown"

# Fall back to local dir if running from dev machine
if [[ ! -d "$MD_DIR" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  MD_DIR="$(realpath "${SCRIPT_DIR}/../../../doc/knowledge_base/us_presidents/markdown")"
fi

echo "==> Ingesting ${DOMAIN} from ${MD_DIR}"
echo "    Annie URL: ${ANNIE_URL}"

# Check Annie is reachable
curl -sf "${ANNIE_URL}/health" > /dev/null || {
  echo "ERROR: Annie not reachable at ${ANNIE_URL}"
  exit 1
}

# Ingest via Annie rebuild endpoint
response=$(curl -sf -X POST "${ANNIE_URL}/api/kb/rebuild" \
  -H "Content-Type: application/json" \
  -d "{\"domain\": \"${DOMAIN}\"}")

echo "Annie response: ${response}"
echo ""
echo "==> Ingest triggered. Check Annie logs for progress."
echo "    Then test with:"
echo "    curl -s -X POST ${ANNIE_URL}/api/kb/query \\"
echo "      -H 'Content-Type: application/json' \\"
echo "      -d '{\"question\": \"What did Reagan do about the Cold War?\", \"domain\": \"us_presidents\"}'"
