# Plataforma de avaliação de modelos de linguagem para classificação de chamados de TI

**Autores:** Guilherme Henrique de Castro; Hugo Miyada; Johnny Henrique Viudes; Mateus Henrique Gualberto Francisco dos Santos.
**Instituição:** UniAnchieta — Análise e Desenvolvimento de Sistemas.
**Professor:** Alessandro Silva Ferreira.
**Local e ano:** Jundiaí, 2026.

## Resumo

Este trabalho apresenta e avalia uma plataforma local para comparar modelos de linguagem na classificação de chamados de suporte de tecnologia da informação em português. O estudo emprega 100 chamados sintéticos, distribuídos em seis categorias, e analisa duas execuções preservadas em arquivos e logs. Na comparação principal, Qwen 2.5 1.5B, Llama 3.2 3B e Gemma 3 1B produziram 300 respostas, com acurácias exatas de 52%, 20% e 38%, respectivamente. Um baseline constante, calculado retrospectivamente, alcança 17%. A arquitetura integra scripts Python, Ollama, persistência em CSV e um painel Streamlit de consulta. Um avaliador híbrido resolve correspondências exatas em Python e consulta Qwen 2.5 3B nos demais casos: foram registradas 190 consultas adicionais, com 188 pareceres negativos válidos e duas respostas com JSON inválido. Em uma regressão separada, com 20 chamados e um prompt propositalmente degradado, a acurácia passou de 50% para 0%, queda de 50 pontos percentuais. A revisão humana histórica contém 30 avaliações de somente dez chamados distintos e apresentou acordo de 100% com o avaliador híbrido nesse arquivo; não constitui calibração independente da comparação recente. Os resultados demonstram a capacidade de registrar diferenças de desempenho, consumo e falhas de formato, mas não autorizam generalizações para atendimento real. As principais limitações são a base sintética pequena, a ausência de teste reservado comprovado, a geração sem semente explícita e a avaliação humana restrita. A contribuição é uma implementação inspecionável acompanhada de evidências e de uma análise que distingue funcionamento técnico, correção da classificação e validade do juiz.

**Palavras-chave:** modelos de linguagem; avaliação experimental; classificação de chamados; juiz automático; reprodutibilidade.

## Abstract

This study presents and evaluates a local platform for comparing language models in the classification of Portuguese information technology support tickets. It uses 100 synthetic tickets across six categories and analyzes two runs preserved in result files and logs. In the main comparison, Qwen 2.5 1.5B, Llama 3.2 3B, and Gemma 3 1B generated 300 responses and achieved exact-match accuracies of 52%, 20%, and 38%, respectively. A constant baseline calculated retrospectively achieves 17%. The architecture combines Python scripts, Ollama, CSV storage, and a Streamlit dashboard for inspecting saved results. A hybrid evaluator resolves exact matches in Python and queries Qwen 2.5 3B for other responses. The run recorded 190 additional evaluator requests, including 188 valid negative judgments and two invalid JSON responses. In a separate regression experiment involving 20 tickets, a deliberately degraded prompt reduced accuracy from 50% to 0%, a decrease of 50 percentage points. A historical human review file contains 30 assessments of only ten distinct tickets and shows 100% agreement with the hybrid evaluator within that file; it does not independently calibrate the recent comparison. The results demonstrate the platform's ability to record performance differences, resource usage, and formatting failures, but do not support generalization to operational support settings. Main limitations include the small synthetic dataset, the lack of a documented held-out test set, generation without an explicit seed, and limited human assessment. The contribution is an inspectable implementation supported by evidence and an analysis that distinguishes technical operation, classification correctness, and evaluator validity.

**Keywords:** language models; experimental evaluation; ticket classification; automatic evaluator; reproducibility.

# 1 INTRODUÇÃO

## 1.1 Problema e delimitação

A classificação de chamados de suporte associa descrições de problemas a categorias que orientam sua análise e encaminhamento. Uma solicitação pode mencionar simultaneamente conexão, credenciais, programas e equipamentos, embora o sistema espere uma única categoria. Nesse contexto, gerar um texto fluente não basta: a resposta precisa respeitar o conjunto de rótulos e corresponder ao problema descrito. Essa diferença entre produzir linguagem e cumprir uma tarefa delimitada motiva a avaliação proposta neste trabalho.

Modelos de linguagem permitem formular tarefas por meio de instruções textuais, sem construir um classificador específico para cada aplicação. Entretanto, essa flexibilidade também amplia as possibilidades de resposta. O modelo pode acrescentar justificativas, escolher uma categoria diferente do gabarito ou interpretar ambiguamente o chamado. A adoção de um modelo em uma interface funcional, portanto, não demonstra por si só que a classificação é adequada. É necessário registrar entradas, respostas, critérios de correção e condições de execução.

O problema de pesquisa é: em que medida uma plataforma local consegue produzir evidências verificáveis sobre a classificação de chamados de TI por diferentes modelos de linguagem e detectar uma queda provocada pela alteração do prompt? A investigação se limita a uma bateria sintética em português, a modelos executados por Ollama e aos resultados efetivamente preservados no repositório. Não se avaliam atendimento em produção, satisfação de usuários, resolução de incidentes ou decisões autônomas sobre chamados reais.

## 1.2 Objetivos

O objetivo geral é desenvolver e analisar uma plataforma que compare modelos na classificação de chamados, mantenha evidências das execuções e permita consultar seus resultados. Para isso, o estudo caracteriza a arquitetura e o conjunto de dados; compara três classificadores nos mesmos 100 chamados; examina acurácia, latência e tokens; analisa o comportamento de um juiz híbrido; e verifica uma regressão obtida com um prompt deliberadamente piorado.

