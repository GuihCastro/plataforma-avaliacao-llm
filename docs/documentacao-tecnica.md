# Documentação técnica — T17

**Versão:** revisão documental de 30/11/2026
**Base histórica:** primeira versão preparada na branch `docs/t17-documentacao-e-evidencias`, no merge do PR #9 (`3b9e07c`).
**Escopo:** documentar a implementação encontrada nesta branch; não representa aprovação de critérios de avaliação pela equipe.

## 1. Visão geral e arquitetura

O projeto avalia modelos de linguagem na classificação de chamados de suporte em português. Há scripts de execução por linha de comando, CSVs históricos e um painel Streamlit para consultar resultados já gravados. O painel não executa modelos ao ser aberto.

```mermaid
flowchart LR
    A["eval/datasets/test_cases.csv"] --> B["eval/model_comparison.py"]
    B -->|geração de classificação| C["OllamaClient"]
    C --> D["Ollama: Qwen 2.5 1.5B, Llama 3.2 3B, Gemma 3 1B"]
    D -->|resposta do modelo| B
    B -->|resposta, chamado e categoria esperada| E["LLMJudge híbrido"]
    E -->|se não houver correspondência exata| C
    C -->|requisição de avaliação| F["Ollama: qwen2.5:3b"]
    F -->|resposta do juiz| C
    C -->|resultado do juiz| E
    E -->|judge_correct e judge_reason| B
    B --> G["CSV de saída selecionado e metadados JSON"]
    G --> H["src/app.py"]
    I["CSV de regressão arquivado"] --> H
    H --> J["src/results_csv.py"]
    J --> K["Painel Streamlit: resumo e consulta por caso"]
```

No fluxo de comparação, `eval/model_comparison.py` lê a bateria de casos, solicita gerações ao Ollama e grava um registro por modelo e chamado. O campo `correct` registra a comparação textual feita pelo script; o parecer do `LLMJudge` é armazenado separadamente em `judge_correct` e `judge_reason`. O juiz primeiro compara textos normalizados em Python e chama `qwen2.5:3b` quando não encontra correspondência exata.

O painel lê os CSVs locais por meio de `src/results_csv.py`. Em **Resultados do projeto**, resume os modelos e permite consultar casos individuais. Em **Regressão de prompts**, abre um CSV arquivado. As duas opções são consultas aos arquivos existentes, não novas avaliações.

## 2. Instalação e execução

Os comandos abaixo são para Windows PowerShell, executados na pasta raiz do repositório. O [guia de instalação](../guia_instalacao.md) contém instruções adicionais para Docker e Ollama.

1. Instale Git e Python 3.12 ou superior. Clone o repositório e entre na pasta:

   ```powershell
   git clone https://github.com/GuihCastro/plataforma-avaliacao-llm.git
   cd plataforma-avaliacao-llm
   ```

2. Crie o ambiente virtual e instale as dependências declaradas em `requirements.txt`:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. Inicie o painel:

   ```powershell
   .\.venv\Scripts\python.exe -m streamlit run src\app.py
   ```

   O Streamlit informa o endereço local no terminal e normalmente abre o navegador. O painel consulta os CSVs empacotados no repositório; abrir os resultados existentes não requer Ollama.

4. Para executar avaliações novas, instale e inicie o Ollama e baixe os modelos antes da execução:

   ```powershell
   ollama pull qwen2.5:1.5b
   ollama pull llama3.2:3b
   ollama pull gemma3:1b
   ollama pull qwen2.5:3b
   ```

   O cliente usa `http://localhost:11434` por padrão. `OLLAMA_BASE_URL` permite indicar outro endereço. Veja as instruções de serviço e diagnóstico no [guia de instalação](../guia_instalacao.md).

## 3. Decisões de arquitetura observáveis

