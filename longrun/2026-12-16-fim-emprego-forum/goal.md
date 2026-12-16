# Goal — fim-emprego-forum

- **Início:** 2026-12-16 02:56 · **Agente:** Claude (sessão interativa)
- **Tetos:** tempo 8 h de sessão · render/avatar fora da sessão (timer r7ex-producao)

## Resultado
Repo `linnoff88-dev/fim-emprego` público com análise + kit (simulador e PCV) + guia PT/EN/ES no Pages, card no portal, e shorts r7ex na produção com destino YouTube (lives11) + Instagram/TikTok arckhe.tds.

## Critérios de pronto (verificáveis)

**Função**
- [ ] `python3 simular.py --tudo` → reproduz as tabelas dos PDFs (100→56→26→11; 125/100/75/50/25/15 mi; R$ 27,27 × R$ 8,75)
- [ ] `python3 -m pytest -q testes` → todos passam (≥ 6 testes)
- [ ] `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/fim-emprego` → PRONTO (PT/EN/ES)
- [ ] `curl -s -o /dev/null -w "%{http_code}" https://linnoff88-dev.github.io/arckhe-fim-emprego/guia/` (e /en/, /es/) → 200
- [ ] `grep -c fim-emprego ~/projetos/portal/src/data/*.ts` → ≥ 1 e push do portal no origin
- [ ] `python3 ~/projetos/r7ex/r7ex.py checar <edição>` → passa, para cada short; `producao.py --status` lista todos

**Regressão**
- [ ] revisor independente aprovou o guia PT (nota em revisor-nota.py)

**Limite**
- [ ] nenhum número na fala/guia sem fonte em `pesquisa/` ou `fontes/`; simulações rotuladas "simulação"
- [ ] nenhuma API não autorizada; imagens só Codex image_gen; avatar só estúdio HeyGen