Também se busca separar três dimensões frequentemente confundidas: a conclusão técnica de uma requisição, a correção da categoria produzida e a validade do parecer do juiz. Uma chamada pode terminar sem erro de transporte e ainda classificar incorretamente. De modo semelhante, um juiz pode responder, mas produzir JSON inválido. A plataforma precisa preservar essas diferenças para que o relatório não transforme ausência de falha técnica em evidência de qualidade semântica.

## 1.3 Justificativa e contribuição

A execução local é pertinente ao escopo acadêmico porque permite inspecionar o fluxo de dados e realizar inferências sem contratar uma API externa paga. O uso de arquivos de resultados possibilita conferir contagens e reanalisar respostas sem repetir a geração. Essa escolha favorece a auditabilidade de uma entrega de pequeno porte, embora não elimine custos de hardware, energia, armazenamento ou tempo. O trabalho não apresenta uma estimativa financeira ou energética desses recursos.

A contribuição principal é a integração entre execução, registro e análise crítica. Em vez de atribuir validade geral a um ranking, o estudo relaciona os números aos chamados, ao prompt e à rodada que os produziram. A inclusão de um baseline constante e de resultados por categoria torna a análise mais informativa que uma demonstração visual. O baseline foi calculado após as execuções; não é apresentado como uma meta definida previamente nem como um experimento com treinamento separado.

O texto distingue ainda resultados históricos, preservados no painel, das duas execuções reais selecionadas por Guilherme para o relatório final. Essa distinção evita combinar medições de momentos diferentes. O capítulo 2 apresenta os fundamentos; o capítulo 3 descreve o método; o capítulo 4 discute resultados e ameaças à validade; e o capítulo 5 reúne conclusões, riscos e possibilidades de continuidade.

# 2 REFERENCIAL TEÓRICO

## 2.1 Modelos de linguagem e instruções

A arquitetura Transformer relaciona posições de uma sequência por mecanismos de atenção. Vaswani et al. (2017) apresentaram uma arquitetura de transdução baseada em atenção, dispensando recorrência e convoluções na proposta original. Esse trabalho oferece uma referência conceitual para compreender a importância das representações contextuais. Não se deve, porém, identificar aquela configuração experimental com todos os detalhes dos modelos empregados neste projeto, que são distribuídos em versões próprias e executados já treinados.

Brown et al. (2020) estudaram a realização de tarefas por interação textual com um modelo, sem atualização de seus pesos durante a aplicação. Os autores distinguem situações com nenhuma, uma ou poucas demonstrações fornecidas no contexto. Neste projeto, o prompt apresenta instruções e categorias, mas não inclui exemplos resolvidos: trata-se de classificação por instrução sem demonstrações no prompt. Não houve treinamento ou ajuste fino dos classificadores para a bateria de chamados.

É necessário distinguir a escolha do prompt da definição da tarefa. O chamado permanece igual, enquanto a instrução informa como o modelo deve responder. Na comparação principal, solicita-se exatamente uma das seis categorias. Na regressão, uma instrução alternativa determina responder sempre Hardware. A alteração intencional permite observar a sensibilidade do procedimento a uma instrução inadequada, mas não equivale a estudar sistematicamente todas as formas de perturbação de prompts.

## 2.2 Avaliação além de uma única pontuação

O projeto HELM organiza a avaliação de modelos em diferentes cenários e dimensões, incluindo acurácia, robustez, calibração, justiça, vieses, toxicidade e eficiência. Sua contribuição é evidenciar que uma única medida não descreve integralmente o comportamento de um modelo e que as condições de comparação precisam ser explicitadas (Liang et al., 2023). O presente estudo adota essa preocupação com múltiplas dimensões, mas não implementa o protocolo HELM nem mede todas as propriedades examinadas por ele.

Para uma tarefa de rótulo único, a igualdade da resposta normalizada com o gabarito fornece um critério simples e verificável. Sua vantagem é permitir recálculo sem outro modelo. Sua limitação é rejeitar respostas que incluem explicações ou variações não aceitas pelo normalizador. A acurácia resultante deve ser entendida como cumprimento conjunto da categoria e do formato exigido, e não como medida completa de compreensão linguística.

Um baseline estabelece uma referência mínima para interpretar os resultados. A documentação do scikit-learn descreve classificadores triviais que ignoram as características de entrada, como a estratégia de prever sempre a classe mais frequente (Scikit-learn, [2026?]b). O baseline deste estudo usa a mesma ideia, calculada diretamente das contagens, sem incorporar essa biblioteca ao sistema. Ele permite verificar se a acurácia observada supera uma regra constante, mas não substitui a comparação futura com métodos supervisionados simples em um teste reservado.

## 2.3 Juízes automáticos e avaliação humana

Zheng et al. (2023) investigaram o emprego de modelos como avaliadores e discutiram limitações como vieses de posição, preferência por respostas extensas, favorecimento de respostas do próprio modelo e dificuldades de raciocínio. Esses achados justificam examinar criticamente o juiz, em vez de tratá-lo como uma fonte infalível. Resultados obtidos com avaliadores e tarefas daquele estudo não podem ser transferidos automaticamente ao Qwen 2.5 3B ou à classificação de chamados em português.

