# Tema 3: Plataforma de Avaluação de LLMs
**Curso:** EAD_PROINT_100.DD-ADS-PI-10-74.2026.74

**Disciplina:** Projeto Integrador

## Integrantes

| Nome | RA |
| --- | --- |
| Guilherme Henrique de Castro | 2409953 |
| Johnny Henrique Viudes | 2413104 |
| Hugo | 2411493 |
| Mateus | 2409692 |

Plataforma para avaliar modelos de linguagem e prompts na classificação de chamados de suporte em português. Projeto Integrador — Tema 3.

## Fontes selecionadas para o relatório final

- **Comparação:** execução `20261126-200844`, com três modelos, 100 chamados por modelo e acurácias exatas de 52% / 20% / 38%. Consulte o [relatório da comparação real](docs/comparacao-20261126-200844.md).
- **Regressão:** execução `20261123-213619`, com 20 pares, acurácia de 50% no prompt original e 0% no degradado (queda de 50 p.p.). Consulte o [relatório da regressão real](docs/regressao-20261123-213619.md).
- [Índice de evidências](evidencias/README.md)

Essas são as fontes confirmadas por Guilherme para o relatório final. Os CSVs históricos permanecem preservados; o painel continua abrindo por padrão os [resultados históricos dos modelos](eval/results/results_100_metrics.csv) e a regressão arquivada.

## Painel de resultados (T11)

O painel abre por padrão os resultados históricos dos modelos em [`eval/results/results_100_metrics.csv`](eval/results/results_100_metrics.csv). Compare acurácia, latência de geração e tokens, selecione um modelo e consulte o chamado, a resposta original e o parecer do juiz. A consulta funciona localmente, sem iniciar o Ollama.

Em **Fonte dos resultados**, você também pode abrir a demonstração sintética ou carregar um arquivo. O JSON segue o [contrato de avaliação](docs/contrato-avaliacao.md). O CSV usa UTF-8 e vírgulas, com as colunas obrigatórias `model`, `input`, `expected`, `response` e `correct` (true/false). A coluna opcional `prompt_version` separa os resultados por versão. No CSV histórico, essa informação aparece como ausente.

Instale as dependências e inicie o painel:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run src\app.py
```

Para verificar as leituras de CSV e JSON e os cálculos do painel:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests/test_app.py tests/test_results_csv.py
```

Para consultar o experimento arquivado de regressão de prompts, abra o painel e selecione
**Regressão de prompts** em **Fonte dos resultados**. O painel compara os prompts original
e degradado e permite consultar cada chamado do CSV
`eval/results/results_old/regression_results_prompt_comparison.csv`.
