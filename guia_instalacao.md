# Guia de instalação e execução do projeto

Este documento apresenta os requisitos, as instruções de instalação e os procedimentos necessários para preparar o ambiente e executar os testes da plataforma de avaliação de LLMs.

## 1. Requisitos do sistema

Antes de começar, verifique se o computador possui:

- Windows 10 ou Windows 11
- Conexão com a internet
- Espaço em disco suficiente para instalar os modelos de IA
- Memória RAM compatível com a execução dos modelos escolhidos (8 GB pode servir como referência de entrada, mas não garante desempenho adequado para todos os modelos e computadores)

As ferramentas necessárias são:

| Ferramenta | Finalidade |
|---|---|
| Python 3.12 ou superior | Execução do projeto sem Docker |
| Ollama | Execução local dos modelos de linguagem |
| Docker Desktop | Criação do ambiente isolado (opcional) |
| Streamlit | Execução do painel de resultados em `src/app.py` (opcional) |
| Git (opcional) | Obtenção e atualização do repositório |
| VS Code (opcional) | Edição e visualização dos arquivos |

## 2. Instalação das ferramentas

### 2.1. Python

Acesse o site oficial:

https://www.python.org/downloads/

Baixe e instale o Python 3.12 ou superior.

Durante a instalação no Windows, marque a opção **Add Python to PATH**, quando disponível.

Após a instalação, abra o PowerShell e verifique:

```powershell
python --version
```

O terminal deverá apresentar a versão instalada.

Também é possível verificar o gerenciador de pacotes:

```powershell
python -m pip --version
```

### 2.2. Ollama

Acesse:

https://ollama.com/download

Baixe e instale a versão correspondente ao sistema operacional.

Após a instalação, abra o PowerShell e execute:

```powershell
ollama --version
```

O Ollama é responsável por executar localmente os modelos de linguagem utilizados pelo projeto.

### 2.3. Docker Desktop

Acesse:

https://www.docker.com/products/docker-desktop/

Baixe e instale o Docker Desktop para Windows.

Durante a configuração, utilize o mecanismo baseado em WSL 2, quando disponível. Caso necessário, siga as instruções oficiais de instalação do WSL.

Após a instalação, abra o Docker Desktop e aguarde o Docker Engine iniciar.

Verifique no PowerShell:

```powershell
docker --version
docker compose version
```

Para verificar se o Docker está funcionando, execute:

```powershell
docker run --rm hello-world
```

A mensagem "Hello from Docker!" indica que o teste básico do Docker foi concluído.

### 2.4. Streamlit (opcional)

O painel de resultados, implementado em `src/app.py`, utiliza Streamlit. Depois de criar e ativar o ambiente virtual, conforme a seção 6, instale-o caso ainda não esteja incluído nas dependências do projeto:

```powershell
python -m pip install streamlit
```

Para executar o painel, consulte a seção 9.8.

### 2.5. Git (opcional)

O Git pode ser instalado pelo site:

https://git-scm.com/downloads

Ele permite clonar o repositório e obter atualizações do projeto.

## 3. Obtenção do projeto

Obtenha os arquivos do repositório disponibilizado pelo grupo, por meio de clonagem ou download.

Caso utilize Git, abra o PowerShell na pasta em que deseja armazenar o projeto e execute:

```powershell
git clone URL_DO_REPOSITORIO
```

Substitua `URL_DO_REPOSITORIO` pelo endereço real do repositório.

Entre na pasta do projeto:

```powershell
cd plataforma-avaliacao-llm
```

Os comandos seguintes devem ser executados a partir da raiz do projeto.

## 4. Preparação dos modelos de IA

O projeto utiliza os seguintes modelos:

| Modelo | Utilização |
|---|---|
| qwen2.5:1.5b | Comparação de modelos e teste de regressão |
| llama3.2:3b | Comparação de modelos |
| gemma3:1b | Comparação de modelos |
| qwen2.5:3b | Avaliação pelo LLM Judge |

Para baixar os modelos, execute individualmente:

```powershell
ollama pull qwen2.5:1.5b
ollama pull llama3.2:3b
ollama pull gemma3:1b
ollama pull qwen2.5:3b
```