O código comprova as escolhas implementadas abaixo. As justificativas para Streamlit, CSV, Ollama local e Docker Compose foram informadas por Guilherme nesta etapa; não se afirma que já estivessem registradas anteriormente. Elas documentam as motivações relatadas, não uma avaliação formal de alternativas ou manifestação coletiva da equipe.

| Escolha observável | Contexto e evidência disponível | Alternativas documentadas |
|---|---|---|
| Desenvolver o painel com Streamlit. | `src/app.py` implementa o painel Python e o comando de inicialização documentado é `streamlit run src\app.py`. | Não há registro de avaliação formal de frameworks de frontend alternativos. |
| Invocar modelos por meio do Ollama e da API HTTP local. | `src/ollama_client.py` implementa `/api/generate`, lista os modelos aceitos e usa `localhost:11434` como padrão. | Não há comparação registrada com provedores hospedados; não se presume que tenham sido avaliados. |
| Persistir entradas e resultados em CSV. | `eval/model_comparison.py`, `eval/regression_test.py` e `src/app.py` leem ou gravam CSVs. | Não há registro de avaliação formal de banco de dados ou outros formatos; a justificativa informada limita-se à suficiência do CSV no escopo atual. |
| Usar Docker Compose para os serviços. | [`compose.yaml`](../compose.yaml) define `ollama` e `app`; o app é construído com o [`Dockerfile`](../Dockerfile), publica a porta 8501, configura `OLLAMA_HOST=http://ollama:11434` e depende do serviço Ollama. O serviço Ollama publica a porta 11434 e mantém seus dados no volume `ollama_data`. | A configuração atual reúne o painel e Ollama; não há registro de uma avaliação formal de alternativas de orquestração. |
| Usar uma avaliação híbrida no juiz. | `src/llm_judge.py` resolve correspondências após normalização em Python e chama `qwen2.5:3b` nos demais casos. | Uma avaliação exclusivamente por LLM não aparece como alternativa deliberada nos registros consultados. |
| Manter o painel como leitor de resultados gravados. | `src/app.py` carrega arquivos locais; o README informa que a consulta não inicia o Ollama. | Execução de modelos dentro do painel não está implementada; não há registro de decisão formal sobre essa alternativa. |

### Justificativas informadas nesta etapa

| Escolha | Justificativa informada por Guilherme |
|---|---|
| Streamlit | Montar o painel rapidamente em Python, sem desenvolver um frontend separado. |
| CSV | Armazenar e consultar resultados de forma simples e inspecionável, suficiente para o escopo atual. |
| Ollama local | Executar os modelos no próprio ambiente, sem depender de uma API externa paga. |
| Docker Compose | Reunir o painel e Ollama em uma configuração reproduzível. |

### Pendências de arquitetura

- **SQLite:** a persistência observada é em CSV; adoção de SQLite e seu esquema continuam pendentes de decisão.
- **Execução pelo painel:** o painel consulta arquivos, mas não inicia avaliações. A execução integrada pela interface continua pendente.
- **Versões dos prompts:** `src/results_csv.py` aceita a coluna opcional `prompt_version`, mas o CSV de resultados atual não a contém. A identificação/versionamento dos prompts das avaliações permanece pendente.

## 4. Referência da interface

O painel é iniciado por `streamlit run src\app.py` e oferece estas fontes:

| Fonte | Arquivo usado | O que consultar |
|---|---|---|
| **Resultados do projeto** | `eval/results/results_100_metrics.csv` | Resumo por modelo, incluindo casos, acertos, acurácia, latência e tokens. Escolha um modelo para ver os casos, a resposta e o parecer do juiz quando disponível. |
| **Regressão de prompts** | `eval/results/results_old/regression_results_prompt_comparison.csv` | Total de pares, acertos e acurácia do prompt original e degradado, variação em pontos percentuais, sinalização de queda/estabilidade/melhora e consulta das respostas de cada chamado. A tela identifica o experimento como arquivado. |
| **Demonstração JSON** | `eval/exemplos/exemplo-avaliacao.json` | Exemplo sintético conforme o contrato de avaliação. A demonstração é identificada na tela. |
| **Carregar arquivo** | Arquivo selecionado pelo usuário | Upload de JSON ou CSV; o painel valida os formatos reconhecidos e informa erros de leitura ou conteúdo inválido. |

