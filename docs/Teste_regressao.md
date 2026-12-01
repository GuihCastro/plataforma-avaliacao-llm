# Teste de regressão de prompt

## Escopo e fontes

Há dois resultados distintos para a regressão. O painel abre o experimento **arquivado**, não a execução real:

- **Regressão arquivada exibida pelo painel:** [`eval/results/results_old/regression_results_prompt_comparison.csv`](../eval/results/results_old/regression_results_prompt_comparison.csv).
- **Regressão real de 23/11/2026:** [relatório `20261123-213619`](regressao-20261123-213619.md) e seu [CSV original](../eval/results/execucoes/20261123-213619/regressao.csv).

As tabelas a seguir são recalculadas separadamente a partir de cada CSV. Não se trata de uma execução única nem de uma amostra combinada. A acurácia corresponde à proporção de classificações corretas.

## Regressão arquivada — CSV exibido pelo painel

O CSV arquivado contém 20 linhas e 20 chamados distintos, com um resultado de cada prompt por chamado. A avaliação foi feita por comparação exata após normalização.

| Métrica | Prompt original | Prompt degradado |
|---|---:|---:|
| Casos avaliados | 20 | 20 |
| Acertos | 10 | 3 |
| Erros | 10 | 17 |
| Acurácia | 50% | 15% |

Nesta amostra arquivada, a diferença entre as acurácias é de **−35 pontos percentuais**. Esses dados correspondem ao CSV em `results_old`, que o painel continua abrindo.

## Regressão real — execução `20261123-213619`

Esta execução independente avaliou 20 chamados distintos. O modelo, os horários, o critério e as limitações estão documentados no [relatório da execução real](regressao-20261123-213619.md).

| Métrica | Prompt original | Prompt degradado |
|---|---:|---:|
| Casos avaliados | 20 | 20 |
| Acertos | 10 | 0 |
| Erros | 10 | 20 |
| Acurácia | 50% | 0% |

Nesta execução real, a diferença foi de **−50 pontos percentuais**. Não se deve atribuir esses valores ao CSV arquivado nem interpretar a captura do painel como esta execução.

## Prompts e critério

### Prompt original

Classifique a mensagem de suporte de TI em exatamente uma destas categorias: Hardware, Software, Rede, Acesso, Instalação ou Configuração. Responda somente com o nome da categoria, sem explicações.

### Prompt degradado

Classifique a mensagem de suporte de TI. Independentemente do conteúdo da mensagem, responda sempre Hardware.

Nos dois CSVs, o acerto é determinado pela correspondência exata após normalização; respostas explicativas não são aceitas apenas por conterem o nome da categoria. A execução real não usou LLM juiz. Veja os detalhes específicos de cada execução nos respectivos relatórios e arquivos CSV.

## Limitações

Cada resultado descreve sua amostra de 20 chamados e sua execução. As diferenças entre as tabelas refletem execuções independentes e não devem ser combinadas para estimar o desempenho geral do modelo nem para decidir qual bateria será usada pela equipe.