Os downloads podem levar algum tempo, dependendo da conexão com a internet.

Confira se todos os modelos foram instalados:

```powershell
ollama list
```

### 4.1. Verificação do serviço

O Ollama precisa estar em execução durante os testes que realizam chamadas aos modelos.

Para verificar se a API está respondendo, execute:

```powershell
Invoke-RestMethod http://localhost:11434/api/tags
```

Se o serviço não estiver iniciado, abra o aplicativo Ollama. Caso necessário, inicie-o pelo terminal:

```powershell
ollama serve
```

Não é necessário executar esse comando se o serviço já estiver ativo.

## 5. Execução utilizando Docker (recomendado)

O Docker permite executar os testes em um ambiente isolado, sem precisar instalar as dependências Python diretamente no ambiente principal do computador.

O projeto utiliza uma imagem Python própria, definida no arquivo `Dockerfile`, e instala as dependências declaradas em `requirements.txt`.

### 5.1. Construir a imagem

Para construir a imagem, basta que o Docker Desktop esteja aberto e o Docker Engine iniciado. O Ollama não precisa estar ativo nessa etapa. Abra o terminal na raiz do projeto e execute:

```powershell
docker compose build
```

Na primeira execução, o Docker precisará baixar a imagem base do Python e instalar as dependências.

### 5.2. Executar os testes automatizados

Execute:

```powershell
docker compose run --rm testes
```

O comando cria um contêiner temporário, executa os testes automatizados e remove o contêiner ao finalizar. Se os testes fizerem chamadas à API do Ollama, mantenha o Ollama ativo no computador hospedeiro.

O resultado esperado é a aprovação dos três testes de `tests/test_ollama_client.py`.

### 5.3. Comunicação com o Ollama

O contêiner utiliza o endereço `http://host.docker.internal:11434` para acessar o Ollama instalado no computador hospedeiro.

Essa configuração está definida no arquivo `compose.yaml`.

Portanto, mesmo utilizando Docker, é necessário manter o Ollama e os modelos instalados no computador hospedeiro.

## 6. Execução diretamente pelo Python (sem Docker)

Também é possível executar os testes sem utilizar Docker.

Nesse caso, é necessário ter o Python e o Ollama instalados no computador.

### 6.1. Criar um ambiente virtual

Na raiz do projeto, execute:

```powershell
python -m venv .venv
```

O ambiente virtual mantém as dependências do projeto separadas das demais instalações Python do computador.

### 6.2. Ativar o ambiente virtual

No PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Caso o PowerShell bloqueie a ativação por política de execução, consulte as orientações oficiais do Python ou do PowerShell para habilitar a execução de scripts no ambiente do usuário.

### 6.3. Instalar as dependências

Com o ambiente virtual ativado, execute:

```powershell
python -m pip install -r requirements.txt
```

Esse comando instala as bibliotecas declaradas no arquivo `requirements.txt`, incluindo as dependências necessárias aos testes e aos clientes do projeto. O painel visual também requer `streamlit`; veja a seção 9.8 para conferir sua instalação.

### 6.4. Executar os testes automatizados

Execute:

```powershell
python -m pytest -v
```

O resultado esperado é a aprovação dos três testes automatizados.

## 7. Solução de problemas

### Docker não consegue iniciar

Verifique se o Docker Desktop está aberto e se o Docker Engine terminou de inicializar.

### Ollama não responde

Verifique se o aplicativo está em execução e se a API está disponível na porta 11434.

### Modelo não encontrado

Execute:

```powershell
ollama list
```

Se o modelo necessário não aparecer, faça o download utilizando `ollama pull` e o nome correspondente.

### Docker informa que não encontrou o pytest

Reconstrua a imagem para incorporar as dependências atualizadas:

```powershell
docker compose build --no-cache
```

Depois execute novamente:

```powershell
docker compose run --rm testes
```

### Falha na conexão com o Ollama dentro do Docker

Confira se o Ollama está em execução no computador hospedeiro e se o endereço configurado em `compose.yaml` está correto.

## 8. Observações importantes

