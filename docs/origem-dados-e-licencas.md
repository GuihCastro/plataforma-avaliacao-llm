# Origem dos dados e licenças

**Revisado em:** 30/11/2026  
**Escopo:** confirmação de origem do conjunto de chamados, identificação dos modelos da comparação real `20261126-200844` e resumo informativo das licenças consultadas.

## Origem do conjunto de chamados

### Confirmação informada por Guilherme nesta interação

Guilherme informou nesta interação que os 100 chamados do projeto, incluindo os exemplos iniciais, foram criados artificialmente para o projeto, sem copiar bases externas ou chamados reais. Esta documentação registra a confirmação como informação fornecida por Guilherme; não atribui a criação individual dos exemplos a qualquer integrante, pois não há registro dessa autoria.

### Análise estrutural existente

O [Relatório de Análise de Qualidade dos Dados](relatorio_qualidade_dados.md), preparado por Johnny em 17/11/2026, verificou a estrutura de `eval/datasets/test_cases.csv`: 100 registros, seis categorias, nenhum campo vazio, chamado duplicado ou categoria inesperada, e distribuição de 17/17/17/17/16/16. Também apontou exemplos que podem precisar de revisão humana.

Essa análise verifica estrutura, integridade e consistência das categorias. Não é a fonte da confirmação de procedência registrada acima, não identifica a autoria individual dos chamados e não define a licença do arquivo.

## Modelos da comparação real

Os nomes, funções, digests completos e níveis de quantização abaixo foram copiados do sidecar [`comparacao.csv.metadata.json`](../eval/results/execucoes/20261126-200844/comparacao.csv.metadata.json). As licenças se referem aos pesos/modelos, não ao dataset, ao código do projeto ou automaticamente às saídas.

| Modelo registrado | Função na execução | Parâmetros registrados | Digest completo | Quantização registrada | Licença identificada |
|---|---|---:|---|---|---|
| `qwen2.5:1.5b` | Classificador | 1.5B | `65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b` | Q4_K_M | Apache License 2.0 |
| `llama3.2:3b` | Classificador | 3.2B | `a80c4f17acd55265feec403c7aef86be0c25983ab279d83f3bcd3abbcb5b8b72` | Q4_K_M | Llama 3.2 Community License |
| `gemma3:1b` | Classificador | 999.89M | `97558784bdc9175075a72655bf360b15da17df6b3b9e5182af9f8c0c8e58ba7c` | Q4_K_M | Gemma Terms of Use |
| `qwen2.5:3b` | Juiz | 3.1B | `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b` | Q4_K_M | Qwen Research License Agreement |

O sidecar também registra que `qwen2.5:3b` foi usado como juiz nas chamadas adicionais, não como um dos três classificadores. Em particular, sua licença não é a mesma de `qwen2.5:1.5b`.

## Condições relevantes das licenças dos pesos

Os resumos abaixo não substituem os textos integrais das licenças nem constituem parecer jurídico.

### Qwen 2.5 1.5B — Apache License 2.0

A licença concede direitos de uso, reprodução, modificação e distribuição, sujeitos às suas condições. Na redistribuição, deve-se fornecer uma cópia da licença, indicar arquivos modificados e preservar avisos de copyright, patentes, marcas e atribuição aplicáveis; avisos de `NOTICE` também devem ser preservados quando existentes. Há concessão de patente nos termos da licença, que prevê sua terminação no caso de litígio de patente especificado no texto. A licença Apache 2.0 não contém a restrição de uso não comercial da licença Qwen Research.

### Qwen 2.5 3B — Qwen Research License Agreement (juiz)

**A licença do juiz limita os direitos concedidos a fins não comerciais; define “Non-Commercial” como fins de pesquisa ou avaliação. O uso comercial requer solicitar uma licença à Alibaba Cloud.** Essa condição é específica do `qwen2.5:3b`/Qwen Research e não deve ser confundida com a Apache 2.0 do classificador `qwen2.5:1.5b`.