No CSV de resultados, cada modelo pode ser selecionado para consultar seus registros. No CSV de regressão, selecione um chamado para ver categoria esperada e as duas respostas. Os nomes de modelos exibidos vêm dos dados carregados; essa tela não troca nem executa o modelo.

## 5. Dados e modelos

### Origem, tratamento e licenças

O [documento de origem e licenças](origem-dados-e-licencas.md) separa a confirmação de procedência informada por Guilherme nesta interação da análise estrutural já existente e registra as licenças dos pesos identificados na comparação real. Essa confirmação não atribui autoria individual nem define licença para o dataset ou para as saídas.

| Conjunto/componente | Origem e tratamento observados | Licença e pendências |
|---|---|---|
| Bateria `eval/datasets/test_cases.csv` | Guilherme confirmou nesta interação que os 100 chamados, incluindo os exemplos iniciais, foram criados artificialmente para o projeto, sem copiar bases externas ou chamados reais. A análise estrutural independente está em [`relatorio_qualidade_dados.md`](relatorio_qualidade_dados.md); nenhuma autoria individual é atribuída. | A licença específica do dataset não foi definida nesta confirmação. A MIT do projeto não é atribuída automaticamente aos dados. |
| Resultados dos modelos | `eval/model_comparison.py` envia os chamados ao Ollama, grava respostas, tempos e tokens; `correct` é calculado por comparação textual normalizada e os campos do juiz ficam separados. | As licenças dos pesos estão identificadas em [origem e licenças](origem-dados-e-licencas.md); elas não determinam automaticamente a licença das saídas ou dos CSVs de resultados, que permanece indefinida nesta confirmação. |
| CSV de regressão | `eval/regression_test.py` amostra 20 chamados com semente `42`, consulta `qwen2.5:1.5b` com prompt original e degradado e grava ambas as respostas e vereditos. O arquivo em `results_old` é a cópia arquivada consultada pelo painel. | Licença específica dos dados e das saídas do CSV de regressão não está definida nesta confirmação. |
| Revisão humana e calibração | `eval/human_review.py` grava vereditos humanos em CSV; os scripts de reavaliação acrescentam resultados e identificam a versão do juiz. `eval.calibration` calcula concordância a partir do CSV calibrado. | O repositório não registra nomes dos anotadores ou termos específicos para redistribuir essas avaliações. Confirmar consentimento, autoria e licença. |
| Modelos Ollama | Os quatro modelos, suas funções, digests e quantizações registrados no sidecar da execução real `20261126-200844` constam em [origem e licenças](origem-dados-e-licencas.md). Os pesos não são versionados neste repositório. | As licenças identificadas são distintas da MIT do projeto e entre si. A licença Qwen Research do juiz `qwen2.5:3b` restringe o uso a fins não comerciais de pesquisa ou avaliação; não é a Apache 2.0 do classificador `qwen2.5:1.5b`. |

### Bateria e comparação de modelos

`eval/datasets/test_cases.csv` contém 100 chamados distintos, distribuídos em seis categorias. `eval/results/results_100_metrics.csv` contém 300 linhas: 100 para cada um de `qwen2.5:1.5b`, `llama3.2:3b` e `gemma3:1b`. A contagem recalculada do campo `correct` nesse CSV é:

| Modelo | Acertos no CSV | Registros |
|---|---:|---:|
| `qwen2.5:1.5b` | 46 | 100 |
| `llama3.2:3b` | 24 | 100 |
| `gemma3:1b` | 32 | 100 |