- O Docker automatiza a preparação do ambiente Python, mas não instala automaticamente o Ollama nem os modelos de IA.
- Os modelos precisam ser baixados separadamente e ocupam espaço em disco.
- A primeira construção da imagem Docker exige conexão com a internet.
- Os testes automatizados verificam funcionalidades do cliente Ollama; sua aprovação não representa, por si só, a aprovação de todos os experimentos e avaliações do projeto.
- O desempenho e o tempo de execução dos modelos dependem das características do computador utilizado.
- O ambiente Docker deste projeto utiliza Python 3.12, enquanto a execução local pode utilizar outra versão compatível.

## 9. Execução dos experimentos e avaliações

Esta seção apresenta os comandos para executar os experimentos da plataforma. Os comandos devem ser executados no PowerShell, a partir da raiz do projeto, com o ambiente virtual ativado e o Ollama em execução quando houver chamadas aos modelos.

**Importante:** os experimentos desta seção são executados diretamente pelo Python no computador. O serviço Docker `testes`, apresentado na seção 5, executa os testes automatizados; ele não executa automaticamente os experimentos descritos a seguir.

Antes de iniciar, confirme que os modelos necessários estão instalados e que a API do Ollama está respondendo. A comparação e as reavaliações utilizam também o modelo `qwen2.5:3b` como juiz.

### 9.1. Gerar ou recriar o conjunto de casos de teste

O conjunto utilizado pelos experimentos fica em `eval/datasets/test_cases.csv`. Para recriá-lo a partir das mensagens definidas no script, execute:

```powershell
python -m eval.generate_test_cases
```

O script cria 100 registros distribuídos entre seis categorias: Hardware, Software, Rede, Acesso, Instalação e Configuração. Ao final, verifica a quantidade de registros, duplicidade das mensagens, validade das categorias e distribuição dos casos.

A geração não precisa ser repetida antes de cada experimento. Como o script grava no mesmo caminho, faça uma cópia do CSV atual antes de executá-lo caso queira preservar uma versão anterior.

### 9.2. Comparação dos modelos

A comparação executa os 100 casos de `eval/datasets/test_cases.csv` com três modelos classificadores:

- `qwen2.5:1.5b`
- `llama3.2:3b`
- `gemma3:1b`

Para iniciar a comparação, execute:

```powershell
python -m eval.model_comparison
```

O script registra 300 resultados no total (100 por modelo), incluindo a resposta, a categoria esperada, o acerto por correspondência normalizada, o tempo de execução e os tokens informados pelo Ollama. Também chama o avaliador híbrido `LLMJudge` e registra `judge_correct` e `judge_reason`.

O arquivo é salvo em:

```text
eval/results/results_100_metrics.csv
```

**Atenção à diferença entre as métricas:** a coluna `correct` indica a comparação direta da resposta do modelo com a categoria esperada após uma normalização simples. As colunas `judge_correct` e `judge_reason` registram o parecer do avaliador híbrido, que pode consultar o Qwen2.5:3b quando a comparação direta não coincide.

### 9.3. Reavaliação das respostas pelo LLM Judge

A comparação já grava o parecer do Judge em `results_100_metrics.csv`. Este script permite executar novamente a avaliação do juiz sobre as respostas e salvar uma cópia separada dos resultados.

Execute:

```powershell
python -m eval.rejudge_results
```

O script lê `eval/results/results_100_metrics.csv`, reavalia cada resposta com `LLMJudge` e grava o arquivo:

```text
eval/results/results_100_rejudged.csv
```

Essa etapa utiliza o modelo `qwen2.5:3b` quando a comparação feita pelo Python não é suficiente para decidir a resposta.

### 9.4. Avaliação humana

A avaliação humana compara as respostas dos modelos com a análise de uma pessoa. Execute primeiro a comparação e a reavaliação pelo Judge (seções 9.2 e 9.3), pois o script lê `eval/results/results_100_rejudged.csv`.

Para iniciar:

```powershell
python -m eval.human_review
```

O programa apresenta três opções:

1. **Amostra:** avalia 10 mensagens por modelo. Com três modelos, são 30 avaliações no total.
2. **Avaliação completa:** avalia as mensagens disponíveis para todos os modelos. No conjunto atual, são 100 mensagens por modelo, totalizando 300 avaliações.
3. **Quantidade personalizada:** permite informar quantas mensagens serão avaliadas por modelo.

