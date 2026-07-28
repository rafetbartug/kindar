#!/usr/bin/env bash
set -euo pipefail

PI_USER="${PI_USER:-rbb}"
PI_HOST="${PI_HOST:-kindar.local}"
PI_PATH="${PI_PATH:-/home/rbb/kindar}"

REMOTE="${PI_USER}@${PI_HOST}"
REMOTE_PYTHON="${PI_PATH}/.venv/bin/python"

echo "Deploying Kindar to ${REMOTE}:${PI_PATH}..."

echo "Checking SSH connection..."
ssh \
  -o ConnectTimeout=10 \
  -o ServerAliveInterval=15 \
  -o ServerAliveCountMax=3 \
  "${REMOTE}" \
  "echo 'SSH connection successful.'"

echo "Creating remote directories..."
ssh "${REMOTE}" "mkdir -p \
  '${PI_PATH}/core/storage' \
  '${PI_PATH}/core/documents' \
  '${PI_PATH}/ui' \
  '${PI_PATH}/storage' \
  '${PI_PATH}/state' \
  '${PI_PATH}/display' \
  '${PI_PATH}/library' \
  '${PI_PATH}/cache' \
  '${PI_PATH}/logs'"

echo "Synchronizing project files..."
rsync -avz \
  --delete \
  --exclude '.git/' \
  --exclude '.venv/' \
  --exclude '.venv-old/' \
  --exclude '__pycache__/' \
  --exclude '*.pyc' \
  --exclude '.DS_Store' \
  --exclude 'cache/' \
  --exclude 'logs/' \
  --exclude 'state/' \
  --exclude 'library/books/' \
  --exclude 'library/manga/' \
  ./ "${REMOTE}:${PI_PATH}/"

echo "Checking remote virtual environment..."
ssh "${REMOTE}" "
  if [ ! -x '${REMOTE_PYTHON}' ]; then
    echo 'ERROR: Python virtual environment not found at ${REMOTE_PYTHON}'
    echo 'Create it with:'
    echo '  cd ${PI_PATH}'
    echo '  python3 -m venv --system-site-packages .venv'
    exit 1
  fi
"

echo "Running Python syntax check..."
ssh "${REMOTE}" "
  cd '${PI_PATH}'
  '${REMOTE_PYTHON}' -m compileall -q \
    main.py \
    core \
    ui \
    storage \
    display \
    library
"

echo "Running import smoke test..."
ssh "${REMOTE}" "
  cd '${PI_PATH}'
  KINDAR_DISPLAY=terminal '${REMOTE_PYTHON}' -c '
import main
from core.documents.factory import create_document
from display.terminal_display import TerminalDisplay
print(\"Import smoke test passed.\")
'
"

echo "Running test suite..."
ssh "${REMOTE}" "
  cd '${PI_PATH}'
  if '${REMOTE_PYTHON}' -c 'import pytest' >/dev/null 2>&1; then
    '${REMOTE_PYTHON}' -m pytest -q
  else
    echo 'pytest is not installed; skipping test suite.'
  fi
"

echo "Cleaning remote Python cache..."
ssh "${REMOTE}" "
  cd '${PI_PATH}'
  find . \
    -type d \
    -name '__pycache__' \
    -prune \
    -exec rm -rf '{}' +
  find . \
    -type f \
    -name '*.pyc' \
    -delete
"

echo
echo "Deployment completed successfully."
echo
echo "Run in terminal mode:"
echo "  ssh ${REMOTE}"
echo "  cd ${PI_PATH}"
echo "  source .venv/bin/activate"
echo "  KINDAR_DISPLAY=terminal python main.py"
echo
echo "Run on the e-ink display:"
echo "  ssh ${REMOTE}"
echo "  cd ${PI_PATH}"
echo "  source .venv/bin/activate"
echo "  KINDAR_DISPLAY=eink python main.py"