O CSV acima é a comparação histórica consultada pelo painel. A divergência apontada em versões anteriores foi reconciliada: [Métricas de consumo](Metricas_consumo.md) agora distingue esses resultados históricos (46/24/32) da comparação real `20261126-200844` (52/20/38). A comparação real avaliou os mesmos 100 chamados por modelo; consulte o [relatório](comparacao-20261126-200844.md) e o [log original](../evidencias/comparacao-20261126-200844.txt). Os valores e tempos das duas execuções não devem ser combinados.

### Regressão arquivada, execução real e fontes selecionadas

O arquivo histórico `eval/results/results_old/regression_results_prompt_comparison.csv`, exibido pelo painel, contém 20 pares e 20 chamados distintos: 10 acertos no prompt original (50%) e 3 no degradado (15%), diferença de −35 pontos percentuais. Esse registro arquivado permanece distinto da execução real `20261123-213619`, que também avaliou 20 chamados distintos e obteve 10 acertos originais (50%) e zero degradados (0%), queda de 50 pontos percentuais. Consulte o [relatório real](regressao-20261123-213619.md) e o [log original](../evidencias/regressao-20261123-213619.txt).

Guilherme confirmou a comparação real `20261126-200844` e a regressão real `20261123-213619` como fontes selecionadas para o relatório final; essa confirmação não representa manifestações dos demais integrantes. Os CSVs históricos permanecem preservados e o painel continua abrindo-os por padrão. A reconciliação dos números está concluída, sem combinar execuções.

### Revisão humana e calibração

`eval/results/human_review_30.csv` contém 30 linhas: 10 por modelo para os mesmos 10 chamados distintos. Logo, as 30 avaliações não representam 30 situações independentes. O arquivo calibrado, `eval/results/human_review_30_calibrated.csv`, preserva essa mesma distribuição. O resultado de concordância descrito em [Calibração do LLM Judge](relatorio_calibracao_judge.md) se aplica a essa amostra limitada.

`eval.calibration` apresenta uma lista dos CSVs calibrados disponíveis, permite escolher um arquivo interativamente e calcula concordância e Kappa lendo esse arquivo local. Esse cálculo não chama Ollama. É diferente de `eval.rejudge_results` e `eval.rejudge_human_review`, que passam respostas por `LLMJudge` e podem chamar `qwen2.5:3b` quando a comparação normalizada não resolve o caso.

## 6. Reprodução das avaliações

Execute os comandos na raiz do repositório, com as dependências instaladas. As avaliações que chamam modelos necessitam do Ollama em execução e dos modelos correspondentes baixados.

### Comparação dos três modelos

```powershell
.\.venv\Scripts\python.exe -m eval.model_comparison --output eval/results/comparison_nova.csv
```

O argumento `--output` é obrigatório e deve apontar para um CSV que ainda não exista. O script verifica previamente os três classificadores e o modelo `qwen2.5:3b`; se algum estiver indisponível, não inicia a bateria. São registrados 100 casos para cada classificador, com gravação incremental e um arquivo JSON de metadados ao lado do CSV. O arquivo histórico `eval/results/results_100_metrics.csv` não é substituído. O juiz híbrido mantém suas decisões em `judge_correct` e `judge_reason`, e as métricas das chamadas adicionais ao juiz ficam separadas das métricas de geração classificadora. Um `judge_correct` vazio indica que não houve veredito válido (por exemplo, JSON inválido); `false` indica um julgamento negativo válido, e `judge_error` registra falhas de avaliação. Uma resposta classificadora vazia é registrada como falha e não é enviada ao juiz.

### Regressão de prompts

```powershell
.\.venv\Scripts\python.exe -m eval.regression_test
```

O código seleciona 20 casos com semente `42`, consulta o modelo `qwen2.5:1.5b` com cada um dos dois prompts (40 gerações) e grava `eval/results/regression_results_prompt_comparison.csv`. Esse caminho de saída é diferente do CSV em `results_old` usado pelo painel; uma nova execução não atualiza automaticamente o arquivo arquivado. O relatório do experimento pode ser consultado em [Teste de Regressão de Prompt](Teste_regressao.md).