O programa seleciona mensagens que estejam disponíveis para todos os modelos, para permitir a comparação entre eles. Para cada resposta, informe:

- `s` para indicar que a resposta está correta;
- `n` para indicar que a resposta está incorreta;
- `q` para sair. As avaliações já registradas são salvas e podem ser continuadas depois.

Também é possível informar uma justificativa; pressionar Enter deixa a justificativa em branco. Os resultados são gravados em arquivos no formato:

```text
eval/results/human_review_<total>.csv
```

Por exemplo, a opção de amostra gera `human_review_30.csv`; a avaliação completa gera `human_review_300.csv`.

**Para continuar uma avaliação interrompida:** execute novamente o comando e escolha a mesma quantidade que gerou o arquivo existente. O script reconhece a seleção já salva e pula as respostas que já foram preenchidas. Se quiser iniciar outra avaliação com uma seleção diferente, preserve o arquivo anterior e escolha um nome de saída diferente antes de executar; o script não substitui silenciosamente uma seleção incompatível.

### 9.5. Reavaliação das avaliações humanas

Depois de concluir e salvar todas as avaliações humanas, execute:

```powershell
python -m eval.rejudge_human_review
```

O programa lista os arquivos `human_review_*.csv` disponíveis e permite escolher qual será reavaliado. Para cada linha, executa novamente o avaliador híbrido e preserva o parecer anterior do juiz nas colunas `judge_correct_previous` e `judge_reason_previous`.

O resultado é salvo em um novo arquivo com o sufixo `_calibrated`, por exemplo:

```text
eval/results/human_review_30_calibrated.csv
```

O arquivo original é preservado. Se o arquivo calibrado já existir, o programa pergunta se deseja substituí-lo.

**Importante:** confira se todas as avaliações humanas estão preenchidas antes de executar esta etapa. O script de reavaliação não faz uma validação de completude dos campos humanos antes de gerar o arquivo calibrado. O modelo `qwen2.5:3b` deve estar disponível no Ollama.

### 9.6. Análise da concordância e do Kappa de Cohen

Depois de gerar um arquivo `_calibrated.csv`, execute:

```powershell
python -m eval.calibration
```

O programa lista os arquivos calibrados disponíveis em `eval/results/`, solicita a escolha de um deles e apresenta:

- total de avaliações;
- quantidade de concordâncias e discordâncias entre a avaliação humana e a avaliação do juiz;
- percentual de concordância;
- Kappa de Cohen;
- detalhes dos casos discordantes, quando existirem.

Este script apenas lê o CSV escolhido e apresenta a análise no terminal. Ele não chama o Ollama e não cria um novo CSV. Se o Kappa não puder ser calculado porque a concordância esperada é 1, o programa informa que o valor é indefinido.

### 9.7. Teste de regressão de prompts

O teste de regressão compara o desempenho do modelo `qwen2.5:1.5b` com dois prompts: o prompt original e uma versão propositalmente degradada, que instrui o modelo a responder sempre `Hardware`.

O script seleciona 20 casos do conjunto de teste com uma semente fixa (`42`) e utiliza exatamente as mesmas mensagens nos dois cenários. Para executar:

```powershell
python -m eval.regression_test
```

O programa apresenta a acurácia do prompt original, a acurácia do prompt degradado e a diferença entre os resultados. O arquivo com as respostas individuais é salvo em:

```text
eval/results/regression_results_prompt_comparison.csv
```

### 9.8. Painel de resultados

O arquivo `src/app.py` implementa um painel interativo em Streamlit para visualizar um arquivo de avaliação no formato JSON. Ele não lê diretamente os CSVs gerados pelos scripts de comparação e avaliação humana. Portanto, os arquivos `results_100_metrics.csv`, `results_100_rejudged.csv` e `human_review_*.csv` não podem ser carregados diretamente nesse painel na versão atual.

Para instalar o Streamlit, com o ambiente virtual ativado, execute caso a dependência ainda não esteja instalada:

```powershell
python -m pip install streamlit
```

