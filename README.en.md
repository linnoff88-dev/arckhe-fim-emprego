# The End of Employment: Is the World Economic Forum Wrong?

[![The End of Employment](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-fim-emprego/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 **Guide:** https://linnoff88-dev.github.io/arckhe-fim-emprego/guia/en/

## What It Is

An open analysis and a free kit from ARCKHÉ AI. The World Economic Forum projects a net gain of 89 million jobs by 2032, based on a survey limited to large, established companies. Here you’ll see what that estimate misses, what the people building AI are saying, how ARCKHÉ AI ran its simulations and did the math, and how to create your own Life Continuity Plan (PCV) for income and purpose. It’s for anyone who earns a living from a paycheck or a profession and wants to know what to do now. Just read along and paste a prompt into your AI tool.

## Start Here

`ANALISE.md`, `PCV.md`, and `PROMPT.md` are in Portuguese.

1. Read the analysis in [ANALISE.md](ANALISE.md) (written by Nei Maldaner, 16/12/2026).
2. Paste the prompt from [PROMPT.md](PROMPT.md) into your AI tool to build your plan.
3. Or fill out the [PCV.md](PCV.md) template by hand.

## The Thesis in One Sentence

> We’re asking the companies of the past how many jobs they intend to create in the future, while the companies of the future are being built today to rely on fewer and fewer employees.

The analysis distinguishes facts, opinions, and simulations.

## What’s in the Repository

| File | What It Contains |
|---|---|
| `ANALISE.md` | The full analysis covers what the Forum measured, the 6 blind spots, voices in AI, the calculations, who stands a chance, the meaning of life, and the PCV |
| `PCV.md` | A fill-in template for the Life Continuity Plan (PCV) |
| `PROMPT.md` | A prompt for your AI tool to build your PCV with you |
| `simular.py` | Recreates the tables (Forum data and ARCKHÉ AI simulations) and shows the calculations |
| `pesquisa/vozes-da-ia.md` | What Amodei, Altman, Musk, Hinton, Bengio, Suleyman, Huang, Ng, LeCun, Brynjolfsson, and Acemoglu said, with links and confidence ratings |
| `fontes/` | The two ARCKHÉ AI Tech studies (15/12/2026) and their extracted text |
| `guia/` | The guide in PT, EN, and ES (GitHub Pages) |
| `testes/` | Simulator tests |

---

## Technical Setup

The simulator requires Python 3.10+ and uses only the standard library. The tests use `pytest`.

```bash
git clone https://github.com/linnoff88-dev/arckhe-fim-emprego.git
cd fim-emprego
python3 simular.py --tudo                     # todas as tabelas
python3 simular.py --humanoide --horas-robo 100   # e se o robô der só 100 h úteis?
python3 simular.py --demanda --producao 20 --ganhos 50,100,300
python3 -m pytest -q testes                   # 8 testes: saldo do Fórum, 100→11, tabela de demanda, multiplicador, humanoide 400 h e 100 h, 490 vagas, CLI
```

The Forum’s official PDF (345 pages, 11 MB) is available from the Forum. To verify the numbers, run the following commands.

```bash
mkdir -p fontes/wef && curl -sL -o fontes/wef/foj.pdf https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2027.pdf
pdftotext -layout fontes/wef/foj.pdf fontes/wef/foj.txt
grep -n "1,568 unique\|89 million\|approximately 48%\|should not be extrapolated" fontes/wef/foj.txt
```

## The Process from Start to Finish

🧠 = session with Nei · ⚙️ = script/timer · 🤖 = `claude -p` / agent

| # | Step | Command / What Happens | Who |
|---|---|---|---|
| 1 | Research | Nei writes the two ARCKHÉ AI Tech studies (`fontes/*.pdf`) | 🧠 |
| 2 | Verify the Forum’s figures | Download the official PDF and check each figure with `grep` (see the code block above) | 🧠 |
| 3 | Voices in AI | Research the statements online and label each one `LIDO` (read firsthand) or `SECUNDÁRIA` (secondary source) in `pesquisa/vozes-da-ia.md`. Only statements marked `LIDO` go into the video and guide | 🤖 |
| 4 | Analysis | Distinguish facts, opinions, and simulations in `ANALISE.md` | 🧠 |
| 5 | Simulator | `python3 simular.py --tudo` and `python3 -m pytest -q testes` | ⚙️ |
| 6 | Guide | Run `novo-guia.py fim-emprego`, write the guide, then run `--monta` and `--idiomas`. Create banners with Codex (`gerar-banner.sh`), run `pronto-para-revisar.py` until it reports `PRONTO`, then get an independent review | 🧠 ⚙️ 🤖 |
| 7 | Publish the guide | Commit and push as linnoff88-dev to publish on GitHub Pages | ⚙️ |
| 8 | Portal | Use the `atualiza-portal` skill to add a card on arckhe | 🧠 |
| 9 | Shorts | Create one r7ex brief per thesis in `~/projetos/r7ex/edicoes/2026-12-16-fim-emprego-*`, run `r7ex.py checar` and `plano`, then run `producao.py --add` | 🧠 🤖 |
| 10 | Avatar and editing | The `r7ex-producao` timer runs the workflow from HeyGen Studio through `fazer`, review, and v3 to the channel queue | ⚙️ |
| 11 | Instagram and TikTok | The `continua` monitor routes the finished video through Metricool (arckhe.tds brand) | ⚙️ |
| 12 | Videos in the guide | `guia-videos` (30 min timer) adds the shorts and the explainer to the Videos section | ⚙️ |

## License

MIT. Free and open content from ARCKHÉ AI.