### Revisão humana e reavaliação do juiz

`human_review` é uma etapa interativa de anotação humana; `rejudge_results` e `rejudge_human_review` chamam o juiz e podem fazer requisições ao Ollama:

```powershell
.\.venv\Scripts\python.exe -m eval.rejudge_results
.\.venv\Scripts\python.exe -m eval.human_review
.\.venv\Scripts\python.exe -m eval.rejudge_human_review
```

Leia [Reavaliação das avaliações humanas](Reavaliacao_human_review.md) e [Calibração do LLM Judge](LLM_judge_calibracao.md) antes de executar essas etapas. Confira os caminhos de entrada e saída: os scripts geram ou substituem arquivos CSV.

### Cálculo local da calibração

```powershell
.\.venv\Scripts\python.exe -m eval.calibration
```

O programa pede que o usuário escolha um CSV calibrado em `eval/results` e calcula as métricas a partir dos campos existentes. Não precisa de Ollama nem reavalia as respostas.

## 7. Testes e integração contínua

Para validar as leituras, cálculos e interface sem executar modelos:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests/test_app.py tests/test_results_csv.py
```

Como registro histórico da verificação focada da T11, foram relatados **17 testes e 16 subtestes aprovados**; esse resultado não é uma execução desta atualização. O histórico está em [PROMPTS.md](../PROMPTS.md).

O workflow [`tests.yml`](../.github/workflows/tests.yml) instala as dependências e executa `python -m pytest -q tests/`; ele não inicia nem configura um serviço Ollama. Em [`test_ollama_client.py`](../tests/test_ollama_client.py), as requisições de geração são simuladas com `patch` de `requests.post` e respostas mockadas; os casos de erro de conexão e HTTP também são simulados. Portanto, esses testes não dependem de Ollama ou de modelos instalados, e não comprovam conectividade real nem execução de modelos.

A CI da tag `v1.0` foi aprovada: [execução do GitHub Actions 45918634750](https://github.com/GuihCastro/plataforma-avaliacao-llm/actions/runs/45918634750), commit `7f6c641a3d487979b38bfc02f510acd10d448ace`, conclusão `Success`, com `43 passed, 16 subtests passed in 3.89s`. A [captura da execução](../evidencias/imagens/ci-v1.0.png) está disponível. O registro de 19/11/2026 sobre ausência de CI, preservado em [evidencias/README.md](../evidencias/README.md), é histórico e anterior a essa evidência. A cobertura percentual ainda não foi medida.

O [`compose.yaml`](../compose.yaml) atual configura os serviços `app` e `ollama`. O [`Dockerfile`](../Dockerfile) inicia o Streamlit na porta 8501; o Compose configura o app para acessar Ollama em `http://ollama:11434`. A validação **inicial** do Compose, registrada em [`evidencias/README.md`](../evidencias/README.md), conferiu a inicialização e a interface, mas não incluiu inferência nem teste da comunicação entre o backend e Ollama. Isso é distinto das execuções reais posteriores: a regressão `20261123-213619` tem [relatório](regressao-20261123-213619.md) e [log](../evidencias/regressao-20261123-213619.txt) próprios; a comparação `20261126-200844` também tem [relatório](comparacao-20261126-200844.md) e [log](../evidencias/comparacao-20261126-200844.txt) próprios.

## 8. Segurança, privacidade e limitações