G-Eval combina instruções de avaliação, etapas de raciocínio e preenchimento estruturado para analisar textos gerados. Liu et al. (2023) o avaliaram em sumarização e diálogo. O trabalho mostra a relevância de especificar critérios e investigar alinhamento com julgamentos humanos. O juiz deste projeto exige um objeto JSON com um booleano e uma justificativa, mas essa semelhança de estrutura não significa que implemente o método G-Eval ou reproduza seus resultados de alinhamento.

A Chatbot Arena coleta preferências humanas por comparações entre respostas de modelos anônimos e utiliza essas comparações na construção de rankings (Chiang et al., 2024). Seu objeto difere de uma tarefa com rótulos esperados: preferir uma resposta não é necessariamente o mesmo que verificar sua igualdade com uma categoria. Essa diferença reforça a necessidade de adequar o avaliador ao objetivo do sistema e de explicitar o que o veredito significa.

Neste projeto, o juiz híbrido aceita primeiro as correspondências normalizadas resolvidas em Python. Somente os demais casos são enviados ao modelo avaliador. Assim, os pareceres positivos registrados não são necessariamente julgamentos produzidos por um LLM. Para verificar a utilidade do componente semântico, é preciso separar os casos resolvidos por regra daqueles realmente submetidos ao juiz e compará-los com referências humanas independentes.

## 2.4 Concordância e reprodutibilidade

A concordância percentual mede a fração de avaliações em que dois avaliadores atribuem o mesmo veredito. O kappa de Cohen desconta o acordo esperado a partir das distribuições marginais: kappa = (p observado − p esperado)/(1 − p esperado). A documentação oficial do scikit-learn apresenta essa definição e as condições de uso da medida (Scikit-learn, [2026?]a). A concordância, por si só, não demonstra correção do gabarito nem independência entre avaliações.

Em um sistema gerativo, reproduzir o procedimento é diferente de obter respostas idênticas. A identificação dos arquivos, dos modelos e das instruções permite repetir as etapas; a ausência de parâmetros explícitos de amostragem limita a expectativa de identidade numérica. O registro deve, portanto, separar a reanálise determinística de resultados salvos da repetição da inferência. Essa distinção orienta o uso dos CSVs, dos logs e dos metadados neste trabalho.

# 3 METODOLOGIA

## 3.1 Delineamento e fontes de evidência

O trabalho é um estudo aplicado e exploratório de uma implementação de software, acompanhado de análise descritiva de duas execuções. A comparação principal, identificada como 20261126-200844, ocorreu em 26 de novembro de 2026, das 20h09min09s às 21h19min25s, no horário de Brasília. A regressão 20261123-213619 ocorreu em 23 de novembro de 2026, das 21h36min37s às 21h37min37s. Os horários foram convertidos de registros UTC, sem modificar os arquivos originais.

As fontes primárias do experimento são os CSVs de saída, o JSON de metadados da comparação e os logs preservados. O código foi consultado para interpretar os campos e os critérios de normalização. As contagens deste texto foram recalculadas sobre os arquivos salvos. A preparação do trabalho não executou modelos novamente. O Apêndice A identifica os caminhos que permitem verificar as evidências no repositório do projeto.

O desenho não inclui divisão documentada entre treino, validação e teste. Embora os modelos não tenham sido ajustados pelo grupo, o conjunto de 100 chamados já foi utilizado durante o desenvolvimento. Não há evidência de que seus rótulos e exemplos tenham permanecido reservados para uma avaliação final independente. Consequentemente, os resultados descrevem o desempenho nessa bateria conhecida e não estimam generalização para dados novos.

## 3.2 Arquitetura e fluxo de dados

A plataforma separa a produção de resultados de sua consulta. Scripts Python carregam os chamados, enviam requisições ao Ollama e persistem as respostas. O cliente HTTP concentra o acesso aos modelos e a extração de medições. O avaliador híbrido produz um parecer adicional quando a correspondência normalizada não resolve o caso. O painel Streamlit lê os arquivos e permite consultar os registros; abrir o painel não inicia uma avaliação.

![Figura 1 — Componentes e fluxo de dados da plataforma](figuras/arquitetura.png)

Fonte: elaboração dos autores a partir da implementação do projeto (2026).

A documentação oficial do Streamlit o apresenta como um framework Python para aplicações de dados (Streamlit, [2026?]). Seu uso atende à motivação informada por Guilherme de construir uma interface sem frontend separado. O CSV foi escolhido pela simplicidade de inspeção no escopo atual. O Ollama local evita a dependência de uma API de inferência paga; o Docker Compose reúne os serviços app e ollama. Essas justificativas foram registradas posteriormente e não representam uma comparação formal anterior entre alternativas.

O Compose publica o painel na porta 8501 e o Ollama na porta 11434, com endereço interno http://ollama:11434. Um volume mantém os modelos, e o diretório eval é compartilhado com o aplicativo. A inicialização manual pelo Compose foi verificada separadamente das inferências posteriores. A primeira evidência demonstra que os serviços e a interface abriram; os CSVs e logs das execuções reais fundamentam a análise experimental.

## 3.3 Dados e modelos

A bateria contém 100 chamados distintos, cada um com texto de entrada e categoria esperada. Guilherme confirmou que foram criados artificialmente para o projeto, sem copiar bases externas ou chamados reais. Isso reduz a exposição de dados de atendimento, mas não garante representatividade operacional. A distribuição está apresentada na Tabela 1. Não houve transformação do texto para remover acentos ou substituir termos antes do envio aos modelos.

Tabela 1 — Distribuição da bateria sintética

