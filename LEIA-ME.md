# Arquivos preparados para revisão e integração

Preparação original em 01/12/2026 e integração dos Markdown em 02/12/2026, a partir do repositório após o PR 27, commit `f77797f21757c9af03f907c5bf2ca507514c8e2b`. Nenhum commit, push, alteração de tag ou nova inferência foi realizado nesta preparação.

## O que copiar

O pacote já contém os arquivos Markdown completos e atualizados. Não é necessário editar textos, corrigir nomes ou incorporar trechos manualmente.

Na branch `docs/entrega-final`, criada a partir da `main` atualizada, copie estes itens para a raiz do projeto:

| Item do pacote | Operação |
|---|---|
| `README.md` | Substituir o arquivo da base indicada. |
| `PROMPTS.md` | Substituir o arquivo da base indicada; seu histórico anterior foi preservado integralmente e os registros novos já foram incorporados. |
| `.gitattributes` | Adicionar na raiz; identifica o PDF da pesquisa como binário no Git e preserva seus bytes. |
| Conteúdo de `docs/` | Mesclar na pasta existente, adicionando os arquivos novos e substituindo `documentacao-tecnica.md`. |
| Conteúdo de `evidencias/` | Mesclar na pasta existente, substituindo o índice e adicionando os dois registros de cobertura. |

Mescle as pastas sem apagar os demais arquivos do projeto. As capturas, resultados e logs que já estavam no repositório não foram duplicados no pacote. O arquivo avulso `registro-para-PROMPTS.md` não é mais necessário: o conteúdo já está no `PROMPTS.md` completo.

Esta entrega contém atualizações de documentação e um utilitário de recálculo; não é uma cópia completa do sistema. Se o seu checkout tiver outras alterações locais, preserve-as e confira o diff antes de substituir arquivos completos.

## Conferência do PDF

- A4, Arial incorporada, corpo 12, entrelinhas 18 pontos, margens superior/esquerda de 3 cm e inferior/direita de 2 cm.
- Capa, folha de rosto, resumo, abstract, listas, sumário com páginas, cinco capítulos, referências e dois apêndices.
- 18 páginas textuais; pré-textuais e pós-textuais fora dessa contagem. Quatro figuras e seis tabelas numeradas no corpo.
- 12 referências, incluindo seis artigos científicos. Metadados e passagens pertinentes foram consultados nas fontes indicadas; a conferência final pelo grupo continua necessária, conforme a disciplina.
- As datas `[2026?]` de páginas de documentação sem data de publicação identificada são estimativas explicitadas, e não datas comprovadas de lançamento. O acesso ocorreu em 01/12/2026.
- Identificação: Guilherme Henrique de Castro (2409953), Hugo Miyada (2411493), Johnny Henrique Viudes (2413104), Mateus Henrique Gualberto Francisco dos Santos (2409692); professor Alessandro Silva Ferreira; Jundiaí, 2026.

As versões de referência para a organização foram NBR 14724:2024, 10520:2023, 6023:2025, 6028:2021, 6027:2012 e 6024:2012, conferidas em guias de bibliotecas universitárias. Não se declara certificação formal de conformidade nem leitura integral de normas cujo acesso é restrito. Fontes de apoio: [UFES](https://biblioteca.ufes.br/normalizacao) e [guia UCPel 2025](https://biblioteca.ucpel.edu.br/wp-content/uploads/2025/09/Guia-para-elaboracao-de-trabalhos-academicos-UCPEL-2o-edicao-2025-3.pdf). Não foi fornecido um modelo institucional específico.

## O que a rubrica ainda exige atenção

| Ponto | Situação documentada |
|---|---|
| Trinta casos humanos | Há 30 avaliações históricas de apenas dez chamados distintos. Não foi criada ou simulada uma nova revisão humana. A suficiência dessa amostra para o requisito não está comprovada. |
| Teste separado e planejamento prévio | Não há evidência verificada de teste reservado ou metas de acurácia registradas antes do código. O baseline de 17% é uma referência retrospectiva. |
| Erros do juiz | Duas falhas de JSON estão documentadas. A comparação recente não possui referência humana independente para estimar erro semântico do juiz. |
| Vídeo | A versão mantida por Guilherme tem cerca de 1min43s, sem narração audível, e continua abaixo dos 3–5 minutos solicitados. |
| Licenças | As dos pesos estão identificadas; dataset e resultados continuam sem licença específica definida. |
| Contribuição individual | Este pacote não avalia a defesa oral nem substitui a comprovação de contribuições individuais. |

O pacote melhora a documentação; não produz retroativamente um planejamento experimental ou uma validação humana que não foram registrados. Não foi atribuída pontuação à entrega.

## Verificar depois de copiar

Na raiz do projeto, execute:

```powershell
python docs/recalcular_metricas.py
git diff --check
git status --short
```

O recálculo deve mostrar 52/20/38 acertos, regressão 10/0, 190 consultas adicionais ao juiz e dois vereditos inválidos. No arquivo LF do Git, o hash bruto difere do registrado na rodada CRLF; a variante CRLF calculada deve coincidir, sem alterar o original. Não foi necessário executar modelos para conferir esses números.

A nova medição de testes teve 43 testes e 16 subtestes aprovados, com 53,58% de cobertura de linhas de todo `src` e `eval`, sem branches e sem coleta automática do subprocesso. Ela é distinta da CI já aprovada da tag `v1.0`. Revise o diff antes de integrar os arquivos e confira o conteúdo acadêmico antes da entrega.
