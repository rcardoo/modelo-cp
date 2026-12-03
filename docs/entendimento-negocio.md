# Entendimento de negócio

## Problema de negócio

!!! note "Situação desta seção"
    Seção 3 do Documento de Requisitos — **aprovada** (D-014). Itens marcados com
    **[A CONFIRMAR]** dependem de informações da instituição.

### Situação atual

A instituição dispõe de informações educacionais sobre seus estudantes — notas, faltas,
reprovações, hábitos de estudo e participação em apoios e atividades. Essas informações,
porém, costumam ser analisadas **aluno a aluno** ou **turma a turma**, a partir da percepção de
cada professor.

**[A CONFIRMAR]** Como a equipe pedagógica do Colégio Praticus identifica hoje os estudantes
que precisam de acompanhamento ou de estratégias diferenciadas (conselhos de classe,
relatórios de notas, observação dos professores, outro processo)?

### Problema

> **A equipe pedagógica não dispõe de um meio sistemático e objetivo para identificar padrões
> comuns de aprendizagem entre os estudantes, o que dificulta planejar ações pedagógicas
> direcionadas a grupos com necessidades semelhantes.**

### Consequências do problema

- **Ações genéricas:** estratégias de ensino planejadas para a turma "média" tendem a não
  atender estudantes com perfis distintos.
- **Identificação tardia:** dificuldades que seguem um padrão recorrente (por exemplo, queda de
  notas ao longo dos períodos associada a faltas) podem ser percebidas apenas no fim do ciclo.
- **Dependência da percepção individual:** padrões que envolvem várias variáveis ao mesmo tempo
  são difíceis de enxergar sem apoio analítico, e a leitura pode variar de um professor para
  outro.
- **Dificuldade de priorização:** sem uma visão de grupos, é mais difícil decidir onde
  concentrar recursos de apoio, como reforço e acompanhamento.

### Pergunta de negócio

> **Quais perfis de aprendizagem existem entre os estudantes e quais características distinguem
> cada perfil?**

A partir da resposta, a equipe pedagógica poderá perguntar: *que estratégia, acompanhamento ou
atividade é mais adequada a cada perfil?* — decisão que permanece com a equipe pedagógica.

### Por que aprendizado não supervisionado

| Abordagem | O que exige | Adequação ao problema |
|:---|:---|:---|
| Supervisionada (classificação ou regressão) | Uma resposta conhecida para aprender, como "aprovado/reprovado" ou a nota final | Responde a outra pergunta: *prever* um resultado individual. Não revela perfis |
| **Não supervisionada (agrupamento)** | Apenas as características dos estudantes | Descobre grupos a partir dos próprios dados, sem categorias definidas previamente — é o que a pergunta de negócio pede |

!!! warning "Observação sobre a base de dados"
    A base Student Performance foi publicada originalmente para **previsão** da nota final
    (`G3` é indicada como variável-alvo). Neste projeto ela é usada para **agrupamento**, e as
    notas entram como características dos estudantes, não como alvo. A forma de uso das notas
    no agrupamento será decidida em [Preparação dos dados](preparacao.md).

### O que o projeto não pretende resolver

Para delimitar o problema (o detalhamento fica em *Escopo e limitações*):

- prever reprovação, evasão ou a nota de um estudante individualmente;
- diagnosticar dificuldades de aprendizagem individuais;
- classificar, ranquear ou rotular estudantes de forma permanente;
- substituir a avaliação dos professores ou da equipe pedagógica.