| Categoria | Chamados | Participação |
|---|---:|---:|
| Hardware | 17 | 17% |
| Software | 17 | 17% |
| Rede | 17 | 17% |
| Acesso | 17 | 17% |
| Instalação | 16 | 16% |
| Configuração | 16 | 16% |
| Total | 100 | 100% |

Fonte: elaboração dos autores a partir de test_cases.csv (2026).

O SHA-256 registrado nas duas rodadas é 4cc4e6a1d3879dd283227ddd6285428055cb170c19c44a4dac6ad75e92a62dd4. Ele corresponde ao CSV com quebras de linha CRLF. A versão LF armazenada no Git tem hash 20e49827cc3efc90455569dbb71ed83fb90bbdfb9fff020d14b4de7e1937fc6d; a conversão apenas das quebras de linha reproduz o identificador registrado, sem alterar os chamados. O hash verifica bytes, não a validade das categorias. Fronteiras como Rede/Acesso e Hardware/Instalação exigem revisão conceitual do gabarito.

Tabela 2 — Modelos identificados na comparação principal

| Modelo no Ollama | Função | Porte registrado | Digest abreviado |
|---|---|---:|---|
| qwen2.5:1.5b | Classificador | 1.5B | 65ec06548149 |
| llama3.2:3b | Classificador | 3.2B | a80c4f17acd5 |
| gemma3:1b | Classificador | 999.89M | 97558784bdc9 |
| qwen2.5:3b | Juiz | 3.1B | 357c53fb659c |

Fonte: metadados da execução 20261126-200844 (2026). Todos registram quantização Q4_K_M; digests completos no sidecar original.

Os nomes comerciais de porte não substituem os identificadores dos pesos. A Tabela 2 reproduz os tamanhos informados pelo servidor e abrevia os digests somente para leitura. Os modelos foram utilizados conforme disponibilizados no ambiente; não se efetuaram treinamento, ajuste fino ou seleção por busca de hiperparâmetros nesta avaliação. O juiz pertence à mesma família de um dos classificadores, o que merece atenção em uma validação futura independente.

## 3.4 Comparação, métricas e baseline

O script verifica a presença dos três classificadores e do juiz antes de iniciar. Cada classificador recebe os mesmos 100 chamados, na ordem registrada, totalizando 300 gerações. O prefixo solicita classificar o suporte de TI em Hardware, Software, Rede, Acesso, Instalação ou Configuração e responder somente com a categoria. O texto do chamado é anexado à instrução. O script exige caminho de saída novo, grava incrementalmente o CSV e mantém um sidecar JSON com informações da rodada.

A acurácia exata é definida por A = acertos/N. Na comparação, o código remove espaços externos, converte a resposta para minúsculas e retira da borda ponto, vírgula, exclamação, interrogação, ponto e vírgula e dois-pontos; compara então com o rótulo esperado em minúsculas. A avaliação considera a resposta completa: explicar uma categoria em um texto maior não equivale a produzir o rótulo requerido. A análise por categoria usa a razão entre acertos e quantidade de exemplos daquela categoria, denominada revocação.

Como referência retrospectiva, calcula-se uma regra que responde sempre Hardware. Essa categoria empata com outras três na maior frequência e produz 17 acertos em 100 exemplos. A regra foi escolhida para representar uma predição constante, sem inspecionar o conteúdo dos chamados. Não houve treinamento nem nova inferência para obter esse número. Como sua definição é posterior aos resultados e sua frequência vem da própria bateria avaliada, ela deve ser interpretada como referência descritiva, não como baseline previamente registrado em um teste independente.

As métricas classificadoras são separadas das métricas do juiz. A latência do cliente mede o intervalo da chamada classificadora, incluindo efeitos de requisição e execução. Os tokens de entrada e saída vêm das contagens reportadas pelo Ollama; as durações do servidor são convertidas de nanossegundos para segundos, conforme a API oficial (Ollama, [2026?]). Esses campos não medem energia, uso de memória ou preço monetário, e diferentes tokenizadores limitam comparações diretas de tokens entre famílias.

As requisições registram model, prompt e stream=false, com timeout de 120 segundos e sem opções explícitas de temperatura, top_p ou semente. Assim, não se atribui temperatura zero à execução. A duração total da rodada é a diferença entre os horários inicial e final dos metadados. Ela inclui o fluxo completo; não corresponde apenas à soma das latências classificadoras. A evidência também não permite controlar isoladamente aquecimento, carga de modelos e condições do computador.

## 3.5 Juiz híbrido e referência humana

O LLMJudge primeiro normaliza rótulo e resposta com remoção de espaços externos, casefold, compactação de espaços e retirada de pontuação final. Uma igualdade produz parecer positivo em Python, sem chamada de avaliação ao LLM. Nos demais casos, o juiz recebe o chamado, o rótulo esperado e a resposta do classificador. Deve retornar JSON com correct booleano e reason textual. Uma falha de interpretação é registrada em judge_error, com judge_correct vazio, distinguindo-a de um false válido.

A referência humana disponível é histórica: human_review_30.csv e sua versão calibrada contêm 30 avaliações, dez por modelo, sobre os mesmos dez chamados distintos. O acordo foi recalculado comparando human_correct e judge_correct. Há dez vereditos positivos e vinte negativos em ambos. A unidade de análise é a avaliação de uma resposta de modelo, e não um novo chamado a cada linha. Não há base para tratar essas 30 linhas como 30 situações de suporte independentes ou como revisão humana das 300 respostas recentes.

