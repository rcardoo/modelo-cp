# Registro de decisões

Toda decisão relevante do projeto — metodológica, técnica ou de escopo — é registrada aqui,
com a justificativa e a situação. Uma decisão só passa a **Aprovada** após validação explícita
do responsável pelo projeto.

!!! tip "Como registrar"
    - um identificador sequencial (`D-NNN`), que nunca é reutilizado;
    - quando houver alternativas, registre a escolhida e por que as outras foram descartadas;
    - decisões revistas não são apagadas: a antiga passa a **Substituída** e aponta para a nova.

| ID | Data | Decisão | Justificativa | Situação |
|:---|:---|:---|:---|:---|
| D-001 | 03/12/2026 | Adotar a CRISP-DM como metodologia de referência | Definida pelo responsável pelo projeto (material de referência em PDF) | Aprovada |
| D-002 | 03/12/2026 | Estrutura do Documento de Requisitos em 16 seções e 2 apêndices, incluindo *Riscos e contingências*, *Considerações éticas e privacidade*, plano de monitoramento, dicionário de dados e registro de decisões | *Riscos* é exigido pela tarefa "Avaliar a situação" da CRISP-DM; ética por envolver dados de estudantes; monitoramento é tarefa da fase de Implantação | Aprovada — forma de organização substituída por D-006 |
| D-003 | 03/12/2026 | Documento de Requisitos em Markdown em `docs/documento_requisitos.md` | Versionável junto ao código e editável incrementalmente | Substituída por D-006 |
| D-004 | 03/12/2026 | Adaptação do desenho do experimento: métricas internas de agrupamento e análise de estabilidade | Ausência de rótulo em aprendizado não supervisionado | Aprovada |
| D-005 | 03/12/2026 | Plano de monitoramento e manutenção simplificado | Prova de conceito com base estática | Aprovada |
| D-006 | 03/12/2026 | Adotar o template [aislansf/project-template](https://github.com/aislansf/project-template); o conteúdo do Documento de Requisitos é distribuído nas páginas MkDocs de cada fase da CRISP-DM, mais esta página de decisões | Definido pelo responsável pelo projeto; a organização por fase acompanha a metodologia. Mapeamento: seção 1 → `index.md`; 2 → `metodologia.md`; 3, 5, 6, 7, 8, 9, 12 → `entendimento-negocio.md`; 4, 15 → `criterios-sucesso.md`; 10 → `fonte-dados.md`, `entendimento-dados.md`, `analise-exploratoria.md`; 11 → `preparacao.md`, `modelagem.md`; 13 → `avaliacao.md`; 14 → `implementacao.md`; 16 → `status.md`; Apêndice A → `references/` e `entendimento-dados.md`; Apêndice B → `decisoes.md` | Aprovada |
| D-007 | 03/12/2026 | Mover os 4 arquivos originais de `data/` para `data/raw/`, sem alterar conteúdo | Padrão do template (camada bruta imutável). Integridade comprovada por SHA-256 idêntico antes e depois da movimentação | Aprovada |
| D-008 | 03/12/2026 | Adotar as ferramentas do template: uv, Python 3.12, Ruff, pytest, pre-commit, invoke, MkDocs e JupyterLab. **Não** incluir por ora `prince`, `umap-learn`, `category-encoders` e `circlify` | Ambiente reprodutível e padrão de qualidade do template. As bibliotecas extras serão avaliadas na fase de Modelagem, se necessárias | Aprovada |
| D-009 | 03/12/2026 | Versionar o projeto com Git no repositório [rcardoo/modelo-cp](https://github.com/rcardoo/modelo-cp) (público, branch `main`) | Repositório criado pelo responsável pelo projeto; exigido pelo pre-commit | Aprovada |
| D-010 | 03/12/2026 | Versionar a base de dados em `data/raw/` no repositório público | A base Student Performance (UCI) é pública; a fonte é citada na documentação. Dados reais de estudantes não devem ser versionados | Aprovada |
| D-011 | 03/12/2026 | Licença MIT em nome de rcardoo | Recomendação aprovada pelo responsável | Aprovada |
| D-012 | 03/12/2026 | Instalação das dependências (`uv sync`) e código em `src/` somente quando o desenvolvimento for autorizado | A fase atual é de construção dos requisitos | Aprovada |
| D-013 | 03/12/2026 | Aprovação das seções 1 (Apresentação, `index.md`) e 2 (Metodologia, `metodologia.md`) do Documento de Requisitos | Validadas pelo responsável pelo projeto | Aprovada |
| D-014 | 03/12/2026 | Aprovação da Seção 3 (Problema de negócio, `entendimento-negocio.md`) | Validada pelo responsável pelo projeto | Aprovada |
| D-015 | 03/12/2026 | Enviar ao GitHub (push) a cada seção aprovada; seções em revisão ficam em commits locais | Proposta aceita pelo responsável pelo projeto | Aprovada |
| D-016 | 03/12/2026 | Aprovação da Seção 4 (Objetivo geral e 5 objetivos específicos com critérios de aceite, `criterios-sucesso.md`) | Validada pelo responsável pelo projeto | Aprovada |
| D-017 | 03/12/2026 | Metas de mineração de dados: M1 entre 2 e 6 grupos; M2 nenhum grupo com menos de 5% dos estudantes (ruído do DBSCAN reportado à parte); M3 Silhueta, Davies-Bouldin e Calinski-Harabasz reportados, e o modelo escolhido superior ao mesmo algoritmo em dados embaralhados; M4 ARI médio ≥ 0,80 entre execuções; M5 agrupamento só com variáveis de aprendizagem | Sem rótulo, a qualidade é medida por métricas internas e estabilidade (D-004); grupos precisam ser interpretáveis e não estigmatizantes. Desempate pela interpretabilidade pedagógica | Aprovada |
