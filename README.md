# Projeto Modelo Colégio Praticus

Sistema de Inteligência Artificial para uma instituição de ensino que utiliza **Machine Learning
não supervisionado** para identificar e agrupar estudantes com características e padrões
semelhantes de aprendizagem.

Os agrupamentos funcionam como **ferramenta de apoio à decisão pedagógica**: ajudam a equipe
pedagógica a elaborar estratégias de ensino, acompanhamento e atividades direcionadas às
necessidades de cada grupo, **sem substituir a avaliação dos professores nem rotular
permanentemente os estudantes**.

> **Situação:** fase de construção do Documento de Requisitos (CRISP-DM — Entendimento do
> negócio). O desenvolvimento técnico ainda não foi iniciado.

## Objetivos e resultados chave

- **Agrupar estudantes por perfil de aprendizagem**
    - Analisar e preparar a base de dados educacional
    - Comparar algoritmos de agrupamento (inicialmente K-Means e DBSCAN)
    - Caracterizar e interpretar os grupos encontrados
- **Disponibilizar os resultados à equipe pedagógica**
    - Desenvolver um dashboard em Streamlit

Os objetivos específicos e os critérios de sucesso estão sendo definidos em
[`docs/criterios-sucesso.md`](docs/criterios-sucesso.md).

## Metodologia

O projeto segue a **CRISP-DM** (Entendimento do negócio → Entendimento dos dados → Preparação dos
dados → Modelagem → Avaliação → Implantação). Veja [`docs/metodologia.md`](docs/metodologia.md).

## Dados

Base **Student Performance** (P. Cortez e A. Silva, 2008 — UCI Machine Learning Repository), com
dados de estudantes de duas escolas portuguesas nas disciplinas de Matemática e Português. Os
arquivos originais ficam em [`data/raw/`](data/raw) e **não devem ser alterados**.

> Cortez, P.; Silva, A. *Using Data Mining to Predict Secondary School Student Performance*.
> In: Proceedings of 5th FUture BUsiness TEChnology Conference (FUBUTEC 2008), p. 5-12, 2008.

## Conteúdo

| Caminho | Conteúdo |
|:---|:---|
| `docs/` | Documentação do projeto (Documento de Requisitos), publicada com MkDocs |
| `docs/decisoes.md` | Registro de decisões do projeto |
| `data/raw/` | Dados originais, imutáveis |
| `notebooks/` | Notebooks de análise (a criar) |
| `src/` | Código-fonte: `data` (preparação), `model` (modelagem e avaliação), `deployment` (dashboard) |

## Utilização

O projeto usa o [uv](https://docs.astral.sh/uv/) para gerenciar o ambiente e as dependências. A
versão do Python está fixada em [`.python-version`](.python-version).

```bash
# Criar o ambiente virtual e instalar as dependências
uv sync

# Instalar os hooks de pre-commit (ruff + nbstripout)
uv run pre-commit install

# Listar as tarefas disponíveis
uv run invoke --list

uv run invoke lab     # Abre o JupyterLab
uv run invoke app     # Executa o dashboard Streamlit
uv run invoke docs    # Serve a documentação localmente
uv run invoke lint    # Verifica o código com o ruff
uv run invoke test    # Executa os testes com o pytest
```

## Desenvolvedores

- [rcardoo](https://github.com/rcardoo)

## Créditos

Estrutura baseada no template [aislansf/project-template](https://github.com/aislansf/project-template).

## Licença

[MIT](LICENSE)
