#!/usr/bin/env bash
# Scaffold for `claude plugin eval --scaffold`. Copies the sample exports into the temporary workspace, so the
# agent never gets a path into this repository, where expected.md sits next to the inputs. Not verified.
set -euo pipefail
src="$(cd "$(dirname "$0")/../../../input" && pwd)"
mkdir -p input
cp "$src/campaigns.csv" "$src/campaigns-by-conversion-action.csv" input/