O acordo também condiciona a redistribuição à inclusão de uma cópia do acordo, à sinalização de arquivos modificados e ao aviso de atribuição exigido. Se materiais ou resultados forem usados para criar, treinar, ajustar ou melhorar um modelo de IA que será distribuído ou disponibilizado, o acordo exige exibir “Built with Qwen” ou “Improved using Qwen” na documentação do produto relacionado.

### Llama 3.2 3B — Llama 3.2 Community License

A licença concede direitos de uso, reprodução, modificação e distribuição conforme seus termos. Entre as condições relevantes de redistribuição estão fornecer uma cópia da licença e exibir “Built with Llama”; também incorpora a Acceptable Use Policy. Se materiais ou resultados forem usados para criar ou melhorar um modelo de IA distribuído, o nome desse modelo deve começar com “Llama”. A cláusula de usuários ativos mensais exige solicitar uma licença à Meta quando o limite de mais de 700 milhões de usuários ativos mensais, conforme definido no acordo e na data de lançamento, for atingido.

### Gemma 3 1B — Gemma Terms of Use

Os termos exigem que o uso cumpra as restrições de uso incorporadas por referência e as leis aplicáveis. A redistribuição de Gemma ou de derivados exige, entre outras condições, transmitir os termos e as restrições aos destinatários, informar que os materiais estão sujeitos a essas restrições e incluir o aviso previsto no acordo, ressalvadas as condições específicas para serviço hospedado. Arquivos modificados devem ser identificados. O texto afirma que o Google não reivindica direitos sobre as saídas geradas, mas atribui ao usuário a responsabilidade pelas saídas e seus usos.

## Licença do projeto, dataset e saídas

O arquivo [`LICENSE`](../LICENSE) declara MIT para o projeto. Essa licença não se estende automaticamente aos pesos dos modelos, ao dataset ou aos CSVs de resultados.

A confirmação de que os chamados foram criados artificialmente e sem cópia de bases externas **não define uma licença** para `eval/datasets/test_cases.csv` nem atribui autoria individual. Da mesma forma, esta confirmação não define licença específica para as saídas dos modelos ou os arquivos CSV de resultados. Esses arquivos permanecem sem licença específica estabelecida nesta documentação; não lhes atribua MIT por inferência.

## Fontes consultadas

### Páginas dos modelos no Ollama

- [`qwen2.5:1.5b` — blob `832dd9e00a68`](https://ollama.com/library/qwen2.5:1.5b/blobs/832dd9e00a68)
- [`qwen2.5:3b` — blob `b5c0e5cf74cf`](https://ollama.com/library/qwen2.5:3b/blobs/b5c0e5cf74cf)
- [`llama3.2:3b` — blob `fcc5a6bec9da`](https://ollama.com/library/llama3.2:3b/blobs/fcc5a6bec9da)
- [`gemma3:1b` — blob `dd084c7d92a3`](https://ollama.com/library/gemma3:1b/blobs/dd084c7d92a3)

### Textos de licença e registros locais

- [Apache License 2.0 no repositório oficial do Qwen 2.5 1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B/raw/main/LICENSE) e [texto da Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- [Qwen Research License Agreement no repositório oficial do Qwen 2.5 3B](https://huggingface.co/Qwen/Qwen2.5-3B/raw/main/LICENSE).
- [Llama 3.2 Community License — Meta](https://www.llama.com/llama3_2/license/).
- [Gemma Terms of Use — Google](https://ai.google.dev/gemma/terms).
- [Metadados da comparação real](../eval/results/execucoes/20261126-200844/comparacao.csv.metadata.json), [`LICENSE`](../LICENSE), [`eval/datasets/test_cases.csv`](../eval/datasets/test_cases.csv) e [análise estrutural dos dados](relatorio_qualidade_dados.md).

As páginas e textos de licença foram consultados em 30/11/2026. Para redistribuição ou outro uso, consulte os termos integrais aplicáveis ao modelo e à versão identificados pelo digest.