## Marcos negociais
???+ abstract "Fase 1: Preparação do ambiente"
    - [x] Criar repositório GitHub ([rcardoo/modelo-cp](https://github.com/rcardoo/modelo-cp))
    - [ ] Instalar ferramentas do projeto
    

???+ abstract "Fase 2: Entendimento de negócio"
    - [ ] Elaborar projeto inicial (Documento de Requisitos — em andamento)
    - [ ] Produzir relatório mineração dos dados

???+ abstract "Fase 3: Entendimento dos dados"    
    - [ ] Gerar conjunto de dados
    - [ ] Produzir relatório qualidade dos dados
    - [ ] Realizar descrição dos dados
    - [ ] Realizar análise exploratória
    - [ ] Produzir relatório do entendimento dos dados

???+ abstract "Fase 4: Preparação dos dados"
    - [ ] Gerar script de limpeza dos dados
    - [ ] Gerar conjunto de dados processado
    - [ ] Produzir relatório preparação dos dados

???+ abstract "Fase 5: Modelagem"
    - [ ] Gerar desenho do experimento da modelagem
    - [ ] Gerar script da modelagem
    - [ ] Produzir relatório com os resultados

???+ abstract "Fase 6: Avaliação"
    - [ ] Produzir relatório da avaliação dos resultados
    - [ ] Produzir relatório das próximas etapas

???+ abstract "Fase 7: Implementação"
    - [ ] Gerar desenho da implementação
    - [ ] Desenvolver script da implementação
    - [ ] Produzir relatório de monitoramento e manutenção dos modelos
    - [ ] Produzir relatório final contendo todas as fases anteriores

## Avaliar a situação
A avaliação da situação de um projeto de ciência de dados é crucial para garantir o sucesso do projeto e maximizar o retorno sobre o investimento. Aqui estão algumas razões pelas quais é importante avaliar a situação de um projeto de ciência de dados:

- Recursos
- Requisitos do projeto
- Riscos
- Análise custo-benefício

Em resumo, a avaliação da situação de um projeto de ciência de dados é uma etapa crítica no processo de tomada de decisão e pode ajudar a maximizar o sucesso e o retorno sobre o investimento. Por isso, é importante dedicar tempo e esforços adequados para avaliar a situação do projeto antes de iniciá-lo.

### Recursos
Os recursos de um projeto de ciência de dados incluem uma combinação de recursos humanos, tecnológicos e financeiros. Recursos humanos incluem equipes de especialistas em ciência de dados, tecnologia da informação e negócios, que trabalham juntos para garantir o sucesso do projeto. Recursos tecnológicos incluem softwares de análise de dados, armazenamento de dados, infraestrutura de computação em nuvem e ferramentas de visualização de dados. Recursos financeiros incluem orçamentos para compra de tecnologia, contratação de equipes e gastos operacionais. É importante alocar adequadamente estes recursos para garantir o sucesso do projeto e maximizar o retorno sobre o investimento.

#### Equipe técnica
Um time técnico é responsável por garantir a eficiência e a qualidade de projetos de tecnologia da informação. Composto por profissionais como analistas de negócios, analistas de requisitos, arquitetos de dados, engenheiros de dados, analistas de business intelligence e cientistas de dados, o time trabalha em conjunto para compreender as necessidades dos negócios, coletar e armazenar dados relevantes, e transformá-los em insights valiosos para a tomada de decisões. Eles são essenciais para garantir a eficiência e a eficácia dos projetos de tecnologia da informação e ajudam a garantir que as soluções sejam alinhadas às estratégias de negócios. Abaixo segue o time com os repectivos nomes e funções:

|Nome|Cargo/ Função|E-mail|
|:---|:------------|:-----|
|Membro da equipe 1|Analista de Negócios|membro1@exemplo.com|
|Membro da equipe 2|Analista de Requisitos|membro2@exemplo.com|
|Membro da equipe 3|Arquiteto de Dados|membro3@exemplo.com|
|Membro da equipe 4|Engenheiro de Dados|membro4@exemplo.com|
|Membro da equipe 5|Analista de Business Intelligence|membro5@exemplo.com|
|Membro da equipe 6|Analista de Business Intelligence|membro6@exemplo.com|
|Membro da equipe 7|Cientista de Dados|membro7@exemplo.com|

#### Esecialistas de negócio
Especialistas de negócios são indivíduos altamente qualificados que têm um conhecimento profundo da indústria e das operações de negócios da área. Eles trabalham em colaboração com equipes de tecnologia de dados para identificar oportunidades de melhoria em processos e tomar decisões informadas com base em dados. Eles também ajudam a definir objetivos e métricas claras para o projeto de dados, garantindo que ele esteja alinhado à estratégia de negócios geral da área. A presença de especialistas de negócios é crucial em projetos de dados, pois eles ajudam a garantir que os resultados sejam valiosos e relevantes para a empresa. Abaixo segue o time de especialistas para esse projeto:

<span style="color:red">**Adicione um texto**</span>

|Nome    |Cargo/ Função|E-mail|
|:-------|:------------|:-----|
|Especialista de negócio 1| Função 1| email@exemplo.com|
|Especialista de negócio 2| Função 2| email@exemplo.com|
|Especialista de negócio 3| Função 3| email@exemplo.com|

#### Equipe de infraestrutura
A equipe de infraestrutura é responsável por fornecer a base tecnológica necessária para o sucesso de um projeto de ciência de dados. Eles gerenciam os recursos de computação, armazenamento e rede para suportar a coleta, processamento e análise de grandes quantidades de dados. Além disso, eles também fornecem segurança e backup dos dados, garantindo que eles estejam protegidos contra possíveis falhas ou ameaças. A equipe de infraestrutura é uma parte crucial do projeto de ciência de dados, pois sem uma infraestrutura robusta e confiável, a equipe de ciência de dados não poderá realizar suas tarefas e entregar resultados significativos.

|Nome    |Cargo/ Função|E-mail|
|:-------|:------------|:-----|
|Membro da infraestrutura 1| Líder infraestrutura| infra1@exemplo.com|
|Membro da infraestrutura 2| Infraestrutura | infra2@exemplo.com|
|Membro da infraestrutura 3| Devops | infra3@exemplo.com|

#### Recursos financeiros
<span style="color:red">**Adicione um texto**</span>

### Requisitos do projeto
A análise de requisitos é uma etapa iterativa e pode exigir várias revisões para garantir que todos os requisitos sejam cobertos e validados pelos stakeholders. Além disso, é importante manter uma comunicação clara e frequente com todas as partes interessadas para garantir que todos os requisitos sejam identificados e considerados no projeto.

#### Necessidades de negócio
<span style="color:red">**Adicione um texto**</span>

#### Requisitos funcionais
<span style="color:red">**Adicione um texto**</span>

#### Requisitos técnicos
No que tange ao campo ciência de dados dentro de projetos que envolvem essa área, almeja-se extrair insights significativos sobre os dados do projeto, para os interessados das áreas de negócio, utilizando-se uma abordagem multidisciplinar que combina princípios e práticas das áreas de matemática, estatística, inteligência artificial e engenharia da computação.

|Ferramenta            | Descrição                            |
|:---------------------|:--------------------------------     |
|:simple-github: Git e GitHub|Gerenciar o controle de versões.      |
|:simple-uv: uv|Para gerenciamento de libs do projeto.|
|:simple-python: uv python|Controle de versões do python.        |
|:simple-jupyter:Jupyter notebook|Ambiente para escrever os scripts necessários.|
|:fontawesome-solid-list-check: Python|Realizar as atividades de ETL, análise exploratória dos dados e construção de modelos preditivos, bem como atividades relacionadas.|
|:material-bookshelf: Bibliotecas|Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn e Streamlit.|

#### Requisitos de dados
<span style="color:red">**Adicione um texto**</span>

### Riscos
Os projetos de ciência de dados apresentam alguns riscos que devem ser considerados e gerenciados para garantir o sucesso do projeto. Alguns dos riscos mais comuns incluem:

- Qualidade dos dados: A qualidade dos dados é uma preocupação crítica na ciência de dados, pois dados ruins podem levar a resultados errados ou imprecisos.
- Complexidade do projeto: Projetos de ciência de dados podem ser complexos e exigir recursos avançados, o que pode levar a problemas de escalabilidade e desafios técnicos.
- Segurança dos dados: É importante proteger os dados sensíveis e garantir a privacidade dos indivíduos, o que pode ser desafiador em projetos de ciência de dados.
- Falha de adesão ao projeto: O fracasso na adesão ao projeto pode resultar em baixa qualidade dos dados, atrasos no cronograma e custos excessivos.
- Inconsistência de dados: Diferentes fontes de dados podem fornecer informações inconsistentes, o que pode levar a resultados imprecisos ou equivocados.

É importante identificar e gerenciar estes riscos com antecedência para garantir o sucesso do projeto de ciência de dados.

### Análise custo-benefício
<span style="color:red">**Adicione um texto**</span>

## Mineração de dados
<span style="color:red">**Adicione um texto**</span>

Após as transformações, os dados são armazenados no Data Warehouse corporativo para que outros profissionais envolvidos no projeto possam consumir os dados e atuar nas respectivas especialidades:

- Business intelligence
- Analytics
- Ciência de dados
- Governança dos dados

Todo processo da coleta de dados é influenciado por questões éticas, como a privacidade e a segurança dos dados. A área de governança de dados tem o foco em garantir que sejam cumpridas as leis e regulamentos aplicáveis, incluindo a proteção de dados pessoais, e que os dados coletados sejam usados ​​de maneira responsável e respeitosa.

Em resumo, essa é uma etapa crítica no processo de mineração de dados e requer planejamento cuidadoso e atenção aos detalhes para garantir resultados precisos e confiáveis. Os especialistas do negócio devem selecionar cuidadosamente as fontes de dados e garantir que as práticas de coleta de dados sejam éticas e adequadas às leis e regulamentos aplicáveis.