## 3.6 Experimento de regressão e controles de engenharia

A regressão seleciona 20 chamados com random.Random(42).sample e compara dois prompts no Qwen 2.5 1.5B, totalizando 40 gerações. A semente fixa a seleção da amostra, não a geração. O prompt original exige uma categoria; o degradado instrui responder sempre Hardware, independentemente do conteúdo. Os pares compartilham entrada e gabarito. O critério é igualdade da resposta integral após normalização simples, sem LLM juiz. Os prompts completos estão no Apêndice B.

Como controle de engenharia, o projeto dispõe de testes automatizados e de CI. A execução da tag v1.0 registrou 43 testes e 16 subtestes aprovados. As requisições HTTP dos testes do cliente são simuladas; portanto, essa aprovação não demonstra inferência real nem calibração do juiz. A CI citada não mediu cobertura de linhas; uma medição posterior, isolada e sem modelos, está registrada na documentação técnica. Os testes e o Compose verificam a implementação, enquanto os arquivos das rodadas sustentam os resultados experimentais.

# 4 RESULTADOS E DISCUSSÃO

## 4.1 Classificação na bateria de 100 chamados

O CSV principal contém 100 respostas de cada classificador e os três grupos correspondem aos mesmos chamados. Nenhum registro apresenta resposta classificadora vazia ou model_error preenchido. Ainda assim, 190 das 300 respostas não coincidem com o gabarito. Essa diferença confirma a importância de separar sucesso de transporte de acerto da classificação. A Tabela 3 apresenta os resultados sem combinar dados de execuções históricas.

Tabela 3 — Acurácia exata e baseline retrospectivo

| Procedimento | Acertos | Acurácia | Diferença para o baseline |
|---|---:|---:|---:|
| Qwen 2.5 1.5B | 52/100 | 52% | +35 p.p. |
| Llama 3.2 3B | 20/100 | 20% | +3 p.p. |
| Gemma 3 1B | 38/100 | 38% | +21 p.p. |
| Regra constante Hardware | 17/100 | 17% | — |

Fonte: elaboração dos autores a partir da comparação 20261126-200844 e das contagens do dataset (2026).

![Figura 2 — Acurácia exata dos classificadores e referência constante](figuras/acuracia.png)

Fonte: elaboração dos autores a partir dos CSVs preservados (2026). Baseline calculado retrospectivamente.

O Qwen obteve o maior número de correspondências exatas nesta rodada, seguido por Gemma e Llama. O ganho de três pontos percentuais do Llama em relação à regra constante é pequeno em termos descritivos. Não se aplicou teste de significância nem se executaram repetições com diferentes sementes de geração. Assim, a ordem observada não demonstra superioridade estatística ou validade geral para outros textos e configurações.

Mesmo o melhor resultado deixa 48 chamados sem correspondência exata. Para um encaminhamento operacional sem revisão humana, esse nível de erro exigiria controles adicionais e um critério de aceitação definido com os responsáveis pelo atendimento. Não há evidência verificada de uma meta de acurácia registrada antes do código. Portanto, a análise informa o que foi observado, sem declarar que um limiar operacional previamente pactuado tenha sido alcançado.

## 4.2 Distribuição de erros por categoria

Tabela 4 — Acertos por categoria, com denominador explícito

| Categoria | Qwen | Llama | Gemma |
|---|---:|---:|---:|
| Hardware | 5/17 | 1/17 | 5/17 |
| Software | 4/17 | 0/17 | 2/17 |
| Rede | 12/17 | 0/17 | 16/17 |
| Acesso | 11/17 | 14/17 | 11/17 |
| Instalação | 9/16 | 0/16 | 1/16 |
| Configuração | 11/16 | 5/16 | 3/16 |

Fonte: reanálise dos resultados da execução 20261126-200844 (2026).

A Tabela 4 mostra comportamentos que a acurácia global não revela. O Llama responde Acesso em 78 dos 100 casos. Ele acerta 14 dos 17 chamados dessa categoria, mas apenas 14 de suas 78 previsões de Acesso coincidem com o gabarito. A elevada revocação de uma classe, isoladamente, encobre a concentração de respostas e o baixo aproveitamento das demais categorias. Não houve acerto em Software, Rede ou Instalação.

O Gemma classifica 53 chamados como Rede e acerta 16 dos 17 exemplos de Rede. Entretanto, somente 16 dessas 53 previsões correspondem ao rótulo esperado. Doze chamados de Hardware e dez de Software foram classificados como Rede. O resultado ilustra por que alta revocação em uma categoria não basta para afirmar bom desempenho global: o uso excessivo do mesmo rótulo também produz muitos encaminhamentos inadequados.

![Figura 3 — Matriz de resultados do Qwen 2.5 1.5B](figuras/matriz-qwen.png)

Fonte: reanálise da comparação 20261126-200844 (2026). Linhas: gabarito; colunas: resposta normalizada; Outra reúne saídas fora dos seis rótulos.

No Qwen, a confusão mais frequente é Hardware para Instalação, com oito ocorrências. Isso sugere uma fronteira problemática entre falha de equipamento e solicitação de instalação, mas não demonstra a causa do erro. O texto dos chamados, a definição dos rótulos e o comportamento do modelo podem contribuir simultaneamente. A revisão humana precisa avaliar essas fronteiras antes de atribuir todas as divergências exclusivamente ao classificador.

