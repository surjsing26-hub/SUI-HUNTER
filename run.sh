#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
exec .runtime/bin/python main.py "$@"
