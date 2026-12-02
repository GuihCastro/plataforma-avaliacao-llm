# Documentação técnica — Plataforma de Avaliação de LLMs

Revisão: 01/12/2026. Base consultada: commit `f77797f21757c9af03f907c5bf2ca507514c8e2b`, após o PR 27. Este guia descreve o comportamento implementado e distingue evidências existentes de procedimentos para novas execuções.

O [trabalho de pesquisa](pesquisa-abnt.pdf) apresenta o estudo acadêmico; este documento explica instalação, uso, manutenção e reprodução. Os experimentos selecionados são a comparação `20261126-200844` e a regressão `20261123-213619`. O painel abre outros arquivos, históricos, por padrão.

## 1. Visão geral e arquitetura

A plataforma compara classificadores de chamados de TI em português. Scripts Python realizam as avaliações; Ollama executa os modelos; CSV e JSON preservam as saídas; Streamlit apresenta arquivos já gravados. Abrir o painel não executa modelos.

```mermaid
flowchart TD
    D["Dataset: texto e categoria"] --> E["Scripts de avaliação Python"]
    E <--> C["Cliente HTTP / Ollama"]
    E --> J["LLMJudge: igualdade em Python; LLM nos demais casos"]
    J <--> C
    E --> R["CSV de resultados e metadados JSON"]
    R --> P["Painel Streamlit: leitura e consulta"]
```

Na comparação, cada chamado passa pelos três classificadores. `correct` registra igualdade textual normalizada com o gabarito. O `LLMJudge` resolve correspondências em Python e só consulta `qwen2.5:3b` nos demais casos. Seus vereditos e métricas ficam em campos próprios. Na regressão, o mesmo chamado é submetido a dois prompts; não há juiz.

O painel usa `src/results_csv.py` para ler os arquivos. A interface consulta os resultados e mostra erros de leitura ou formato; não oferece uma API FastAPI nem endpoint de inferência próprio. A API HTTP chamada pelo cliente pertence ao Ollama.

## 2. Instalação e execução

### 2.1 Pré-requisitos

- Git e acesso à internet para clonar, instalar dependências e baixar imagens e pesos.
- Docker Desktop com mecanismo Linux e Docker Compose. No Windows, mantenha o WSL atualizado e o Docker Desktop iniciado. Confira `docker version` e `docker compose version` antes de continuar.
- Espaço para imagens, resultados e cerca de 5,7 GB de pesos dos quatro modelos identificados, além de seus arquivos auxiliares. A memória necessária depende dos modelos e da configuração; o projeto não estabelece um mínimo de RAM validado para todos os ambientes.
- Para a alternativa sem Docker: Python 3.11, versão usada pela imagem e pela CI, e Ollama instalado separadamente quando houver inferência. Apenas consultar CSVs não requer modelos.

Os exemplos seguintes usam PowerShell, na raiz do repositório. A ativação de `.venv` não é necessária para comandos Docker.

```powershell
git clone https://github.com/GuihCastro/plataforma-avaliacao-llm.git
cd plataforma-avaliacao-llm
docker compose up -d --build
docker compose ps
```

