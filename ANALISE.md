# O fim do emprego: por que eu acho que o Fórum Econômico Mundial está errado

*Nei Maldaner · ARCKHÉ AI · 16/12/2026*

Há mais de dez anos eu escrevo sobre o fim do trabalho como o conhecemos, o fim do emprego, a renda básica universal e a transformação do trabalho. Em 3 de dezembro de 2026 o Fórum Econômico Mundial publicou o *Future of Jobs Report 2027*. A manchete: **+89 milhões de empregos até 2032**. Eu li o relatório, fiz o meu estudo (os dois documentos da ARCKHÉ AI Tech de 15/12/2026, em `fontes/`) e reuni o que dizem as pessoas que constroem a inteligência artificial (`pesquisa/vozes-da-ia.md`).

A minha conclusão está no título. Abaixo explico por quê, separando três coisas: **o que o Fórum mediu** (fato, com fonte), **o que eu acho** (opinião, em primeira pessoa) e **as contas da ARCKHÉ AI** (simulações, para testar planos, não previsões).

---

## 1. O que o Fórum mediu (fato)

| Até 2032 | Criados | Eliminados | Saldo |
|---|---|---|---|
| Todas as tendências | 217 milhões | 128 milhões | **+89 milhões** |
| Inteligência artificial | 19 milhões | 18 milhões | **quase zero** |
| Robótica e automação física | 10 milhões | 9 milhões | +1 milhão |

- Quem respondeu: **1.568 empresas**, com **500 ou mais funcionários**, de 55 economias e 28 setores, que somam mais de 24 milhões de empregados.
- A base: **1,48 bilhão de empregos formais**, cerca de **48% do emprego mundial** (estimativa da OIT).
- O próprio relatório avisa: as conclusões **"não devem ser extrapoladas para o emprego mundial inteiro"**; valem como indicação para segmentos ligados a **grandes empresas formais**.
- Na escala de autonomia que o Fórum perguntou, os empregadores esperam que **38% das funções** avaliadas estejam em automação completa até 2032 (22% com supervisão regular e 16% com pouca intervenção humana).

Fonte: *Future of Jobs Report 2027*, cap. 2 e anexo metodológico (PDF oficial em `fontes/wef/`).

## 2. Onde a conta não enxerga (a minha tese)

> **Estamos perguntando às empresas do passado quantos empregos elas pretendem gerar no futuro, enquanto as empresas do futuro estão sendo construídas hoje para depender cada vez menos de empregados.**

O saldo positivo é **possível**. Eu não digo que é impossível; digo que é o cenário de quem já existe. Seis pontos cegos:

1. **A pergunta vai para quem já existe.** Um empresário de 2020 não saberia dizer quantas contratações deixaria de fazer por causa do ChatGPT, do Claude Code ou de agentes autônomos. Hoje a dificuldade é a mesma, e maior para empresas que ainda nem nasceram.
2. **A empresa pequena com IA fica fora da amostra.** Uma empresa de **5 pessoas e mil agentes** pode ser muito produtiva e não entra numa pesquisa de empresas com 500+ funcionários.
3. **O emprego que nunca será criado não aparece como demissão.** Se uma empresa cresce com 10 pessoas onde antes precisaria de 500, ninguém foi demitido, mas 490 vagas nunca existiram. A primeira vítima é a **vaga de entrada**, de quem procura o primeiro emprego.
4. **A concorrência muda o plano de quem respondeu.** O empresário que hoje "pretende manter a equipe" revê a decisão quando o concorrente nascido em automação total cobra menos.
5. **A tecnologia anda mais rápido que o horizonte da pesquisa.** Em cinco anos podem chegar várias gerações de ferramentas: de agentes individuais a equipes de agentes, de robôs especializados a robôs generalistas.
6. **A produtividade pode crescer mais que o consumo.** Se cada pessoa produz o dobro e a produção cresce 50%, a necessidade de trabalho cai 25% com a mesma jornada. A atenção, o tempo e o dinheiro de quem compra têm limite.

## 3. O que dizem as pessoas que constroem a IA

Só entram aqui as frases conferidas na página da fonte (detalhe e o que não foi confirmado em `pesquisa/vozes-da-ia.md`). Os próprios criadores discordam entre si, e alguns mudaram de opinião em 2026:

