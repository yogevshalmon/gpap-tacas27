#!/usr/bin/env bash
# Install gpap v0.3.1, the release of the paper's artifact, into the Python environment.
#
#   scripts/install_gpap.sh --no-engine    # gpap's Python only: enough for the tables, no GPU
#   scripts/install_gpap.sh                # and its engine, built for this machine's GPU
#   scripts/install_gpap.sh --arch 80      # the engine for another GPU (compute capability 8.0)
#
# This repository holds no copy of gpap. pip installs its Python from the release's commit; for the
# engine, the same commit is downloaded into .gpap/src (not committed) and built there by gpap's own
# script. That needs cmake, a C++17 compiler and triton
# (pip install -r eval/artifact/requirements-artifact.txt).
#
# The interpreter is $PYTHON, else .venv/bin/python, else python3.
set -euo pipefail

URL="https://github.com/yogevshalmon/gpap"
TAG="v0.3.1"
COMMIT="9bb462db81925f83c8df4f85276ad626b8c41568"      # what the tag names; checked below

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="${PYTHON:-}"
if [ -z "$PY" ]; then
    PY="$REPO/.venv/bin/python"; [ -x "$PY" ] || PY="$(command -v python3)"
fi

case "${1:-}" in
    -h|--help) sed -n '2,14p' "${BASH_SOURCE[0]}" | sed 's/^# \?//'; exit 0 ;;
    --no-engine)
        "$PY" -m pip install --no-deps "gpap @ git+$URL@$COMMIT"
        exit ;;
esac

SRC="${GPAP_HOME:-$REPO/.gpap}/src/gpap-$TAG"
[ -d "$SRC/.git" ] || git -c advice.detachedHead=false clone --quiet --depth 1 --branch "$TAG" "$URL" "$SRC"
[ "$(git -C "$SRC" rev-parse HEAD)" = "$COMMIT" ] || {
    echo "error: $SRC is not gpap $TAG ($COMMIT); delete it and run this again" >&2; exit 1; }
PYTHON="$PY" bash "$SRC/scripts/build_core.sh" --install "$@"
# --force-reinstall: a rebuild for another GPU has the same version number.
"$PY" -m pip install --no-deps --force-reinstall "$SRC"
