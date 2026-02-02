#!/bin/sh
set -e

INSTALL_DIR="$HOME/.local/pyssword"
BIN_DIR="$HOME/.local/bin"
DATA_DIR="$HOME/.local/share/pyssword"

echo "[*] Installing Pyssword..."

mkdir -p "$INSTALL_DIR" "$BIN_DIR" "$DATA_DIR"

cp -r ./* "$INSTALL_DIR"

cat > "$BIN_DIR/pyssword" << EOF
#!/usr/bin/env python3
import sys
sys.path.insert(0, "$INSTALL_DIR")

from main import main
main()
EOF

chmod +x "$BIN_DIR/pyssword"

# PATH check
if ! echo "$PATH" | grep -q "$HOME/.local/bin"; then
    echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$HOME/.bashrc"
    echo "[*] Added ~/.local/bin to PATH (reload shell)"
fi

echo "[*] Installed. Run with: pyssword"