Abra [http://localhost:8501](http://localhost:8501). O comando inicia os serviços `app` e `ollama`; a primeira construção pode demorar. O serviço Ollama não baixa automaticamente os modelos. A configuração atual do [`compose.yaml`](../compose.yaml) compartilha `./eval` em `/app/eval`, publica as portas 8501/11434 e mantém os pesos no volume `ollama_data`.

Para novas inferências, baixe os quatro modelos:

```powershell
docker compose exec ollama ollama pull qwen2.5:1.5b
docker compose exec ollama ollama pull llama3.2:3b
docker compose exec ollama ollama pull gemma3:1b
docker compose exec ollama ollama pull qwen2.5:3b
docker compose exec ollama ollama list
```

As tags podem passar a apontar para pesos diferentes. Compare o identificador instalado com os digests preservados no [registro de origem e licenças](origem-dados-e-licencas.md). Os comandos repetem o procedimento; não garantem pesos ou respostas idênticos aos de novembro.

### 2.2 Configuração de ambiente

| Configuração | Uso e precedência |
|---|---|
| Argumento `base_url` de `OllamaClient` | Tem prioridade quando fornecido ao construtor. |
| `OLLAMA_BASE_URL` | Endereço do servidor; tem prioridade sobre `OLLAMA_HOST` no cliente. Exemplo local: `http://localhost:11434`. |
| `OLLAMA_HOST` | Alternativa aceita pelo cliente. O Compose define `http://ollama:11434` no serviço `app`. No próprio servidor Ollama, essa variável também tem função de configuração do serviço. |
| Padrão do cliente | `http://localhost:11434`, se nenhuma opção anterior estiver definida. |

Não há chave de API exigida para a configuração local documentada. O cliente não implementa autenticação da API. Não substitua o nome `ollama` por `localhost` dentro do contêiner: ali, `localhost` identifica o próprio contêiner `app`.

Para confirmar a conectividade e listar modelos, sem gerar respostas:

```powershell
docker compose exec -T app python -c "from src.ollama_client import OllamaClient; c=OllamaClient(); print(c.base_url); print([m['name'] for m in c.list_models()])"
```

### 2.3 Alternativa sem Docker

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run src\app.py
```

Para inferência nessa alternativa, inicie o Ollama local e use `ollama pull` para os mesmos quatro modelos. O [`guia_instalacao.md`](../guia_instalacao.md) complementa a instalação. As dependências não estão fixadas em um lockfile; versões instaladas em outra data podem divergir da rodada original.

### 2.4 Diagnóstico e encerramento

| Situação | Ação |
|---|---|
| `service "ollama" is not running` | Execute `docker compose up -d` e confira `docker compose ps`. |
| Modelo ausente na pré-verificação | Execute o `ollama pull` correspondente dentro do serviço e confira `ollama list`. |
| Painel não abre | Confira a porta 8501 e use `docker compose logs --tail=100 app`. |
| Erro de acesso ao Ollama | Confira as variáveis acima e use `docker compose logs --tail=100 ollama`. |
| Pasta de saída ausente | Crie a pasta antes da comparação; o script exige diretório existente e arquivos novos. |
| CSV ou sidecar já existente | Escolha outro identificador de rodada; não apague os arquivos para contornar a proteção. |

Use `docker compose stop` para interromper os serviços e `docker compose up -d` para retomá-los. `docker compose down` remove os contêineres e a rede, preservando o volume nomeado. Acrescentar `-v` remove também o volume dos pesos; isso exige baixá-los novamente.

## 3. Registros de decisão de arquitetura

Os quatro registros abaixo organizam as escolhas implementadas e as justificativas informadas por Guilherme. A comparação com alternativas é documental e retrospectiva: não afirma que houve um benchmark de soluções, uma decisão formal anterior ou votação dos demais integrantes. “Não adotada” descreve o estado atual do projeto.

### ADR 01 — Interface Streamlit

- **Contexto:** o projeto precisa consultar tabelas, métricas e casos individuais em uma entrega pequena feita em Python.
- **Decisão implementada:** usar Streamlit e manter o painel como leitor de resultados gravados.
- **Alternativas não adotadas:** um frontend JavaScript separado exigiria outra aplicação e uma camada de comunicação; uma interface apenas de terminal não oferece a consulta visual já implementada. Essas alternativas não foram comparadas experimentalmente.
- **Consequência:** implantação simples, mas a interface não agenda nem inicia experimentos.

### ADR 02 — Persistência em CSV e sidecar JSON

- **Contexto:** a bateria tem 100 chamados e é necessário conferir respostas e métricas sem uma infraestrutura de banco.
- **Decisão implementada:** armazenar entradas e resultados em CSV; guardar configuração e chamadas da comparação em JSON lateral.
- **Alternativas não adotadas:** SQLite permitiria consultas e transações, mas adicionaria esquema e acesso próprios; um banco remoto acrescentaria operação de serviço. A migração para SQLite permanece uma possibilidade, sem decisão de implementação.
- **Consequência:** arquivos fáceis de inspecionar; não há controle transacional de múltiplos escritores ou catálogo de execuções no painel.

### ADR 03 — Inferência local por Ollama

- **Contexto:** executar modelos no ambiente do projeto sem contratar uma API externa de inferência.
- **Decisão implementada:** usar `/api/generate` e `/api/tags` do Ollama por meio de `OllamaClient`.
- **Alternativas não adotadas:** uma API hospedada introduziria dependência de serviço, credenciais e possíveis cobranças; carregar cada arquitetura diretamente exigiria outro gerenciamento de modelos. Não houve avaliação formal de custo ou desempenho dessas alternativas.
- **Consequência:** pesos e recursos computacionais são locais; tempo e memória continuam sendo custos, e as licenças dos pesos precisam ser respeitadas.

### ADR 04 — Serviços reunidos por Docker Compose

- **Contexto:** painel e servidor de modelos precisam de endereços, portas e persistência compatíveis.
- **Decisão implementada:** declarar `app` e `ollama` no Compose, com volume de modelos e compartilhamento de `eval`.
- **Alternativas não adotadas:** processos instalados manualmente continuam possíveis, mas exigem configuração individual; uma orquestração de cluster adicionaria infraestrutura não utilizada neste escopo. Não se realizou comparação formal entre orquestradores.
- **Consequência:** há um comando de inicialização, mas `depends_on` não comprova prontidão do Ollama nem presença dos modelos. A pré-verificação e o diagnóstico continuam necessários.

## 4. Referência da interface e dos comandos

### 4.1 Fontes do painel

| Opção | Fonte | Comportamento |
|---|---|---|
| Resultados do projeto | `eval/results/results_100_metrics.csv` | Mostra resultados históricos: 46/24/32 acertos. Escolha um modelo e consulte seus casos. |
| Regressão de prompts | `eval/results/results_old/regression_results_prompt_comparison.csv` | Mostra experimento arquivado: 10/3 acertos, 50%/15% e −35 p.p. |
| Demonstração JSON | `eval/exemplos/exemplo-avaliacao.json` | Exemplo sintético identificado na tela, inclusive falha TIMEOUT. |
| Carregar arquivo | JSON ou CSV selecionado pelo usuário | Valida formatos reconhecidos e apresenta o conteúdo. Permite consultar o CSV da comparação real sem substituir o histórico. |

O arquivo de comparação real é `eval/results/execucoes/20261126-200844/comparacao.csv`, com 52/20/38 acertos. Para consultá-lo, use **Carregar arquivo** e selecione esse arquivo. O campo de seleção de modelo filtra os registros carregados; não troca nem executa pesos.

### 4.2 Comandos e campos principais

| Comando ou componente | Função |
|---|---|
| `python -m streamlit run src/app.py` | Iniciar a consulta visual. |
| `python -m eval.model_comparison --output CAMINHO_NOVO.csv` | Executar a bateria de três modelos; exige pasta existente e saída inédita. |
| `eval.regression_test.main()` | Executar 20 pares com Qwen 1.5B; veja a forma protegida de selecionar a saída na seção 6. |
| `python -m eval.calibration` | Escolher interativamente um CSV calibrado e calcular acordo e kappa; não chama modelos. |
| `python -m eval.human_review` | Anotar respostas interativamente; leia os caminhos de entrada e saída antes do uso. |
| `python -m eval.rejudge_results` / `eval.rejudge_human_review` | Reavaliar respostas; pode chamar o juiz e gerar/substituir CSVs. Consulte os guias específicos antes do uso. |

O contrato JSON é descrito em [contrato-avaliacao.md](contrato-avaliacao.md). Na comparação, o CSV contém:

- `model`, `input`, `expected`, `response`: modelo, chamado, gabarito e resposta.
- `correct`: comparação exata normalizada; não é a nota do juiz.
- `model_error`: falha classificadora, inclusive resposta vazia.
- `latency_seconds`, `prompt_tokens`, `completion_tokens`, `total_tokens`, `ollama_duration_seconds`: medições classificadoras.
- `judge_correct`, `judge_reason`, `judge_error`: parecer separado e eventual falha de avaliação. Vazio não equivale a `false`.
- `judge_calls` e campos `judge_*tokens` / `judge_ollama_duration_seconds`: consumo das consultas adicionais. Em casos resolvidos por Python, ausência de medição não deve ser transformada em consumo medido zero.

## 5. Dados e modelos

### 5.1 Ficha do conjunto de dados

| Item | Descrição |
|---|---|
| Arquivo | `eval/datasets/test_cases.csv`, UTF-8, colunas `input` e `expected`. |
| Origem | Cem chamados sintéticos, conforme confirmação de Guilherme; não copiados de atendimento real ou base externa. Não se atribui autoria individual sem registro. |
| Distribuição | Hardware 17, Software 17, Rede 17, Acesso 17, Instalação 16, Configuração 16. |
| Integridade | 100 entradas distintas; sem campos vazios ou categorias externas à lista na conferência estrutural. |
| SHA-256 registrado nas rodadas | `4cc4e6a1d3879dd283227ddd6285428055cb170c19c44a4dac6ad75e92a62dd4`, para o arquivo CRLF. A versão LF no Git tem hash `20e49827cc3efc90455569dbb71ed83fb90bbdfb9fff020d14b4de7e1937fc6d`. |
| Tratamento | Leitura do texto e gabarito; não há anonimização automática. Normalização simples é aplicada à avaliação das respostas. |
| Uso previsto | Experimento acadêmico de classificação e inspeção de erros. Não valida atendimento em produção. |
| Separação de teste | Não há comprovação de um conjunto reservado durante o desenvolvimento. Não chamar a bateria conhecida de teste independente. |
| Licença | Licença específica do dataset e das saídas ainda não definida; a MIT do código não lhes é atribuída automaticamente. |

Veja a [análise de qualidade](relatorio_qualidade_dados.md) e o [registro de procedência e licenças](origem-dados-e-licencas.md). O equilíbrio de quantidades não comprova representatividade ou ausência de ambiguidade nas categorias.

### 5.2 Modelos identificados

| Modelo | Função | Porte registrado | Digest abreviado | Licença identificada |
|---|---|---:|---|---|
| `qwen2.5:1.5b` | Classificador | 1.5B | `65ec06548149` | Apache 2.0 |
| `llama3.2:3b` | Classificador | 3.2B | `a80c4f17acd5` | Llama 3.2 Community License |
| `gemma3:1b` | Classificador | 999.89M | `97558784bdc9` | Gemma Terms of Use |
| `qwen2.5:3b` | Juiz | 3.1B | `357c53fb659c` | Qwen Research License Agreement |

Todos registram Q4_K_M. Digests completos e fontes dos termos estão em [origem-dados-e-licencas.md](origem-dados-e-licencas.md). A licença do juiz Qwen 3B restringe os direitos concedidos a fins não comerciais de pesquisa ou avaliação; não é a Apache 2.0 do Qwen 1.5B. Os pesos não são armazenados no Git. Não houve ajuste fino pelo grupo nessas rodadas.

## 6. Reprodução dos experimentos e das métricas

### 6.1 Recalcular o relatório sem inferência — um comando

Depois de colocar o script que acompanha este guia em `docs/`, execute na raiz:

```powershell
python docs/recalcular_metricas.py
```

O script usa apenas a biblioteca padrão, lê os CSVs e o sidecar selecionados e imprime JSON. Não consulta Ollama, não altera os arquivos e não gera novos resultados de modelos. Confere hash e chamados comuns, contagens de acerto e formato, baseline retrospectivo de 17%, métricas classificadoras e do juiz, regressão 10/0 e acordo humano histórico. Essa é a reprodução determinística dos números do relatório, distinta de repetir a geração.

O hash depende das quebras de linha: o arquivo LF do Git difere em bytes do CRLF registrado nas rodadas. O script mostra o hash bruto e o da variante CRLF sem modificar o original. Um `matches_metadata_raw: false` acompanhado de `matches_metadata_crlf_variant: true` identifica essa diferença de representação. Não trate hashes arbitrariamente diferentes como equivalentes nem normalize o arquivo original para esconder a divergência.

### 6.2 Nova comparação real

Pré-condições: Compose iniciado, os quatro modelos baixados, recursos disponíveis e arquivos históricos preservados. Prepare uma identificação e uma pasta novas:

```powershell
$rodadaComparacao = Get-Date -Format "yyyyMMdd-HHmmss"
New-Item -ItemType Directory -Path ".\eval\results\execucoes\$rodadaComparacao" -ErrorAction Stop
```

Execute a comparação e capture a saída:

```powershell
docker compose exec -T app python -u -m eval.model_comparison --output "/app/eval/results/execucoes/$rodadaComparacao/comparacao.csv" 2>&1 | Tee-Object -FilePath ".\evidencias\comparacao-$rodadaComparacao.txt"
```

A execução faz 300 chamadas classificadoras e consultas adicionais ao juiz. O script verifica os quatro modelos e rejeita CSV ou sidecar existentes. A pasta deve existir antes da execução. O CSV é gravado incrementalmente e o sidecar indica estado, horários, dataset, modelos, prompts e medições. Em caso de interrupção, preserve os arquivos parciais e escolha outra rodada; não há retomada automática documentada.

O diretório `eval` é compartilhado com o host. O log acima é salvo pelo PowerShell no host; o sidecar e o CSV são gravados pelo aplicativo. A codificação do log pode variar com a versão do PowerShell. Não reescreva os logs originais para corrigir acentos.

### 6.3 Nova regressão sem sobrescrever os históricos

O comando direto `python -m eval.regression_test` usa um caminho fixo e pode substituir seu CSV. Para selecionar uma pasta inédita sem alterar o código do projeto:

```powershell
$rodadaRegressao = "regressao-" + (Get-Date -Format "yyyyMMdd-HHmmss")
docker compose exec -T app python -u -c "from pathlib import Path; import eval.regression_test as r; p=Path('/app/eval/results/execucoes/$rodadaRegressao'); p.mkdir(parents=True, exist_ok=False); r.RESULTS_FILE=p/'regressao.csv'; r.main()" 2>&1 | Tee-Object -FilePath ".\evidencias\$rodadaRegressao.txt"
```

São 20 chamados selecionados com semente 42 e dois prompts, totalizando 40 gerações no Qwen 1.5B. A semente é da amostra; temperatura e semente da geração não são explicitadas. O critério compara a resposta integral normalizada com o gabarito, sem LLM juiz. Repetir esse comando não garante obter novamente 10/0.

### 6.4 Interpretar e preservar as evidências

- A comparação real documentada tem 52/20/38 acertos nos mesmos 100 chamados, sem falhas classificadoras. Os 110 positivos por regra não são consultas independentes ao juiz.
- Houve 190 consultas adicionais: 188 pareceres negativos válidos e dois JSONs inválidos. Ausência de veredito válido não é um `false` semântico.
- O juiz consumiu 57.312 tokens; os classificadores, 25.677; o total reportado é 82.989. O tempo completo da rodada foi 1h10min16,633698s. Não some durações já contidas na rodada ao tempo de parede.
- A regressão real teve 10/20 e 0/20, queda de 50 pontos percentuais, em um intervalo registrado de 60,354703 s. Não foram preservadas contagens de tokens dessa regressão. O painel arquivado continua com 10/20 e 3/20.
- A revisão humana histórica tem 30 avaliações de dez chamados distintos e acordo de 100%, kappa 1. Ela não calibra o juiz da comparação recente nem comprova trinta chamados humanos distintos.

Consulte os relatórios [comparação real](comparacao-20261126-200844.md), [regressão real](regressao-20261123-213619.md), [métricas](Metricas_consumo.md) e [calibração histórica](relatorio_calibracao_judge.md). Para nova revisão humana e reavaliação, leia [Reavaliacao_human_review.md](Reavaliacao_human_review.md) e [LLM_judge_calibracao.md](LLM_judge_calibracao.md), conferindo os caminhos que os scripts podem substituir.

## 7. Testes, cobertura e integração contínua

### 7.1 Executar a suíte sem modelos

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q tests/
```

Os testes verificam carregamento e validação de CSVs, cálculos e fluxos do painel, normalização da URL do cliente, respostas HTTP simuladas, proteção de saídas, pré-verificação de modelos, gravação incremental, separação de métricas e tratamento de respostas vazias ou JSON inválido. O teste de backend usa um subprocesso e diretório temporário com geração simulada. A suíte não requer pesos ou servidor Ollama e não demonstra inferência real.

### 7.2 Cobertura medida nesta preparação documental

Em 01/12/2026, a suíte foi executada numa cópia isolada do commit consultado, com conexões de rede bloqueadas: **43 testes e 16 subtestes passaram em 13,97 s**. A ferramenta Coverage.py 7.18.0 mediu **569 de 1.062 linhas executáveis, ou 53,58%**, considerando todos os arquivos em `src` e `eval`. A apresentação arredondada do terminal é 54%.

| Arquivo | Cobertura de linhas arredondada |
|---|---:|
| `src/ollama_client.py` | 96% |
| `src/llm_judge.py` | 92% |
| `src/results_csv.py` | 92% |
| `src/app.py` | 86% |
| `eval/model_comparison.py` | 85% |
| Scripts auxiliares não exercitados no processo medido | 0% |

O escopo inclui scripts de geração, regressão, anotação e reavaliação não executados pela suíte no processo acompanhado. A geração simulada de `src/avaliador.py` ocorre em subprocesso e **não foi incluída automaticamente na coleta de cobertura do processo principal**. A medição é de linhas, sem cobertura de branches. Não significa que os arquivos com 0% não tenham qualquer teste indireto, nem que 53,58% represente qualidade semântica dos modelos.

O [registro de cobertura](../evidencias/cobertura-20261201.txt) e o [JSON da medição](../evidencias/cobertura-20261201.json) preservam o escopo e as versões. Essa execução é separada da CI histórica. Para medir no seu ambiente:

```powershell
.\.venv\Scripts\python.exe -m pip install coverage
.\.venv\Scripts\python.exe -m coverage run --source=src,eval -m pytest -q tests/
.\.venv\Scripts\python.exe -m coverage report -m
```

### 7.3 CI registrada

O workflow [`tests.yml`](../.github/workflows/tests.yml) executa a suíte em Ubuntu/Python 3.11 em PRs para `main`, pushes em `main`, tags `v*` e execução manual. Não inicia Ollama e não mede cobertura percentual atualmente.

A tag `v1.0`, no commit `7f6c641a3d487979b38bfc02f510acd10d448ace`, teve [CI aprovada na execução 45918634750](https://github.com/GuihCastro/plataforma-avaliacao-llm/actions/runs/45918634750), com `43 passed, 16 subtests passed in 3.89s`. A [captura comprobatória](../evidencias/imagens/ci-v1.0.png) está preservada. A tag não inclui as alterações documentais posteriores e não foi movida nesta preparação.

## 8. Segurança, privacidade e limitações

O dataset atual é sintético, conforme a confirmação registrada. O sistema não implementa anonimização, política automática de retenção, autenticação própria, controle de acesso por usuário ou adequação jurídica para receber chamados reais. Uma implantação com dados pessoais precisaria definir finalidade, necessidade, base legal aplicável, acesso, retenção e medidas de segurança conforme a [LGPD, especialmente arts. 6º e 46](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm). Executar localmente não assegura, por si só, conformidade.

O Compose publica as portas em interfaces do host conforme sua configuração. Não exponha Ollama ou painel a redes não confiáveis sem controles adicionais. Se o cliente for apontado para outro endereço, os chamados e prompts serão enviados a ele. CSVs, sidecars, logs, capturas e arquivos compartilhados também podem conter texto integral; não inclua segredos ou dados reais sem um procedimento autorizado.

Os resultados valem para as rodadas e o critério documentados. Há ambiguidades entre categorias, resposta completa exigida, amostragem pequena e ausência de teste reservado comprovado. A concordância humana histórica não é independente da rodada recente. Erros de JSON são falhas de formato do juiz, não uma taxa medida de erro semântico. Não há evidência de sucesso em produção ou autorização para encaminhamento automático de chamados.

Não há estimativa de custo energético ou financeiro. A execução não exige API de inferência paga, mas utiliza equipamento, memória, disco e energia. As licenças dos modelos são distintas da MIT do código. Dataset e resultados permanecem sem licença específica definida.

O vídeo mantido em [`evidencias/videos/video-demonstracao.mp4`](../evidencias/videos/video-demonstracao.mp4) tem 1min42,891s, sem narração audível, abaixo dos 3–5 minutos solicitados. Essa ressalva foi preservada conforme a decisão de Guilherme. Os resultados históricos do painel e a validação inicial do Compose não devem ser confundidos com a comparação e regressão reais posteriores.

## 9. Manual do usuário com capturas

### 9.1 Abrir e consultar modelos

1. Na raiz, execute `docker compose up -d --build` e abra [localhost:8501](http://localhost:8501).
2. Em **Fonte dos resultados**, escolha **Resultados do projeto**.
3. Leia casos, acertos, acurácia, latência e tokens; selecione um modelo para consultar os casos.
4. Para os resultados recentes, escolha **Carregar arquivo** e abra `eval/results/execucoes/20261126-200844/comparacao.csv`.

![Painel de modelos com resultados históricos](../evidencias/imagens/painel-modelos.png)

Captura manual feita por Guilherme e conferida visualmente no ChatGPT. A imagem mostra os CSVs históricos (46/24/32), sem comprovar nova inferência. A consulta recente deve mostrar 52/20/38.

### 9.2 Consultar regressão arquivada

1. Escolha **Regressão de prompts**.
2. Confira o aviso de experimento arquivado e o caminho do arquivo.
3. Compare os 20 pares: 50% no original, 15% no degradado e −35 p.p.
4. Selecione um chamado para consultar suas respostas.

![Regressão arquivada exibida pelo painel](../evidencias/imagens/painel-regressao.png)

Esta captura não apresenta a regressão real 20261123-213619, cujo resultado é 50%/0% e −50 p.p.

### 9.3 Inspecionar uma falha sintética

1. Escolha **Demonstração JSON** e confira a identificação de dados sintéticos.
2. Consulte `caso-demo-002` e leia a ausência de resposta, a justificativa e o erro.
3. Observe o código `TIMEOUT`. Ele demonstra como a interface exibe uma falha; não é uma falha real de modelo medida nessa captura.

![Exibição da falha TIMEOUT em dados sintéticos](../evidencias/imagens/painel-falha.png)

Para encerrar, feche a aba e execute `docker compose stop`. Os arquivos em `eval` e o volume de modelos permanecem disponíveis para retomada.