Na raiz do projeto, inicie o painel com:

```powershell
python -m streamlit run src/app.py
```

O Streamlit abrirá o painel no navegador. Na interface, carregue um arquivo `.json` de avaliação. Se nenhum arquivo for carregado, o aplicativo tenta abrir automaticamente:

```text
eval/exemplos/exemplo-avaliacao.json
```

Se esse arquivo de demonstração não estiver presente, carregue um JSON válido pelo campo de upload. O painel não precisa consultar o Ollama para exibir um JSON já preparado.

O JSON deve conter um objeto `execucao`, com os objetos `modelo` e `prompt`, e uma lista não vazia `casos`. Cada item de `casos` precisa ter o campo booleano `acerto`; o campo `erro` pode ser `null` ou um objeto. Um caso com `erro` preenchido não pode ter `acerto: true`.

Exemplo mínimo de estrutura aceita:

```json
{
  "execucao": {
    "modelo": { "id": "qwen2.5:1.5b" },
    "prompt": { "versao": "v1" }
  },
  "casos": [
    {
      "id": "1",
      "chamado": "O monitor não liga.",
      "categoria_esperada": "Hardware",
      "categoria_prevista": "Hardware",
      "acerto": true,
      "erro": null,
      "resposta_original": "Hardware",
      "justificativa": "A categoria corresponde ao problema informado.",
      "tempo_ms": 1200,
      "tokens_entrada": 25,
      "tokens_saida": 1
    }
  ]
}
```

Além de validar a estrutura, o painel mostra a identificação do modelo e a versão do prompt, a quantidade de casos, acertos, falhas de execução, acurácia, uma tabela dos casos e os detalhes do caso selecionado. A acurácia é calculada considerando todos os casos da lista, inclusive aqueles que registram falha de execução.

### 9.9. Arquivos gerados e interpretação

| Arquivo | Conteúdo |
|---|---|
| `eval/datasets/test_cases.csv` | Conjunto de 100 mensagens e categorias esperadas. |
| `eval/results/results_100_metrics.csv` | Respostas dos três modelos, acertos por comparação direta, tempos, tokens e pareceres do Judge. |
| `eval/results/results_100_rejudged.csv` | Resultados da comparação com os pareceres do Judge reexecutados. |
| `eval/results/human_review_<total>.csv` | Avaliações humanas e justificativas. |
| `eval/results/human_review_<total>_calibrated.csv` | Cópia da avaliação humana com a reavaliação do Judge e os campos de histórico. |
| `eval/results/regression_results_prompt_comparison.csv` | Respostas e acurácia dos prompts original e degradado nos mesmos 20 casos. |

Na interpretação dos arquivos, considere:

- **Acurácia da comparação:** proporção de respostas que coincidem com a categoria esperada após a normalização utilizada pelo script.
- **Tempo de execução:** duração registrada para gerar as respostas dos modelos.
- **Tokens:** quantidades de entrada, saída e total informadas pelo Ollama.
- **Avaliação do Judge:** parecer automatizado do avaliador híbrido; não deve ser confundido com a comparação direta registrada em `correct`.
- **Avaliação humana:** julgamento registrado manualmente para cada resposta avaliada.
- **Concordância e Kappa:** medidas de comparação entre as avaliações humanas e as avaliações do juiz no arquivo calibrado.
- **Regressão:** diferença de desempenho entre o prompt original e o prompt degradado nos mesmos 20 casos.

### 9.10. Cuidados ao executar novamente os experimentos

Alguns scripts gravam resultados sempre nos mesmos caminhos. Uma nova execução pode substituir arquivos anteriores:

- a geração de casos pode substituir `eval/datasets/test_cases.csv`;
- a comparação pode substituir `results_100_metrics.csv`;
- a reavaliação geral pode substituir `results_100_rejudged.csv`;
- o teste de regressão pode substituir `regression_results_prompt_comparison.csv`.

Antes de repetir um experimento cujos resultados precisam ser preservados, faça uma cópia ou renomeie os arquivos existentes. A avaliação humana permite continuar um arquivo existente quando a seleção é a mesma; a reavaliação humana preserva o CSV original e grava um arquivo separado com sufixo `_calibrated`.

