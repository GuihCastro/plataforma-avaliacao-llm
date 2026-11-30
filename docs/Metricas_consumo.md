# Métricas de desempenho e consumo dos modelos

## Escopo e fontes

Este documento distingue duas execuções que não devem ser combinadas:

- **Comparação histórica exibida pelo painel:** [`eval/results/results_100_metrics.csv`](../eval/results/results_100_metrics.csv), com 300 registros, 100 por classificador.
- **Comparação real de 26/11/2026:** [relatório `20261126-200844`](comparacao-20261126-200844.md) e seu [CSV original](../eval/results/execucoes/20261126-200844/comparacao.csv).

Os resultados abaixo são específicos de cada CSV. As latências e os tokens dos classificadores não incluem o tempo nem os tokens do juiz. A métrica de acurácia é a proporção de classificações corretas (`correct=true`) entre os casos avaliados.

## Comparação histórica — CSV aberto pelo painel

Recalculada a partir de `eval/results/results_100_metrics.csv`. Cada classificador foi avaliado em 100 casos.

| Classificador | Acertos | Erros | Acurácia | Latência de geração total | Média por caso | Tokens de entrada | Tokens de saída | Tokens totais |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen 2.5 1.5B | 46 | 54 | 46% | 206,7333 s | 2,0673 s | 9.325 | 324 | 9.649 |
| Llama 3.2 3B | 24 | 76 | 24% | 208,0934 s | 2,0809 s | 8.928 | 357 | 9.285 |
| Gemma 3 1B | 32 | 68 | 32% | 207,8068 s | 2,0781 s | 6.439 | 315 | 6.754 |
| **Total** | **102/300** | **198/300** | **34%** | **622,6335 s** | — | **24.692** | **996** | **25.688** |

As latências são a soma de `latency_seconds` por classificador; não representam o tempo de parede de uma execução. Os tokens vêm dos campos `prompt_tokens`, `completion_tokens` e `total_tokens`.

### Juiz na comparação histórica

O CSV histórico contém `judge_correct` e `judge_reason`, mas não contém métricas separadas de chamadas, tokens ou duração do juiz. Neste arquivo, as contagens de `judge_correct` coincidem com as de `correct`; por isso, elas não são apresentadas como uma medição independente do juiz e não são somadas às métricas de consumo dos classificadores.

## Comparação real — execução `20261126-200844`

Esta execução tem CSV e tempos próprios; seus valores não substituem nem atualizam os históricos acima. A tabela foi recalculada a partir de `eval/results/execucoes/20261126-200844/comparacao.csv`.

| Classificador | Acertos | Erros | Acurácia | Latência de geração total | Média por caso | Tokens de entrada | Tokens de saída | Tokens totais |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen 2.5 1.5B | 52 | 48 | 52% | 73,0244 s | 0,7302 s | 9.325 | 335 | 9.660 |
| Llama 3.2 3B | 20 | 80 | 20% | 1.312,3760 s | 13,1238 s | 8.928 | 345 | 9.273 |
| Gemma 3 1B | 38 | 62 | 38% | 72,8057 s | 0,7281 s | 6.439 | 305 | 6.744 |
| **Total** | **110/300** | **190/300** | **36,7%** | **1.458,2061 s** | — | **24.692** | **985** | **25.677** |

Essas latências são as somas de `latency_seconds` das gerações classificadoras. Não são o tempo total de parede da rodada, que foi de 1 h 10 min 16,633698 s segundo os metadados. Detalhes da execução e dos arquivos originais estão no [relatório da comparação real](comparacao-20261126-200844.md).

### Métricas do juiz nesta execução real

As métricas do juiz são independentes das métricas classificadoras. Os 110 acertos exatos foram avaliados diretamente pelo Python, sem chamada ao juiz. Das outras 190 respostas, houve 190 chamadas: 188 vereditos negativos válidos e dois JSONs inválidos no Qwen, sem veredito válido. Não houve falha classificadora registrada.

| Métrica das chamadas do juiz | Total |
|---|---:|
| Tokens de entrada (prompt) | 51.614 |
| Tokens de saída (conclusão) | 5.698 |
| Tokens totais | 57.312 |
| Duração reportada pelo Ollama | 2.699,5814 s |

A duração do juiz é a soma de `judge_ollama_duration_seconds` no CSV; não é tempo de parede a somar à duração total da rodada. Os detalhes e limites estão no [relatório da execução real](comparacao-20261126-200844.md).

## Reprodução de uma nova comparação

Com o Ollama em funcionamento e os modelos necessários instalados, execute o comando abaixo usando um caminho de saída **novo, que ainda não exista**:

```powershell
.\.venv\Scripts\python.exe -m eval.model_comparison --output eval/results/comparacao-nova.csv
```

`--output` é obrigatório. O arquivo indicado não pode existir: escolha outro nome se `eval/results/comparacao-nova.csv` já tiver sido criado. A execução grava também um arquivo de metadados ao lado do CSV; ela não deve sobrescrever `eval/results/results_100_metrics.csv`.