Três respostas do Qwen e cinco do Gemma não equivalem a nenhum dos seis rótulos após a normalização utilizada; o Llama permanece dentro do vocabulário. Essa verificação descritiva também foi obtida dos arquivos, sem geração adicional. Ela diferencia desvio de formato de escolha de uma categoria válida porém incorreta. Não se fez uma anotação humana completa das causas de todos os 190 desacertos, razão pela qual essas contagens não constituem uma taxonomia exaustiva de erros.

## 4.3 Tempo e consumo de tokens

Tabela 5 — Medições das 100 chamadas classificadoras por modelo

| Classificador | Latência somada (s) | Média (s) | Tokens de entrada | Tokens de saída |
|---|---:|---:|---:|---:|
| Qwen 2.5 1.5B | 73,0244 | 0,7302 | 9.325 | 335 |
| Llama 3.2 3B | 1.312,3760 | 13,1238 | 8.928 | 345 |
| Gemma 3 1B | 72,8057 | 0,7281 | 6.439 | 305 |
| Total | 1.458,2061 | — | 24.692 | 985 |

Fonte: campos classificadores do CSV da execução 20261126-200844 (2026).

As chamadas classificadoras totalizam 25.677 tokens. O Llama apresenta latência observada muito superior à dos outros classificadores, enquanto Qwen e Gemma têm somas próximas. Não se pode concluir que essa proporção corresponda à velocidade intrínseca das arquiteturas: a execução sequencial, o carregamento dos modelos e as condições não controladas do ambiente podem afetar o intervalo medido. A diferença de tamanho dos modelos, por si só, não identifica a causa dos tempos registrados.

Tabela 6 — Chamadas adicionais ao juiz, agrupadas pelo classificador avaliado

| Origem da resposta | Consultas | Tokens do juiz | Duração Ollama do juiz (s) |
|---|---:|---:|---:|
| Qwen 2.5 1.5B | 48 | 14.457 | 288,1213 |
| Llama 3.2 3B | 80 | 24.195 | 2.110,7675 |
| Gemma 3 1B | 62 | 18.660 | 300,6926 |
| Total | 190 | 57.312 | 2.699,5814 |

Fonte: campos do juiz no CSV da execução 20261126-200844 (2026). Tokens incluem entrada e saída; durações são reportadas pelo servidor.

O juiz consumiu 51.614 tokens de entrada e 5.698 de saída, mais que o dobro do total de tokens classificadores. Esse custo adicional resulta do protocolo de avaliação, que inclui chamado, gabarito, resposta e critérios em cada consulta. Os 110 casos resolvidos em Python evitaram consultas adicionais, mas não se realizou um experimento independente comparando tempo e consumo de uma versão exclusivamente baseada em LLM com a versão híbrida.

O tempo de parede completo foi 1h10min16,633698s. Os dois componentes somam 82.989 tokens reportados. A soma das latências classificadoras e a soma das durações do servidor do juiz têm escopos diferentes do intervalo completo. Por isso, não devem ser adicionadas ao tempo total como parcelas externas à rodada. O sistema não mensura gasto de energia, utilização média de CPU ou valor monetário da execução local.

## 4.4 Pareceres e falhas do juiz

Das 300 respostas, 110 foram aceitas pela correspondência normalizada em Python. As outras 190 geraram consultas ao Qwen 2.5 3B. Dessas consultas, 188 produziram parecer negativo válido e duas produziram JSON inválido. Não houve parecer semântico positivo adicional. Logo, os 110 campos positivos do fluxo híbrido não podem ser descritos como 110 acertos independentes do LLM juiz.

As duas falhas de JSON ocorreram na avaliação de respostas do Qwen 1.5B. Um caso descreve um computador conectado ao Wi-Fi, mas sem internet, com gabarito Rede e resposta Acesso. O outro solicita mapear uma unidade de rede, com gabarito Configuração e resposta Instalação. As justificativas geradas continham aspas incompatíveis com JSON válido. O registro preserva a falta de veredito válido, em vez de converter o problema silenciosamente em julgamento negativo.

Esses exemplos são falhas verificáveis de formato do avaliador. Não são provas de erro semântico do juiz, pois a comparação recente não possui revisão humana independente completa. Os 188 pareceres negativos coincidem com a ausência de correspondência exata, mas o juiz recebe o gabarito e é instruído a não questioná-lo. Sua concordância com esse rótulo não valida o próprio rótulo nem demonstra alinhamento com usuários ou especialistas.

## 4.5 Revisão humana histórica

Nos dois CSVs históricos de revisão humana, há 30 concordâncias em 30 avaliações: dez positivas e vinte negativas. O acordo observado é 100%. Com essas marginais, o acordo esperado é (10/30)² + (20/30)² = 5/9; o kappa calculado é 1. Esse recálculo confirma o número do arquivo, mas sua interpretação depende da composição e do processo de anotação da amostra.

As avaliações correspondem a somente dez chamados distintos, repetidos entre três modelos. Os arquivos também incluem correspondências decididas em Python, e não apenas pareceres semânticos do LLM. Não há identificação suficiente dos anotadores e do procedimento de independência para estabelecer uma validação humana robusta. O resultado é, portanto, uma evidência histórica limitada e não calibra as 190 consultas adicionais da comparação recente.

A rubrica solicita pelo menos 30 casos avaliados por humanos do grupo. Os registros existentes mostram 30 avaliações de respostas, mas não 30 chamados distintos. A documentação deve explicitar essa ambiguidade e não afirmar atendimento inequívoco ao requisito. Uma revisão prospectiva com ao menos 30 chamados distintos, anotadores identificados e vereditos independentes permitiria comparar o juiz com uma referência mais adequada e relatar seus erros semânticos.