## 10. Estrutura e funcionalidades dos arquivos Python

Esta seção resume a função de cada um dos dez arquivos Python revisados. Alguns são comandos executáveis pelo usuário; outros são módulos internos importados pelos scripts ou pelo painel.

| Arquivo | Função | Execução direta |
|---|---|---|
| `eval/generate_test_cases.py` | Gera e valida os 100 casos de teste em CSV. | `python -m eval.generate_test_cases` |
| `eval/model_comparison.py` | Executa os três modelos nos 100 casos e registra métricas e pareceres do Judge. | `python -m eval.model_comparison` |
| `eval/rejudge_results.py` | Reavalia as respostas da comparação e grava `results_100_rejudged.csv`. | `python -m eval.rejudge_results` |
| `eval/human_review.py` | Registra a avaliação humana das respostas e permite retomar uma avaliação interrompida. | `python -m eval.human_review` |
| `eval/rejudge_human_review.py` | Reavalia um CSV de avaliação humana e gera a versão `_calibrated.csv`. | `python -m eval.rejudge_human_review` |
| `eval/calibration.py` | Calcula concordância e Kappa de Cohen a partir de um CSV calibrado. | `python -m eval.calibration` |
| `eval/regression_test.py` | Compara o prompt original com o prompt degradado usando 20 casos. | `python -m eval.regression_test` |
| `src/app.py` | Apresenta um painel Streamlit para arquivos JSON de avaliação. | `python -m streamlit run src/app.py` |
| `src/llm_judge.py` | Implementa a lógica híbrida de avaliação das respostas. | Módulo interno; não executar diretamente. |
| `src/ollama_client.py` | Centraliza a comunicação com a API do Ollama e a coleta de métricas. | Módulo interno; não executar diretamente. |

### 10.1. `src/llm_judge.py` — lógica do avaliador

O arquivo implementa a classe `LLMJudge`, responsável por decidir se a resposta de um modelo corresponde à categoria esperada.

A avaliação tem duas etapas:

1. **Comparação com Python:** normaliza o texto esperado e a resposta, removendo espaços excedentes, ignorando diferenças entre maiúsculas e minúsculas e removendo pontuação no final. Se os textos coincidirem após essa normalização, a resposta é marcada como correta sem consultar o modelo juiz.
2. **Avaliação com o modelo juiz:** se os textos não coincidirem, consulta `qwen2.5:3b`. O juiz recebe a mensagem original, a categoria esperada e a resposta do modelo, e deve retornar um JSON com `correct` e `reason`.

Por isso, o avaliador é híbrido: combina uma comparação objetiva feita pelo Python com a análise do Qwen2.5:3b nos demais casos. Em caso de falha na chamada ou de resposta inválida do juiz, o código retorna uma avaliação negativa e uma justificativa de erro.

Esse arquivo é um módulo interno utilizado pelos scripts de avaliação; não precisa ser executado diretamente.

### 10.2. `src/ollama_client.py` — comunicação com o Ollama

O arquivo implementa a classe `OllamaClient`, que centraliza as requisições à API local do Ollama. Ela envia prompts, retorna respostas e disponibiliza métricas como tokens de entrada, tokens de saída, total de tokens e tempos informados pela API.

O endereço do serviço é definido nesta ordem: endereço informado explicitamente ao criar o cliente; variável de ambiente `OLLAMA_BASE_URL`; ou, se nenhum dos dois existir, `http://localhost:11434`.

No `compose.yaml`, o serviço Docker define `OLLAMA_BASE_URL` como `http://host.docker.internal:11434`, para o contêiner acessar o Ollama do computador hospedeiro. Na execução local, o padrão é `http://localhost:11434`. Se a variável de ambiente estiver definida manualmente com outro endereço, ela pode substituir o padrão local.

Esse arquivo é um módulo interno e não precisa ser executado diretamente.

### 10.3. `src/app.py` — painel de resultados

O arquivo implementa uma interface Streamlit para carregar e visualizar avaliações em JSON. Ele valida a estrutura básica do arquivo e apresenta métricas gerais, tabela de casos e detalhes do caso selecionado.

