# Canal — fim-emprego-forum (só acrescentar; nunca reescrever)

Conhecimento do projeto que a compactação perde: fatos descobertos, aprendizados, glossário, armadilhas, onde estão as coisas.
Não é estado da tarefa (isso vai em state/plan/progress). Preencha cedo — o hook avisa na faixa 1 (~50% do contexto).

Formato: `- AAAA-MM-DD HH:MM · fato|aprendizado|glossário|armadilha · texto`


## 16/12/2026 ~04h — checkpoint (faixa 1)
- Repo: ~/projetos/fim-emprego (linnoff88-dev/fim-emprego, público, main). 1º commit = kit sem guia. Autor linnoff88-dev.
- Fontes: fontes/*.pdf (estudos ARCKHÉ AI 15/12); PDF oficial WEF em fontes/wef/ (gitignored) + foj.txt. Confirmado no primário: 1.568 empresas, 500+ func., ~48% do emprego mundial, "should not be extrapolated", IA 19/18 mi "net close to zero", Fig 5.11 22%+16%=38%.
- Pesquisa vozes: pesquisa/vozes-da-ia.md (LIDO × SECUNDÁRIA). Só LIDO no guia/vídeo. Musk "10 a 20 anos" conferido (Fortune 19/01/2026).
- Kit: simular.py + testes (8 passam), ANALISE.md, PCV.md, PROMPT.md, README (processo 12 passos).
- Guia: corpo em ~/projetos/output/fim-emprego-guia/corpo.pt.html (+FOCO.md); novo-guia.py --monta/--idiomas feitos (PT/EN/ES). Imagens: guia/assets (banners 6 ok, quem 3, q 4, hero.jpg). Fotos via ferramentas/gerar-foto.sh (Codex).
- Armadilha: chromium snap trava em headless (processo fica preso). Usar playwright headless_shell de ~/.cache/ms-playwright.
- Shorts r7ex: ~/projetos/r7ex/edicoes/2026-12-16-fim-emprego-{forum-passado,vaga-nunca-abre,aprender-ia,sentido-vida}; checar OK; crítico `plano` rodando em logs/planos.log. fila: lives11 (padrão assumido; pergunta ao Nei pendente sobre "todos canais").
- Falta: validador PRONTO, prints, revisor independente, push guia + Pages, portal (atualiza-portal), producao.py --add (APROVADO_HEYGEN), Metricool arckhe.tds pós-vídeo via continua, guia-videos produzir.py.

## 16/12/2026 ~03:30 — fim da fase 1
- Guia no ar (PT/EN/ES 200), pronto-para-revisar PRONTO, revisor PT 8 (aprovado, 2 defeitos corrigidos), EN 9, ES 9.
- 4 shorts aprovados no crítico (8.0/7.7/8.0/7.7) e na produção r7ex (fila lives11).
- continua: fim-emprego-portal (msg 4055), fim-emprego-metricool (msg 4056); guia-videos explicativo+promocional (msg 4054).