| Quem | O que disse | Quando |
|---|---|---|
| Mustafa Suleyman (Microsoft AI) | Desempenho de nível humano na maioria, se não em todas, as tarefas profissionais em 12 a 18 meses | fev/2026 |
| Yoshua Bengio (pesquisador, Prêmio Turing) | É "só questão de tempo" até a IA eliminar todos os empregos | dez/2025 |
| Erik Brynjolfsson (Stanford) | Emprego de jovens de 22 a 25 anos nas ocupações mais expostas ~19% abaixo do esperado; sem deslocamento generalizado | ago/2026 |
| Dario Amodei (Anthropic) | Recuou do alerta de 2025: "se você automatiza 90% do trabalho, todo mundo faz os 10%, e esses 10% se expandem" | mai/2026 |
| Sam Altman (OpenAI) | Disse que a conversa o fez pensar que "o quadro de empregos será bem diferente do que pensávamos" | mai/2026 |
| Jensen Huang (Nvidia) | A IA mata tarefas, não empregos | jul/2026 |
| Andrew Ng | A perda de empregos ligada à IA até hoje foi exagerada | jan/2026 |
| Daron Acemoglu (MIT, Nobel) | Ganho de produtividade de ~0,55% em 10 anos; ~5% das tarefas automatizadas com lucro | jun/2026 |

O que eu tiro disso: **quem constrói a IA não tem consenso**, mas a discussão deles é sobre *quanto* e *quando*, não *se*. E o primeiro sinal medido (Stanford) está exatamente onde a pesquisa do Fórum não olha: a vaga de entrada.

## 4. As contas da ARCKHÉ AI (simulações, não previsões)

Rode `python3 simular.py --tudo` para ver todas com as contas abertas.

- **Escritório de 100 pessoas, mesmo volume:** 56 pessoas com processos delegados a agentes (AL3), 26 com automação completa e validação humana (AL4), **11** com rotina autônoma (AL5). A redução de 89% só vale se volume, qualidade e prazo se mantiverem, contando supervisão, correções, falhas e manutenção.
- **Startup que cresce até a mesma capacidade:** no 5º ano, 500 pessoas no modelo tradicional, 100 no AL3, **10** no AL5. 490 vagas que nunca foram criadas.
- **Humanoide × trabalhador (custo hipotético):** R$ 27,27 por hora contra R$ 8,75 se o robô der 400 horas úteis por mês. Se der só 100 horas, sobe para R$ 35, mais caro que a pessoa.
- **Produtividade × consumo:** para manter as mesmas horas de trabalho com produtividade 10 vezes maior, a produção teria de crescer 900%.

Escala de autonomia da ARCKHÉ AI: **AL1** a pessoa executa; **AL2** recebe assistência; **AL3** delega processos; **AL4** valida o resultado; **AL5** a rotina segue sem intervenção humana, e as pessoas definem objetivos e tratam exceções.

## 5. Quem tem chance neste novo mundo

Na empresa AL5, o que fica com as pessoas: **definir objetivos, decidir a estratégia, assumir a responsabilidade legal, cuidar dos relacionamentos, administrar o capital e resolver as exceções**. Daí sai quem tem chance:

1. **Quem dirige agentes em vez de competir com eles**: quem monta, audita e corrige um sistema que trabalha sozinho.
2. **Quem é dono de algo**: a pequena empresa que já nasce com IA, o kit, o canal, o produto. Se a propriedade dos sistemas se concentrar, quem só vende horas fica com a parte menor.
3. **Quem resolve o que sai do roteiro**: exceções, casos difíceis, atendimento de confiança e qualidade superior, pelo que o cliente ainda paga mais.
4. **Quem responde pelo resultado**: assinatura, responsabilidade legal, negociação. A máquina executa; alguém responde.
5. **Quem tem mais de uma fonte de renda**: depender de um único empregador, cliente ou plataforma é o maior risco.
6. **Quem cuida de gente**: cuidado, educação, saúde e comunidade, enquanto a sociedade escolher pagar por presença humana.

O que **não** garante lugar: "aprender a usar IA". Isso vira o mínimo, como saber usar e-mail. Este é o erro de cada grupo:

| Quem avalia | Onde pode errar |
|---|---|
| Fórum Econômico Mundial | Basear a projeção nas grandes empresas que já existem |
| Grandes empresários | Subestimar concorrentes com estruturas diferentes |
| Pequenos empresários | Desconhecer o que já dá para automatizar |
| Governos | Contar com empregos e arrecadação tradicionais |
| Trabalhadores | Supor que aprender a usar IA garantirá emprego |
| Desenvolvedores de IA | Superestimar a velocidade de adoção nas empresas |
| Pesquisadores pessimistas | Subestimar novas demandas e atividades |