- O cliente aponta para o Ollama local por padrão. Se `OLLAMA_BASE_URL` for configurado para outro host, os prompts e chamados enviados ao modelo serão encaminhados a esse host; confirme que ele é autorizado para os dados usados.
- Os CSVs contêm texto de chamados, respostas e pareceres. Não inclua dados pessoais ou confidenciais reais sem autorização e revisão; o repositório não demonstra um mecanismo automático de anonimização.
- O cliente não mostra configuração de autenticação para a API Ollama. Não exponha essa API ou o painel a redes não confiáveis sem controles adicionais.
- A métrica `correct` da comparação de modelos é baseada em igualdade textual após normalização simples no script; ela pode classificar como erro uma resposta semanticamente adequada com texto diferente. O resultado do juiz é armazenado em campos separados.
- As amostras arquivadas são limitadas. Os 20 pares da regressão são uma execução específica; os 30 registros de revisão humana são apenas 10 chamados repetidos entre três modelos. Não generalize esses números para todos os chamados.
- A reconciliação dos números foi concluída: os resultados históricos estão separados da comparação real, assim como a regressão arquivada da regressão real. A comparação e a regressão reais selecionadas por Guilherme têm relatórios e logs próprios; não combine seus dados com os históricos.
- O vídeo mantido em [`evidencias/videos/video-demonstracao.mp4`](../evidencias/videos/video-demonstracao.mp4) dura 1 min 42,891 s (aproximadamente 1 min 43 s) e não atende ao intervalo solicitado de 3–5 minutos. A CI aprovada na tag `v1.0` está documentada acima. A ressalva sobre ausência de inferência refere-se somente à validação inicial do Compose, não às execuções reais posteriores. As justificativas arquiteturais informadas por Guilherme não equivalem a avaliação formal de alternativas nem a manifestações dos demais integrantes. Guilherme confirmou a procedência sintética dos chamados, e as licenças dos quatro modelos foram identificadas em [origem e licenças](origem-dados-e-licencas.md); permanecem pendentes as licenças específicas do dataset e dos resultados.
- SQLite, execução de avaliações pelo painel e identificação das versões dos prompts continuam pendentes; consulte a lista de pendências de arquitetura acima.
- Três falhas analisadas estão descritas em [Analise_erros.md](Analise_erros.md): [Qwen — webcam classificada como instalação](https://github.com/GuihCastro/plataforma-avaliacao-llm/blob/main/docs/Analise_erros.md#L11), [Qwen — faixa preta no monitor classificada como instalação](https://github.com/GuihCastro/plataforma-avaliacao-llm/blob/main/docs/Analise_erros.md#L20) e [Llama — conexão cabeada classificada como acesso](https://github.com/GuihCastro/plataforma-avaliacao-llm/blob/main/docs/Analise_erros.md#L29).

## 9. Manual do usuário

### Abrir o painel no Windows

1. Abra o PowerShell na pasta onde deseja guardar o projeto e clone o repositório:

   ```powershell
   git clone https://github.com/GuihCastro/plataforma-avaliacao-llm.git
   cd plataforma-avaliacao-llm
   ```

2. Crie e prepare o ambiente Python:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. Inicie o painel:

   ```powershell
   .\.venv\Scripts\python.exe -m streamlit run src\app.py
   ```

4. Abra o endereço local informado pelo Streamlit, se o navegador não abrir automaticamente.

### Consultar resultados dos modelos

1. Em **Fonte dos resultados**, selecione **Resultados do projeto**.
2. Compare as linhas de resumo para ver casos, acertos, acurácia, latência e tokens.
3. Em **Modelo para consultar**, escolha o modelo cujos chamados deseja inspecionar.
4. Na lista de casos, selecione o registro para consultar o chamado, a resposta gravada e o parecer do juiz quando disponível.

Essa consulta usa resultados gravados e não inicia o Ollama.

### Consultar a regressão arquivada

1. Em **Fonte dos resultados**, selecione **Regressão de prompts**.
2. Confirme que a tela identifica o experimento como arquivado e mostra o CSV de origem.
3. Compare as métricas do prompt original e do degradado. Na versão documentada, a amostra mostra 20 pares, 50%, 15% e −35 p.p.
4. Em **Selecionar chamado**, escolha um registro para comparar categoria esperada e respostas dos dois prompts.

O resultado exibido pertence ao CSV arquivado; não é uma execução nova nem a seleção definitiva da bateria da T16.
