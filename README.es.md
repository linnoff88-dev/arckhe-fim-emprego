# El fin del empleo: ¿se equivoca el Foro Económico Mundial?

[![El fin del empleo](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-fim-emprego/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 **Guía:** https://linnoff88-dev.github.io/arckhe-fim-emprego/guia/es/

## Qué es

Un análisis abierto y un kit gratuito de ARCKHÉ AI. El Foro Económico Mundial prevé +89 millones de empleos hasta 2032, pero solo consultó a grandes empresas que ya existen. Aquí puedes ver qué deja fuera ese cálculo, qué dicen quienes desarrollan la IA, cómo se obtienen los resultados de las simulaciones de ARCKHÉ AI y cómo preparar tu Plan de Continuidad de la Vida (PCV) para cuidar tus ingresos y tu sentido de propósito. Está pensado para quienes viven de un salario o de su profesión y quieren saber qué hacer ahora. Para usarlo, basta con leer y pegar una instrucción en tu IA.

## Empieza aquí

1. Lee el análisis en [ANALISE.md](ANALISE.md) (texto de Nei Maldaner, 16/12/2026).
2. Pega la instrucción de [PROMPT.md](PROMPT.md) en tu IA y prepara tu plan.
3. O rellena a mano el modelo de [PCV.md](PCV.md).

`ANALISE.md`, `PCV.md` y `PROMPT.md` están en portugués.

## La tesis en una frase

> Les estamos preguntando a las empresas del pasado cuántos empleos piensan generar en el futuro, mientras que las empresas del futuro se están construyendo hoy para depender cada vez menos de sus empleados.

El análisis distingue entre hechos, opiniones y simulaciones.

## Qué hay en el repositorio

| Archivo | Qué es |
|---|---|
| `ANALISE.md` | El texto completo abarca lo que midió el Foro, los 6 puntos ciegos, las voces de la IA, los cálculos, quién tiene oportunidades, el sentido de la vida y el PCV |
| `PCV.md` | Modelo del Plan de Continuidad de la Vida (PCV) para rellenar |
| `PROMPT.md` | Instrucción para que la IA prepare tu PCV contigo |
| `simular.py` | Reproduce las tablas (Foro + simulaciones de ARCKHÉ AI) y muestra los cálculos |
| `pesquisa/vozes-da-ia.md` | Lo que dijeron Amodei, Altman, Musk, Hinton, Bengio, Suleyman, Huang, Ng, LeCun, Brynjolfsson y Acemoglu, con enlaces y grados de confianza |
| `fontes/` | Los dos estudios de ARCKHÉ AI Tech (15/12/2026) y el texto extraído |
| `guia/` | Página en PT, EN y ES (GitHub Pages) |
| `testes/` | Pruebas del simulador |

---

## Instalación técnica

Se requiere Python 3.10+ (solo la biblioteca estándar). Las pruebas se ejecutan con `pytest`.

```bash
git clone https://github.com/linnoff88-dev/arckhe-fim-emprego.git
cd fim-emprego
python3 simular.py --tudo                     # todas as tabelas
python3 simular.py --humanoide --horas-robo 100   # e se o robô der só 100 h úteis?
python3 simular.py --demanda --producao 20 --ganhos 50,100,300
python3 -m pytest -q testes                   # 8 testes: saldo do Fórum, 100→11, tabela de demanda, multiplicador, humanoide 400 h e 100 h, 490 vagas, CLI
```

El PDF oficial del Foro (345 páginas, 11 MB) se descarga por separado. Usa estos comandos para comprobar las cifras.

```bash
mkdir -p fontes/wef && curl -sL -o fontes/wef/foj.pdf https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2027.pdf
pdftotext -layout fontes/wef/foj.pdf fontes/wef/foj.txt
grep -n "1,568 unique\|89 million\|approximately 48%\|should not be extrapolated" fontes/wef/foj.txt
```

## El proceso, de principio a fin

🧠 = sesión con Nei · ⚙️ = script/temporizador · 🤖 = `claude -p` / agente

| # | Paso | Comando / qué ocurre | Quién |
|---|---|---|---|
| 1 | Estudio | Nei escribe los dos estudios de ARCKHÉ AI Tech (`fontes/*.pdf`) | 🧠 |
| 2 | Verificar las cifras del Foro | Descarga el PDF oficial y comprueba cada cifra con `grep` (bloque anterior) | 🧠 |
| 3 | Voces de la IA | Busca las declaraciones en la web y marca cada una como LIDO o SECUNDÁRIA en `pesquisa/vozes-da-ia.md`. Solo las marcadas como LIDO se usan en el vídeo y la guía | 🤖 |
| 4 | Análisis | `ANALISE.md` distingue entre hechos, opiniones y simulaciones | 🧠 |
| 5 | Simulador | `python3 simular.py --tudo` y `python3 -m pytest -q testes` | ⚙️ |
| 6 | Guía | `novo-guia.py fim-emprego` → cuerpo → `--monta` → `--idiomas`. Banners con Codex (`gerar-banner.sh`). `pronto-para-revisar.py` hasta obtener PRONTO. Revisión independiente | 🧠 ⚙️ 🤖 |
| 7 | Publicar la guía | commit + push (autor linnoff88-dev) → GitHub Pages | ⚙️ |
| 8 | Portal | Skill `atualiza-portal` (tarjeta en arckhe) | 🧠 |
| 9 | Shorts | Una ficha r7ex por tesis en `~/projetos/r7ex/edicoes/2026-12-16-fim-emprego-*`. `r7ex.py checar` + `plano`, luego `producao.py --add` | 🧠 🤖 |
| 10 | Avatar y montaje | Temporizador `r7ex-producao` → estudio de HeyGen → `fazer` → revisor → v3 → cola del canal | ⚙️ |
| 11 | Instagram y TikTok | Vídeo terminado → Metricool (marca arckhe.tds), mediante el monitor `continua` | ⚙️ |
| 12 | Vídeos en la guía | `guia-videos` (temporizador de 30 min) añade los shorts y el vídeo explicativo a la sección Vídeos | ⚙️ |

## Licencia

MIT. Contenido abierto y gratuito de ARCKHÉ AI.