## 4.6 Regressão provocada por mudança de prompt

![Figura 4 — Acurácia dos prompts na regressão real](figuras/regressao.png)

Fonte: CSV da execução 20261123-213619 (2026). Vinte chamados pareados; avaliação exata sem juiz.

O prompt original acertou dez dos vinte chamados, enquanto o degradado não produziu nenhuma resposta aceita, resultando em queda de 50 pontos percentuais. Não houve resposta vazia em nenhuma condição. O intervalo total registrado no log foi 60,354703 s; não foram preservadas contagens de tokens dessa rodada. Os pares mantêm chamados e rótulos, permitindo verificar que a plataforma registra uma diferença quando a instrução é deliberadamente inadequada.

A amostra contém cinco chamados de Hardware. Se o modelo tivesse respondido literalmente Hardware em todos os casos, obteria cinco acertos, ou 25%. O resultado de 0% mostra que o prompt degradado não foi seguido dessa maneira sob o critério exigido: suas respostas extensas também falham na igualdade do texto integral. A regressão observada combina escolha de categoria e descumprimento do formato; não demonstra ausência absoluta de conteúdo relacionado à categoria correta.

O teste confirma a capacidade de detectar a queda nessa rodada, não a estabilidade estatística do tamanho da queda. A semente 42 fixa apenas os chamados selecionados. A geração não tem semente registrada e os dois prompts diferem em sua própria orientação, sem controle adicional de ordem. São necessários novos desenhos experimentais para estimar variação entre repetições ou isolar o efeito de cada parte da instrução.

## 4.7 Validade e alcance das evidências

A validade interna é limitada pela execução única, por parâmetros de amostragem não explicitados e pela ausência de controle detalhado de aquecimento e recursos. A validade de construto depende da definição das seis categorias e da igualdade textual adotada. A validade externa é restrita por chamados sintéticos, curtos e em número pequeno. Não há amostra de produção ou teste reservado que autorize extrapolar taxas de acerto para uma organização.

O baseline acrescentado nesta análise ajuda a interpretar os números, mas sua definição posterior não atende à ideia de métricas e comparação planejadas antes da implementação. Da mesma forma, a existência de 100 chamados no arquivo de testes não demonstra que eles tenham sido separados do desenvolvimento. Esses limites são registrados como características do estudo realizado, sem apresentar um novo desenho experimental como se tivesse sido executado.

A CI verde demonstra aprovação da suíte automatizada naquele commit. Não comprova qualidade do juiz, cobertura percentual, ausência de vulnerabilidades ou atendimento integral à rubrica. O painel demonstra consulta e inspeção dos arquivos, mas abre resultados históricos por padrão: 46/24/32 acertos e regressão 10/3. As execuções analisadas neste trabalho são 52/20/38 e 10/0, com caminhos próprios. Preservar a distinção evita interpretar uma captura histórica como evidência visual de uma rodada recente.

# 5 CONSIDERAÇÕES FINAIS

A plataforma registrou uma comparação de três modelos e uma regressão de prompt. Na bateria conhecida, Qwen 2.5 1.5B, Gemma 3 1B e Llama 3.2 3B obtiveram 52%, 38% e 20% de acurácia exata, frente ao baseline retrospectivo de 17%. A análise por categoria revelou concentrações de respostas ocultadas pela pontuação global.

A regressão reduziu a acurácia de 50% para 0% em vinte chamados pareados. O avaliador híbrido resolveu 110 correspondências em Python e registrou duas falhas de JSON nas 190 consultas adicionais. Isso sustenta o funcionamento do fluxo, mas não valida o juiz como referência independente nem autoriza encaminhar chamados reais sem supervisão.

Os limites incluem base sintética pequena, ausência de teste reservado comprovado, execução única e geração sem semente explícita. O acordo humano histórico abrange 30 avaliações de dez chamados distintos; não substitui uma revisão independente dos resultados recentes nem comprova inequivocamente o requisito de trinta casos humanos.

Uma implantação com dados reais precisaria definir finalidade, necessidade, base legal, retenção e acesso. A LGPD estabelece princípios e deveres de segurança pertinentes a esse planejamento (Brasil, 2018). Executar localmente não assegura conformidade: textos, logs e arquivos compartilhados também podem expor dados pessoais.

As licenças dos pesos são distintas da licença MIT do código. Em particular, o juiz Qwen 2.5 3B é distribuído sob a Qwen Research License, com restrição a fins não comerciais de pesquisa ou avaliação (Alibaba Cloud, 2024). A licença específica do dataset e dos resultados permanece sem definição no projeto. Essa pendência deve ser resolvida pelos responsáveis antes de estabelecer condições de redistribuição; não é solucionada pela simples confirmação de que os dados são sintéticos.

Como continuidade, propõe-se reservar uma bateria nova, definir metas antes de ajustar prompts, comparar um classificador supervisionado simples, realizar repetições controladas e revisar trinta chamados distintos com avaliadores humanos identificados. Também são pertinentes validação estruturada do juiz e melhor seleção de arquivos no painel. Essas propostas não foram executadas neste estudo. A contribuição atual é uma base verificável para desenvolvê-las sem confundir demonstração com validação abrangente.

# REFERÊNCIAS

ALIBABA CLOUD. **Qwen Research License Agreement**. [S. l.], 19 set. 2024. Disponível em: https://ollama.com/library/qwen2.5:3b/blobs/b5c0e5cf74cf. Acesso em: 1 dez. 2026.

