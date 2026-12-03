# Objetivos e critérios de sucesso

!!! note "Situação desta página"
    Seção 4 do Documento de Requisitos — **em revisão**. Valores marcados com
    **[A DECIDIR]** são propostas que dependem de aprovação do responsável pelo projeto.
    Os critérios de aceitação finais do projeto (Seção 15) serão consolidados nesta página.

Esta página responde a duas tarefas da etapa *Entendimento do negócio* da
[CRISP-DM](metodologia.md): **determinar os objetivos de negócio e os critérios de sucesso** e
**determinar as metas de mineração de dados** (o sucesso do ponto de vista técnico).

## Objetivo geral

> Desenvolver um sistema de Inteligência Artificial que, por meio de Machine Learning não
> supervisionado, identifique e agrupe estudantes com características e padrões semelhantes de
> aprendizagem, apoiando a equipe pedagógica na elaboração de estratégias de ensino,
> acompanhamento e atividades direcionadas — sem substituir a avaliação dos professores nem
> rotular permanentemente os estudantes.

Responde à pergunta de negócio definida em [Entendimento de negócio](entendimento-negocio.md):
*quais perfis de aprendizagem existem entre os estudantes e quais características distinguem
cada perfil?*

## Visão geral dos objetivos específicos

Cada objetivo específico corresponde a uma ou mais fases da CRISP-DM e tem uma entrega
verificável.

| # | Objetivo específico | Fase CRISP-DM | Solicitante (papel) | Entrega principal |
|:-:|:---|:---|:---|:---|
| 1 | Conhecer e documentar a base de dados | Entendimento dos dados | Responsável pelo projeto | Relatório de entendimento dos dados e dicionário de dados |
| 2 | Preparar os dados para o agrupamento | Preparação dos dados | Responsável pelo projeto | Base preparada em `data/processed/` e regras documentadas |
| 3 | Identificar grupos de estudantes com perfis semelhantes | Modelagem | Equipe pedagógica | Modelo de agrupamento selecionado e comparação entre técnicas |
| 4 | Caracterizar os grupos em linguagem pedagógica | Avaliação | Equipe pedagógica | Descrição de cada perfil |
| 5 | Disponibilizar os resultados à equipe pedagógica | Implantação | Equipe pedagógica | Dashboard em Streamlit |

---

## 1. Conhecer e documentar a base de dados

???+ success "Conhecer e documentar a base de dados"
    **Como** responsável pelo projeto<br>
    **Quero** conhecer a estrutura, a qualidade e as limitações da base de dados<br>
    **Para** decidir quais dados e variáveis podem ser usados no agrupamento<br>
    **Objetivo** garantir que as decisões seguintes partam dos dados reais, e não de suposições

    **Critérios de aceite:**

    - [ ] Todas as variáveis das duas bases descritas (tipo, escala, significado) no dicionário de dados
    - [ ] Problemas de qualidade registrados com a consequência para a análise (incluindo notas finais iguais a zero, faltas extremas e ausência de identificador do estudante)
    - [ ] Cada variável desejada pelo projeto classificada como **atendida**, **parcial** ou **inviável**
    - [ ] Análise exploratória (univariada, bivariada e multivariada) realizada e documentada

    **Entrega:** [Entendimento dos dados](entendimento-dados.md),
    [Análise exploratória](analise-exploratoria.md) e notebook em `notebooks/`.

## 2. Preparar os dados para o agrupamento

???+ success "Preparar os dados para o agrupamento"
    **Como** responsável pelo projeto<br>
    **Quero** uma base preparada a partir dos dados originais, com regras de tratamento justificadas<br>
    **Para** que os modelos de agrupamento recebam dados consistentes e comparáveis<br>
    **Objetivo** obter uma base reprodutível, sem alterar os arquivos originais

    **Critérios de aceite:**

    - [ ] Unidade de análise e variáveis do agrupamento escolhidas e registradas no [Registro de decisões](decisoes.md)
    - [ ] Toda regra de limpeza e transformação documentada com o motivo
    - [ ] Base preparada gerada em `data/processed/` por código em `src/data/`, reexecutável do zero
    - [ ] Arquivos de `data/raw/` inalterados (mesmo SHA-256)

    **Entrega:** [Preparação dos dados](preparacao.md), código em `src/data/` e base em
    `data/processed/`.

## 3. Identificar grupos de estudantes com perfis semelhantes

