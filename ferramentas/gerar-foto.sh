#!/usr/bin/env bash
# gerar-foto.sh <saida-sem-extensao> "<cena>"  — foto 3:2 sem texto para o guia, pelo Codex image_gen (assinatura).
# Saída: guia/assets/<saida>.jpg (760 px). Regra V18 do arckhe-design: publicidade de impacto, luz de estúdio, sem banho âmbar.
set -euo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
SAIDA="$1"; CENA="$2"
PNG="$RAIZ/guia/assets/$SAIDA.png"; JPG="$RAIZ/guia/assets/$SAIDA.jpg"
mkdir -p "$RAIZ/guia/assets" "$RAIZ/logs"; rm -f "$PNG"
PROMPT="Use a ferramenta image_gen para criar UMA imagem e salve exatamente em guia/assets/$SAIDA.png (PNG, proporção 3:2, paisagem).
Cena: $CENA.
Estilo (regra V18 do kit arckhe-design): fotografia publicitária de tecnologia de impacto, fotorrealista, um herói grande e nítido, luz de estúdio limpa e forte com contraluz (rim light), alto contraste, pretos profundos, cor viva do tema (azul, ciano, verde, magenta ou branco), amarelo só como pequeno acento. Proibido: cena lavada de âmbar/laranja/sépia, luz de abajur, granulado, tom envelhecido.
SEM NENHUM TEXTO, letra, número, logotipo ou marca d'água na imagem (serve para 3 idiomas). Pessoas adultas comuns e brasileiras, diversas, roupas atuais.
Não escreva nenhum outro arquivo. No fim, responda só OK."
( cd "$RAIZ" && printf '%s' "$PROMPT" | timeout 600 codex exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox >"$RAIZ/logs/foto-$SAIDA.log" 2>&1 ) || true
[ -s "$PNG" ] || { echo "[foto] falhou: $SAIDA (veja logs/foto-$SAIDA.log)"; exit 1; }
ffmpeg -y -loglevel error -i "$PNG" -vf "scale=760:-1" -q:v 4 "$JPG" && rm -f "$PNG"
echo "[foto] ok -> $JPG"
