#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
if [ ! -f .runtime/.sui-ready ]; then
    bash install.sh
    touch .runtime/.sui-ready
fi
exec bash run.sh "$@"
