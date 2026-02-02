#!/bin/sh

echo "[*] Uninstalling Pyssword..."

rm -rf "$HOME/.local/pyssword"
rm -rf "$HOME/.local/share/pyssword"
rm -f  "$HOME/.local/bin/pyssword"

echo "[*] Removed Pyssword."

