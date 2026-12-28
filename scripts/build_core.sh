#!/usr/bin/env bash
# The evaluation's scripts build the engine by this name, as they did inside gpap's repository.
exec bash "$(dirname "${BASH_SOURCE[0]}")/install_gpap.sh" "$@"
