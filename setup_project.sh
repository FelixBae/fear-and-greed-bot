#!/usr/bin/env bash
set -e

if ! command -v uv >/dev/null 2>&1; then
    echo "'uv' is not installed"
    echo "Please install it first: https://github.com/astral-sh/uv"
    exit 1
fi

if [ -d ".venv" ]; then
    rm -rf .venv
fi

uv venv
uv sync

source .venv/bin/activate

echo "Setup complete!"