BRASIL. **Lei nº 13.709, de 14 de agosto de 2018**. Lei Geral de Proteção de Dados Pessoais (LGPD). Brasília, DF: Presidência da República, 2018. Texto compilado. Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm. Acesso em: 1 dez. 2026.

BROWN, Tom B. et al. Language Models are Few-Shot Learners. In: **Advances in Neural Information Processing Systems**, v. 33, 2020. Disponível em: https://arxiv.org/abs/2005.14165. Acesso em: 1 dez. 2026.

CHIANG, Wei-Lin et al. Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference. In: **Proceedings of the 41st International Conference on Machine Learning**. Proceedings of Machine Learning Research, v. 235, p. 8359–8388, 2024. Disponível em: https://proceedings.mlr.press/v235/chiang24b.html. Acesso em: 1 dez. 2026.

LIANG, Percy et al. Holistic Evaluation of Language Models. **Transactions on Machine Learning Research**, 2023. Disponível em: https://arxiv.org/abs/2211.09110. Acesso em: 1 dez. 2026.

LIU, Yang et al. G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment. In: **Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing**. Singapore: Association for Computational Linguistics, 2023. p. 2511–2522. DOI: 10.18653/v1/2023.emnlp-main.153. Disponível em: https://aclanthology.org/2023.emnlp-main.153/. Acesso em: 1 dez. 2026.

OLLAMA. **Generate a response**. [S. l.], [2026?]. Disponível em: https://docs.ollama.com/api/generate. Acesso em: 1 dez. 2026.

SCIKIT-LEARN. **cohen_kappa_score**. [S. l.], [2026?]a. Disponível em: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html. Acesso em: 1 dez. 2026.

SCIKIT-LEARN. **DummyClassifier**. [S. l.], [2026?]b. Disponível em: https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyClassifier.html. Acesso em: 1 dez. 2026.

STREAMLIT. **Streamlit documentation**. [S. l.], [2026?]. Disponível em: https://docs.streamlit.io/. Acesso em: 1 dez. 2026.

VASWANI, Ashish et al. Attention Is All You Need. In: **Advances in Neural Information Processing Systems**, v. 30, 2017. Disponível em: https://arxiv.org/abs/1706.03762. Acesso em: 1 dez. 2026.

ZHENG, Lianmin et al. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. In: **Advances in Neural Information Processing Systems**, v. 36, 2023. Disponível em: https://arxiv.org/abs/2306.05685. Acesso em: 1 dez. 2026.

# APÊNDICE A — RASTREABILIDADE DAS EVIDÊNCIAS

Repositório: https://github.com/GuihCastro/plataforma-avaliacao-llm. A análise documental utiliza a versão após o merge do PR 27, commit f77797f21757c9af03f907c5bf2ca507514c8e2b. Esse identificador descreve a fonte consultada para a redação; não comprova o commit usado na inferência. O sidecar da comparação não registra esse último identificador.

Tabela 7 — Localização dos registros utilizados

| Evidência | Caminho relativo à raiz do repositório |
|---|---|
| Bateria | eval/datasets/test_cases.csv |
| Comparação real | eval/results/execucoes/20261126-200844/comparacao.csv |
| Metadados da comparação | eval/results/execucoes/20261126-200844/comparacao.csv.metadata.json |
| Log da comparação | evidencias/comparacao-20261126-200844.txt |
| Regressão real | eval/results/execucoes/20261123-213619/regressao.csv |
| Log da regressão | evidencias/regressao-20261123-213619.txt |
| Revisão humana histórica | eval/results/human_review_30_calibrated.csv |
| CI na tag v1.0 | actions/runs/45918634750 no repositório GitHub |

Fonte: arquivos e registros do repositório do projeto (2026).

Os arquivos de log preservam a codificação original UTF-16; o log da regressão apresenta acentos corrompidos na captura. As tabelas e os gráficos deste trabalho foram recalculados dos CSVs, sem reescrever os resultados originais. A tag v1.0 aponta para 7f6c641a3d487979b38bfc02f510acd10d448ace; alterações documentais posteriores não foram incorporadas àquela tag.

# APÊNDICE B — INSTRUÇÕES E CRITÉRIOS DE AVALIAÇÃO

Na comparação principal, o prefixo abaixo é seguido do texto do chamado:

“Classifique a mensagem de suporte de TI em exatamente uma destas categorias: Hardware, Software, Rede, Acesso, Instalação ou Configuração. Responda somente com o nome da categoria, sem explicações.”

Na regressão, essa instrução constitui o prompt original. O prompt degradado é:

“Classifique a mensagem de suporte de TI. Independentemente do conteúdo da mensagem, responda sempre Hardware.”

Para cada um, o script acrescenta duas quebras de linha e “Mensagem:”, seguido do chamado. A comparação aceita somente igualdade do texto integral normalizado com o rótulo esperado. Os prompts são artefatos do projeto, não citações de fontes externas. O template completo do juiz, as chamadas e as respostas estão preservados no sidecar e transcritos no relatório técnico da comparação.

Este texto foi reestruturado com apoio de IA a partir do rascunho e dos registros do projeto, incluindo redação de trechos, recálculo das métricas e preparação das figuras. O registro de uso acompanha os arquivos para incorporação ao PROMPTS.md. A IA não executou os experimentos de inferência nem produziu as anotações humanas. A revisão final do conteúdo e a conferência de cada citação e referência na fonte original cabem aos autores, conforme a orientação da disciplina.
