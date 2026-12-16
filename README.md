# O fim do emprego: o Fórum Econômico Mundial está errado?

[![O fim do emprego](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-fim-emprego/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 **Guia:** https://linnoff88-dev.github.io/arckhe-fim-emprego/guia/

## O que é

Uma análise aberta e um kit gratuito do ARCKHÉ AI. O Fórum Econômico Mundial prevê +89 milhões de empregos até 2032, mas ouviu só grandes empresas que já existem. Aqui você vê onde essa conta não enxerga, o que dizem as pessoas que constroem a IA, as simulações da ARCKHÉ AI com as contas abertas e um modelo para montar o seu Plano de Continuidade da Vida (renda e sentido). É para quem vive de salário ou de uma profissão e quer saber o que fazer agora. Para usar, basta ler e colar um pedido na sua IA.

## Comece aqui

1. Leia a análise: [ANALISE.md](ANALISE.md) (texto do Nei Maldaner, 16/12/2026).
2. Cole o pedido de [PROMPT.md](PROMPT.md) na sua IA e monte o seu plano.
3. Ou preencha à mão o modelo [PCV.md](PCV.md).

## A tese em uma frase

> Estamos perguntando às empresas do passado quantos empregos elas pretendem gerar no futuro, enquanto as empresas do futuro estão sendo construídas hoje para depender cada vez menos de empregados.

O que é fato, o que é opinião e o que é simulação está separado na análise.

## O que tem no repositório

| Arquivo | O que é |
|---|---|
| `ANALISE.md` | O texto completo: o que o Fórum mediu, os 6 pontos cegos, as vozes da IA, as contas, quem tem chance, o sentido da vida e o PCV |
| `PCV.md` | Modelo do Plano de Continuidade da Vida para preencher |
| `PROMPT.md` | Pedido para a IA montar o seu PCV com você |
| `simular.py` | Refaz as tabelas (Fórum + simulações ARCKHÉ AI) com as contas abertas |
| `pesquisa/vozes-da-ia.md` | O que disseram Amodei, Altman, Musk, Hinton, Bengio, Suleyman, Huang, Ng, LeCun, Brynjolfsson e Acemoglu, com link e grau de confiança |
| `fontes/` | Os dois estudos da ARCKHÉ AI Tech (15/12/2026) e o texto extraído |
| `guia/` | Página em PT, EN e ES (GitHub Pages) |
| `testes/` | Testes do simulador |

---

## Instalação técnica

Pré-requisito: Python 3.10+ (só biblioteca padrão). Testes com `pytest`.

```bash
git clone https://github.com/linnoff88-dev/arckhe-fim-emprego.git
cd fim-emprego
python3 simular.py --tudo                     # todas as tabelas
python3 simular.py --humanoide --horas-robo 100   # e se o robô der só 100 h úteis?
python3 simular.py --demanda --producao 20 --ganhos 50,100,300
python3 -m pytest -q testes                   # 8 testes: saldo do Fórum, 100→11, tabela de demanda, multiplicador, humanoide 400 h e 100 h, 490 vagas, CLI
```

O PDF oficial do Fórum (345 páginas, 11 MB) não vai no repositório. Para conferir os números:

```bash
mkdir -p fontes/wef && curl -sL -o fontes/wef/foj.pdf https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2027.pdf
pdftotext -layout fontes/wef/foj.pdf fontes/wef/foj.txt
grep -n "1,568 unique\|89 million\|approximately 48%\|should not be extrapolated" fontes/wef/foj.txt
```

## O processo, do início ao fim

🧠 = sessão com o Nei · ⚙️ = script/timer · 🤖 = `claude -p` / agente

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Estudo | Nei escreve os dois estudos ARCKHÉ AI Tech (`fontes/*.pdf`) | 🧠 |
| 2 | Conferir o Fórum | baixa o PDF oficial e confere cada número com `grep` (bloco acima) | 🧠 |
| 3 | Vozes da IA | pesquisa web das falas, cada uma marcada LIDO ou SECUNDÁRIA em `pesquisa/vozes-da-ia.md`; só LIDO vai para vídeo e guia | 🤖 |
| 4 | Análise | `ANALISE.md`: fato × opinião × simulação | 🧠 |
| 5 | Simulador | `python3 simular.py --tudo` e `python3 -m pytest -q testes` | ⚙️ |
| 6 | Guia | `novo-guia.py fim-emprego` → corpo → `--monta` → `--idiomas`; banners pelo Codex (`gerar-banner.sh`); `pronto-para-revisar.py` até PRONTO; revisor independente | 🧠 ⚙️ 🤖 |
| 7 | Publicar o guia | commit + push (autor linnoff88-dev) → GitHub Pages | ⚙️ |
| 8 | Portal | skill `atualiza-portal` (card no arckhe) | 🧠 |
| 9 | Shorts | uma ficha r7ex por tese em `~/projetos/r7ex/edicoes/2026-12-16-fim-emprego-*`; `r7ex.py checar` + `plano`; `producao.py --add` | 🧠 🤖 |
| 10 | Avatar e montagem | timer `r7ex-producao`: estúdio HeyGen → `fazer` → revisor → v3 → fila do canal | ⚙️ |
| 11 | Instagram e TikTok | vídeo pronto → Metricool (marca arckhe.tds), pelo vigia `continua` | ⚙️ |
| 12 | Vídeos no guia | `guia-videos` (timer 30 min) põe os shorts e o explicativo na seção Vídeos | ⚙️ |

## Licença

MIT. Conteúdo aberto e gratuito do ARCKHÉ AI.
