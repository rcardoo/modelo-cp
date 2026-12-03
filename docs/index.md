# Projeto Modelo Colégio Praticus

**Sistema de Inteligência Artificial para agrupamento de estudantes por perfil de aprendizagem**

!!! note "Documento em construção"
    Esta documentação é o **Documento de Requisitos** do projeto e é construída de forma
    incremental e colaborativa. Cada seção só é considerada **aprovada** após validação
    explícita do responsável pelo projeto. Itens marcados com **[A CONFIRMAR]** dependem de
    informações ainda não fornecidas. As decisões ficam no [Registro de decisões](decisoes.md).

## Introdução

### Apresentação

Este documento especifica os requisitos do **Projeto Modelo Colégio Praticus**, cujo propósito
é desenvolver um sistema de Inteligência Artificial que, por meio de técnicas de **Machine
Learning não supervisionado**, identifique e agrupe estudantes com características e padrões
semelhantes de aprendizagem.

A documentação é a referência oficial para todas as etapas do desenvolvimento: define o que
deve ser construído, com quais dados, sob quais restrições e como os resultados serão
avaliados e entregues.

### Contexto

Instituições de ensino lidam com turmas heterogêneas, nas quais estudantes apresentam ritmos,
desempenhos e comportamentos de estudo distintos. Identificar esses padrões manualmente, aluno
a aluno, é trabalhoso e sujeito a percepções individuais.

Técnicas de agrupamento (*clustering*) permitem descobrir, a partir dos próprios dados
educacionais, conjuntos de estudantes com perfis semelhantes — sem a necessidade de categorias
definidas previamente. Esses grupos podem orientar a equipe pedagógica na elaboração de
estratégias de ensino, acompanhamento e atividades direcionadas.

### Natureza da solução

- **Ferramenta de apoio à decisão pedagógica:** os agrupamentos subsidiam, mas **não
  substituem**, a avaliação dos professores e da equipe pedagógica.
- **Caráter não rotulador:** os grupos descrevem padrões observados em um conjunto de dados e
  em um momento específico; não constituem classificação permanente dos estudantes.
- **Prova de conceito:** nesta fase, o projeto utiliza uma base de dados pública de referência,
  e não dados reais de estudantes do Colégio Praticus.

## Dados do projeto

O projeto utiliza a base **Student Performance** (Cortez & Silva, 2008), armazenada em
`data/raw/`. Ela contém dados de estudantes do ensino secundário de **duas escolas
portuguesas**, com informações de notas, faltas, reprovações, hábitos de estudo e contexto
socioeconômico, em duas disciplinas (Matemática e Português). A origem está descrita em
[Fonte dos dados](fonte-dados.md) e a análise em [Entendimento dos dados](entendimento-dados.md).

### Levantamento inicial

!!! info "Tipo do projeto"
    - [ ] Análise exploratória
    - [ ] Modelo preditivo
    - [ ] Modelo de classificação
    - [x] Modelo de agrupamento
    - [ ] Detecção de anomalias

### Nível de acesso

!!! warning "Confidencialidade"
    - [x] Público
    - [ ] Interno (toda a organização)
    - [ ] Restrito (apenas a área requisitante)

    O repositório é público e a base utilizada é um conjunto de dados público. Dados reais de
    estudantes do Colégio Praticus **não** devem ser versionados neste repositório.

### Objetivos de negócio

!!! quote ""
    Identificar grupos de estudantes com características semelhantes de aprendizagem para
    auxiliar a equipe pedagógica na elaboração de estratégias de ensino, acompanhamento e
    atividades direcionadas — sem substituir a avaliação dos professores nem rotular
    permanentemente os estudantes. Os objetivos específicos e os critérios de sucesso estão em
    [Critérios de sucesso](criterios-sucesso.md).

## Sobre o projeto

### Partes interessadas

| Parte interessada | Interesse no projeto |
| :--- | :--- |
| Equipe pedagógica (coordenação) | Utilizar os grupos para planejar estratégias e acompanhamento |
| Professores | Compreender os perfis de aprendizagem de suas turmas |
| Responsável pelo projeto | Validar requisitos, decisões e entregas |
| Equipe de desenvolvimento | Implementar a solução conforme esta documentação |
| Estudantes (indiretamente) | Beneficiários das ações pedagógicas; titulares dos dados |

**[A CONFIRMAR]** Informações institucionais do Colégio Praticus (nível de ensino atendido,
quantidade aproximada de alunos, perfil dos usuários do dashboard).

### Organização da documentação

As páginas seguem as fases da [metodologia CRISP-DM](metodologia.md):

| Fase CRISP-DM | Páginas |
| :--- | :--- |
| Entendimento do negócio | [Entendimento de negócio](entendimento-negocio.md), [Critérios de sucesso](criterios-sucesso.md) |
| Entendimento dos dados | [Fonte dos dados](fonte-dados.md), [Entendimento dos dados](entendimento-dados.md), [Análise exploratória](analise-exploratoria.md) |
| Preparação dos dados | [Preparação dos dados](preparacao.md) |
| Modelagem | [Modelagem dos dados](modelagem.md) |
| Avaliação | [Avaliação dos resultados](avaliacao.md) |
| Implantação | [Implementação](implementacao.md) |
| Acompanhamento | [Status do projeto](status.md), [Registro de decisões](decisoes.md) |

### Histórico do documento

| Data       | Versão | Descrição | Autor |
| :--------- | :----- | :-------- | :---- |
| 03/12/2026 | 0.1    | Versão inicial: apresentação e metodologia; adoção do template de projeto | rcardoo |

### Dados do solicitante

**[A CONFIRMAR]** Área e responsáveis da instituição que solicitam o projeto.

| Nome | Cargo / Função | Contato |
| :--- | :------------- | :------ |
| [A CONFIRMAR] | [A CONFIRMAR] | [A CONFIRMAR] |

### Dados da equipe técnica

| Nome | Cargo / Função | Contato |
| :--- | :------------- | :------ |
| rcardoo | Responsável pelo projeto | [github.com/rcardoo](https://github.com/rcardoo) |