???+ success "Identificar grupos de estudantes"
    **Como** equipe pedagógica<br>
    **Quero** que os estudantes sejam organizados em grupos com características semelhantes de aprendizagem<br>
    **Para** planejar ações voltadas a cada grupo, e não à turma "média"<br>
    **Objetivo** descobrir perfis de aprendizagem a partir dos dados

    **Critérios de aceite:**

    - [ ] K-Means e DBSCAN comparados no mesmo desenho de experimento
    - [ ] Escolha do algoritmo e do número de grupos justificada pelas métricas e pela interpretabilidade
    - [ ] Metas técnicas de mineração de dados atingidas (ver [Metas de mineração de dados](#metas-de-mineracao-de-dados))
    - [ ] Resultado reprodutível (semente aleatória fixada e versões das bibliotecas registradas)

    **Entrega:** [Modelagem dos dados](modelagem.md), código em `src/model/` e modelo em `models/`.

## 4. Caracterizar os grupos em linguagem pedagógica

???+ success "Caracterizar os grupos"
    **Como** equipe pedagógica<br>
    **Quero** entender o que caracteriza cada grupo, em termos que façam sentido para a escola<br>
    **Para** decidir que estratégia, acompanhamento ou atividade é mais adequada a cada perfil<br>
    **Objetivo** transformar o resultado técnico em informação útil para a decisão pedagógica

    **Critérios de aceite:**

    - [ ] Cada grupo tem um perfil descrito: tamanho, médias das variáveis de aprendizagem e o que o distingue dos demais
    - [ ] Os perfis usam linguagem descritiva e não estigmatizante (por exemplo, "notas em queda entre os períodos", e não "alunos fracos")
    - [ ] Os perfis foram revisados e considerados interpretáveis e úteis pelo responsável pelo projeto
    - [ ] Limitações da interpretação declaradas (base de outra instituição, momento específico, dados disponíveis)

    **Entrega:** [Avaliação dos resultados](avaliacao.md).

## 5. Disponibilizar os resultados à equipe pedagógica

???+ success "Disponibilizar os resultados"
    **Como** equipe pedagógica<br>
    **Quero** consultar os grupos e seus perfis em um painel<br>
    **Para** usar os resultados sem precisar executar código<br>
    **Objetivo** tornar o resultado acessível a quem decide

    **Critérios de aceite:**

    - [ ] Dashboard em Streamlit executável com `uv run invoke app`
    - [ ] Funcionalidades do dashboard conforme a especificação da Seção 14 (a definir)
    - [ ] O dashboard informa que os grupos são apoio à decisão e não rótulos permanentes

    **Entrega:** [Implementação](implementacao.md) e código em `src/deployment/`.

---

## Metas de mineração de dados

Critérios de sucesso do ponto de vista técnico (tarefa *Determinar as metas de mineração de
dados*). Seguem a adaptação D-004: sem rótulo, a qualidade do agrupamento é medida por métricas
internas e por estabilidade.

| # | Meta | Critério proposto | Situação |
|:-:|:---|:---|:---|
| M1 | Número de grupos interpretável | Entre 2 e 6 grupos | **[A DECIDIR]** |
| M2 | Grupos com tamanho útil | Nenhum grupo com menos de 5% dos estudantes; no DBSCAN, pontos classificados como ruído reportados à parte | **[A DECIDIR]** |
| M3 | Separação entre grupos | Silhueta, Davies-Bouldin e Calinski-Harabasz calculados e reportados para todos os modelos; o escolhido deve ser superior ao mesmo algoritmo aplicado a dados embaralhados (referência sem estrutura) | **[A DECIDIR]** |
| M4 | Estabilidade | Índice de Rand Ajustado (ARI) médio ≥ 0,80 entre execuções com sementes e reamostragens diferentes | **[A DECIDIR]** |
| M5 | Variáveis do agrupamento | Agrupamento feito apenas com variáveis de aprendizagem; variáveis sensíveis usadas, no máximo, para descrever os grupos | **[A DECIDIR]** |

!!! warning "Ressalva sobre as métricas"
    Métricas internas medem o quanto os grupos são compactos e separados, **não** se são úteis
    para a escola. Por isso a meta técnica é necessária, mas não suficiente: o critério de
    desempate é a interpretabilidade pedagógica (objetivo 4).

---

## Consolidado dos critérios de aceite

| Objetivo | Critérios de aceite | Concluídos | Observação |
|:---|:-:|:-:|:---|
| 1. Conhecer e documentar a base de dados | 4 | 0 | — |
| 2. Preparar os dados para o agrupamento | 4 | 0 | — |
| 3. Identificar grupos de estudantes | 4 | 0 | Depende das metas M1–M5 |
| 4. Caracterizar os grupos | 4 | 0 | — |
| 5. Disponibilizar os resultados | 3 | 0 | Depende da Seção 14 |
| **Total** | **19** | **0** | |

## Pendências de dados

Informações desejadas pelo projeto que **não existem** na base disponível.

| # | Pendência | Destrava |
|:-:|:---|:---|
| 1 | Participação em sala de aula (a base só tem atividades extracurriculares, apoio escolar e aulas pagas) | Perfis que considerem engajamento em aula |
| 2 | Total de aulas por estudante (a base só tem a contagem de faltas) | Frequência em percentual |
| 3 | Notas de outras disciplinas além de Matemática e Português | Desempenho por disciplina mais amplo |
| 4 | Dados reais de estudantes do Colégio Praticus | Aplicação dos perfis à realidade da instituição |

!!! info "Fonte"
    Objetivo geral definido pelo responsável pelo projeto no escopo inicial (03/12/2026).
    Objetivos específicos e metas: proposta em revisão, versão 0.1.
