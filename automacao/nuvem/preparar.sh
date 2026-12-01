#!/usr/bin/env bash
# tipo: script
# atualizado: 2026-12-01
# Prepara uma sessão do Claude Code na nuvem (claude.ai/code) para rodar os scripts do cérebro.
# Roda sozinho no início de cada sessão (hook SessionStart em .claude/settings.json).
# No Mac não faz nada: só age quando a variável MP7_CONFIG_B64 existe (ela só existe no ambiente da nuvem).
# Nunca mostra valor de chave. Não sobrescreve arquivo que já existe.
set -u
[ -n "${MP7_CONFIG_B64:-}" ] || exit 0

mkdir -p "$HOME/.config"
tmp="$(mktemp -d)"
if printf '%s' "$MP7_CONFIG_B64" | base64 -d > "$tmp/c.tgz" 2>/dev/null && tar -xzf "$tmp/c.tgz" -C "$tmp" 2>/dev/null; then
  # copia só o que ainda não existe em ~/.config
  (cd "$tmp/config" && find . -type f) | while read -r f; do
    dest="$HOME/.config/${f#./}"
    if [ ! -e "$dest" ]; then
      mkdir -p "$(dirname "$dest")"
      cp "$tmp/config/$f" "$dest"
      chmod 600 "$dest"
    fi
  done
  echo "nuvem: chaves do cérebro prontas em ~/.config ($(cd "$tmp/config" && find . -type f | wc -l | tr -d ' ') arquivos)"
else
  echo "nuvem: MP7_CONFIG_B64 inválida; gere de novo no Mac com automacao/nuvem/gerar-chaves.py"
fi
rm -rf "$tmp"
exit 0
