#!/usr/bin/env bash
set -eu
package_dir="$(cd -- "$(dirname -- "$0")" && pwd)"
exec "${PYTHON:-python3}" -B "$package_dir/manage_install.py" uninstall "$@"
