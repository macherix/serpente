#!/bin/sh
# Installa SERPENTE e lo avvia.
#   curl -fsSL https://raw.githubusercontent.com/macherix/serpente/main/install.sh | sh
# Funziona su Linux e macOS. Serve Python 3.9 o più recente.
# I progressi sono salvati su questo dispositivo: un dispositivo nuovo parte da zero.
set -e

REPO="${SERPENTE_REPO:-https://github.com/macherix/serpente}"
DIR="${XDG_DATA_HOME:-$HOME/.local/share}/serpente/app"
BIN="$HOME/.local/bin"

PY=""
for p in python3 python; do
    if command -v "$p" >/dev/null 2>&1 && "$p" -c 'import sys; sys.exit(sys.version_info < (3, 9))' 2>/dev/null; then
        PY="$p"; break
    fi
done
if [ -z "$PY" ]; then
    echo "Serve Python 3.9 o più recente. Installalo e riprova:"
    echo "  Debian/Ubuntu: sudo apt install python3 python3-venv"
    echo "  Arch/CachyOS:  sudo pacman -S python"
    echo "  macOS:         brew install python"
    exit 1
fi

echo "==> Installo SERPENTE in $DIR"
"$PY" -m venv "$DIR" || {
    echo "Non riesco a creare l'ambiente virtuale. Su Debian/Ubuntu: sudo apt install python3-venv"
    exit 1
}
"$DIR/bin/python" -m pip install --quiet --upgrade pip
"$DIR/bin/python" -m pip install --quiet --upgrade "serpente @ git+$REPO"

mkdir -p "$BIN"
ln -sf "$DIR/bin/serpente" "$BIN/serpente"

echo "==> Fatto! Da ora in poi per giocare scrivi: serpente"
case ":$PATH:" in
    *":$BIN:"*) ;;
    *) echo "   (se il comando non viene trovato, aggiungi $BIN al PATH o usa $BIN/serpente)" ;;
esac

# avvia subito il gioco, anche se lo script arriva da una pipe
if [ -t 1 ] && [ -r /dev/tty ]; then
    exec "$DIR/bin/serpente" </dev/tty
fi