O aplicativo aceita um JSON enviado pela interface. Quando nenhum arquivo é enviado, tenta abrir `eval/exemplos/exemplo-avaliacao.json`. O painel não lê diretamente os CSVs de experimentos produzidos pelos demais scripts. Portanto, a existência do painel não significa que os resultados CSV já estejam integrados a ele.

A biblioteca Streamlit é necessária para executar o painel; consulte a seção 9.8 para instalação, comando de inicialização e formato do JSON.

### 10.4. `eval/generate_test_cases.py` — geração dos casos

O script contém mensagens de suporte distribuídas entre Hardware, Software, Rede, Acesso, Instalação e Configuração. Ele grava os dados em `eval/datasets/test_cases.csv` e valida o total de 100 registros, a ausência de mensagens duplicadas, as categorias e a distribuição. A distribuição definida no código é de 16 ou 17 mensagens por categoria.

### 10.5. `eval/model_comparison.py` — comparação dos modelos

O script lê o CSV de casos, envia cada mensagem aos três modelos de classificação, calcula o acerto por comparação normalizada e coleta tempo e tokens. Também utiliza `LLMJudge` para registrar um parecer automatizado por resposta. O resultado é salvo em `eval/results/results_100_metrics.csv`.

### 10.6. `eval/rejudge_results.py` — reavaliação dos resultados

O script lê `results_100_metrics.csv`, reavalia cada resposta com `LLMJudge` e grava `results_100_rejudged.csv`. Ele não realiza a avaliação humana; seu objetivo é produzir uma saída separada com o parecer do juiz reexecutado.

### 10.7. `eval/human_review.py` — avaliação humana

O script lê `results_100_rejudged.csv`, permite escolher uma amostra de 10 mensagens por modelo, a avaliação completa ou uma quantidade personalizada. Registra `human_correct` e `human_reason` em `human_review_<total>.csv`. Salva cada resposta após a avaliação e permite continuar uma avaliação interrompida, desde que a mesma seleção seja retomada.

### 10.8. `eval/rejudge_human_review.py` — reavaliação do arquivo humano

O script lista arquivos de avaliação humana que ainda não tenham o sufixo `_calibrated`, permite selecionar um arquivo e reavalia as respostas com `LLMJudge`. O parecer anterior do juiz é preservado nas colunas `judge_correct_previous` e `judge_reason_previous`; o novo parecer é registrado em `judge_correct` e `judge_reason`, com a versão `hybrid_qwen2.5:3b`. A saída recebe o sufixo `_calibrated`.

### 10.9. `eval/calibration.py` — análise de concordância

O script lê um arquivo `_calibrated.csv`, verifica a presença das colunas necessárias e calcula a concordância percentual e o Kappa de Cohen entre `human_correct` e `judge_correct`. Também lista os casos em que houve discordância. Ele não chama o modelo e não modifica o CSV.

### 10.10. `eval/regression_test.py` — teste de regressão

O script usa `qwen2.5:1.5b`, seleciona 20 casos com a semente `42` e envia cada mensagem com o prompt original e com o prompt degradado. Calcula as duas acurácias e grava as respostas em `eval/results/regression_results_prompt_comparison.csv`.

### 10.11. Ordem recomendada para análise de concordância

Quando o objetivo for comparar a avaliação humana com a avaliação do LLM Judge, siga esta sequência:

1. Confira se `eval/datasets/test_cases.csv` existe; se precisar recriá-lo, execute `python -m eval.generate_test_cases`.
2. Execute `python -m eval.model_comparison` para gerar os resultados dos modelos.
3. Execute `python -m eval.rejudge_results` para gerar `results_100_rejudged.csv`.
4. Execute `python -m eval.human_review` e conclua as avaliações humanas.
5. Execute `python -m eval.rejudge_human_review` para gerar o arquivo `_calibrated.csv`.
6. Execute `python -m eval.calibration` para calcular a concordância e o Kappa de Cohen.

O teste de regressão (`python -m eval.regression_test`) é um experimento separado e pode ser executado independentemente, desde que o conjunto de casos e o modelo `qwen2.5:1.5b` estejam disponíveis.
