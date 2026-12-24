# Guia de padrão editorial

Esses nove padrões são solicitações de revisão. Exemplos são inventados. As possíveis causas abaixo são hipóteses sobre o comportamento do modelo e convenções comuns de escrita. Eles não podem estabelecer uma causa de treinamento ou aprendizagem por reforço a partir de feedback humano (RLHF) para qualquer passagem. Procure três padrões distintos na mesma passagem antes de atribuir alta densidade.

| Padrão e categoria | Exemplo | Possível causa | Risco falso-positivo | Revisão |
|---|---|---|---|---|
| Paralelismo negativo, retórica | “Não é apenas uma mesa, é um movimento.” | Quadros contrastantes podem fazer uma resposta parecer enfática. | Médio | Indique a distinção real. |
| Simetria de três partes, retórica | “Rápido, confiável e escalável.” | Listas equilibradas são comuns em prosa promocional refinada. | Médio | Mantenha apenas itens significativos e forneça evidências quando disponíveis. |
| Significado indevido, argumento | “Um testemunho fundamental do progresso.” | O elogio pode substituir a explicação da importância. | Médio | Descreva a mudança específica e suas consequências. |
| Análise participativa, sintaxe | “Foi inaugurado em maio, destacando o seu compromisso.” | Um particípio final pode anexar uma interpretação não suportada. | Médio | Explique a conexão ou remova a interpretação. |
| Faixas falsas, retórica | “De mesas silenciosas a movimentos globais.” | Amplas faixas podem implicar amplitude sem uma escala compartilhada. | Médio | Nomeie endpoints comparáveis ou liste exemplos reais. |
| Atribuição vaga, evidência | “Os especialistas concordam que funciona.” | A atribuição genérica pode preencher uma lacuna no apoio. | Médio | Pergunte quais especialistas e quais evidências eles oferecem. |
| Reafirmando resumos, estrutura | “Concluindo, a mesa mudou.” | Uma recapitulação final pode repetir a abertura sem adicionar informações. | Médio | Mantenha uma implicação útil ou remova a recapitulação. |
| Direções de palco, estrutura | "O negócio é o seguinte. Vamos analisar isso." | O diálogo do assistente geralmente anuncia o próximo passo. | Médio | Comece com o ponto, a menos que a deixa de conversação se adapte ao público. |
| Microparágrafos uniformes, ritmo | Três parágrafos sucessivos de duas frases de comprimento semelhante | A formatação repetida pode produzir uma cadência uniforme. | Médio | Agrupe ideias por propósito e varie a extensão onde o significado exigir. |

## Mitos obsoletos e grandes armadilhas de falsos positivos

1. Proibições de uma única palavra. “Delve” e travessões são escolhas de linguagem comuns. Revise sua função no contexto.
2. Baixa perplexidade e vocabulário simples. A linguagem previsível pode refletir clareza, escrita em um segundo idioma, deficiência ou registro formal. O roteiro não mede perplexidade. Nunca infira a identidade de um escritor a partir do estilo.

## Contexto de pesquisa

Os quatro períodos abaixo resumem a evolução, com limites aproximados. As nove regras são heurísticas editoriais e não foram validadas como classificador de 2026.

- 2014–2018: a pesquisa estatística de autoria examina a variação estilística entre textos e gêneros.
- 2019–2022: a geração neural motiva ferramentas como o GLTR para visualizar as probabilidades dos tokens.
- 2023–2024: pesquisa de detecção de modelos de línguas grandes examina métodos de probabilidade e preconceitos contra alguns escritores de segunda língua.
- 2025–2026: estudos de vocabulário em grande escala e tarefas compartilhadas exploram a mudança no uso e a robustez entre modelos e condições de texto.

## Lista de leitura

1. Gehrmann, Strobelt e Rush, 2019, [GLTR](https://aclanthology.org/P19-3019/). Visualização de probabilidade de token.
2. Liang et al., 2023, [Os detectores GPT são tendenciosos contra escritores de inglês não nativos](https://arxiv.org/abs/2304.02819). Evidência de viés nos detectores e amostras estudadas.
3. Mitchell et al., 2023, [DetectGPT](https://arxiv.org/abs/2301.11305). Curvatura de probabilidade para detecção.
4. Bao et al., [Fast-DetectGPT](https://arxiv.org/abs/2310.05130), publicado no ICLR 2024. Curvatura de probabilidade condicional.
5. Kobak et al., 2025, [Aprofundando-se na escrita assistida por LLM em publicações biomédicas por meio do excesso de vocabulário](https://pubmed.ncbi.nlm.nih.gov/40601754/). Mudanças no vocabulário em nível populacional.
6. Kestemont, 2014, [Palavras funcionais na atribuição de autoria](https://aclanthology.org/W14-0908/). Palavras funcionais e atribuição estilística.
7. Editores da Wikipedia, [Sinais de IA escrevendo](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Um ensaio comunitário em mudança, não um estudo revisado por pares.
8. [PAN 2026](https://pan.webis.de/clef26/pan26-web/generated-content-analysis.html), tarefa Voight-Kampff. Avaliação da detecção sob condições variáveis.
9. [Procedimento SIGHUM LaTeCH-CLfL 2026](https://aclanthology.org/2026.latechclfl-1/). Pesquisa em análise computacional de textos literários e outros.
10. [Um exame prático de detectores de texto gerados por IA para modelos de linguagem grande](https://aclanthology.org/2025.findings-naacl.271/), 2025. Avaliação em configurações invisíveis.
11. Juzek e Ward, 2025, [Uso excessivo e alinhamento de palavras](https://arxiv.org/abs/2508.01930). Um experimento sobre aprendizagem de preferências e escolhas lexicais.

A pesquisa sobre detectores não valida as regras editoriais ou o limite de 0,35.