## 6. E o sentido da vida?

Esta é a pergunta que eu mais faço desde que comecei a escrever sobre o fim do emprego.

**A maioria trabalha por obrigação, não por escolha.** Para muita gente, ter renda garantida e tempo livre será libertação: viver com a família, cuidar da saúde, estudar o que quiser, sem um projeto de carreira. Eu não vejo nada de errado nisso. O trabalho como obrigação de sustento é uma invenção recente na história humana.

**Mas quem sonhou e construiu uma profissão vai sentir de outro jeito.** O médico, o advogado, o programador, o designer, o contador: para essas pessoas o trabalho é identidade. Quando a máquina faz o que levou vinte anos para aprender, a perda não é só de renda, é de lugar no mundo. Essa pessoa vai precisar mudar a pergunta: de "o que eu sei fazer" para **"o que eu quero construir e para quem"**.

**A renda básica universal** volta ao centro do debate porque, se a produção depende cada vez menos de pessoas, a renda dos consumidores tem de vir de outro lugar. Elon Musk diz que, em 10 a 20 anos, trabalhar será opcional (Fortune, jan/2026). O experimento OpenResearch, de 2024, segundo a NPR, pagou US$ 1.000 por mês durante 3 anos a cerca de mil pessoas: elas trabalharam um pouco menos (cerca de 1,3 hora por semana) e não pararam de trabalhar. Renda básica é debate e experimento, não fato consumado, e não há data para ela chegar.

A minha posição: **o emprego pode acabar; o trabalho, no sentido de construir algo que importa, não.** Quem tiver um projeto próprio vai atravessar melhor do que quem só tinha um cargo.

## 7. O que fazer agora: o Plano de Continuidade da Vida (PCV)

O PCV responde a uma pergunta: **se a demanda pela minha atividade cair, como sustento a minha renda e o meu sentido?** Modelo para preencher em `PCV.md`; pedido para montar com a IA em `PROMPT.md`.

1. **Mapear as fontes de renda**: de quem depende cada uma (empregador, cliente, plataforma)?
2. **Medir a exposição**: que parte da sua semana é rotina que um agente já faz?
3. **Listar o que só você faz**: decisão, relacionamento, responsabilidade, exceção.
4. **Escolher uma segunda fonte**: pequena, sua, que use IA para ganhar escala.
5. **Escrever o projeto de sentido**: o que você construiria se não precisasse do salário.
6. **Marcar os sinais para acompanhar** (abaixo) e rever o plano a cada três meses.

### Indicadores para acompanhar

| Onda | O que observar |
|---|---|
| IA no trabalho intelectual | Horas de supervisão e correção por entrega aprovada |
| Robôs no trabalho físico | Custo por unidade, horas úteis e paradas de manutenção |
| Empresa autônoma | Receita por pessoa e decisões que ainda exigem aprovação |
| Mercado de trabalho | Vagas de entrada abertas e quantas pessoas as empresas novas contratam ao crescer |

---

## Fontes

- Fórum Econômico Mundial, *Future of Jobs Report 2027* (dez/2026): https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2027.pdf
- Anexo metodológico: https://www.weforum.org/publications/the-future-of-jobs-report-2027/annex-report-methodology
- Estratégias de força de trabalho (níveis de autonomia até 2032): https://www.weforum.org/publications/the-future-of-jobs-report-2027/5-workforce-strategies-outlook
- *Four Futures for Jobs in the New Economy: AI and Talent in 2030* (jan/2026): https://reports.weforum.org/docs/WEF_Four_Futures_for_Jobs_in_the_New_Economy_AI_and_Talent_in_2030_2025.pdf
- ARCKHÉ AI Tech, *IA, AL5 e o futuro do emprego* e *O que a previsão de emprego pode perder* (15/12/2026): `fontes/`
- Musk, trabalho opcional: https://fortune.com/2026/01/19/when-does-elon-musk-say-work-will-be-optional-and-money-will-be-irrelevant-ai-robotics/
- OpenResearch (NPR, jul/2024): https://www.npr.org/2024/07/19/nx-s1-5035263/basic-income-cash-aid-ai-sam-altman-silicon-valley-jobs
- Vozes da IA, com link de cada frase: `pesquisa/vozes-da-ia.md`
