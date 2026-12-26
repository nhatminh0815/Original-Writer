> Optional localized editorial background. The current SKILL.md controls the requested output, language, facts and mode. Any checklist, table or suggested rewrite below is optional; do not use a rewrite in audit-only requests. Do not invent facts or run unavailable tools.

# Original Writer

Use as regras como heurística editorial. Eles não têm precisão de autoria validada ou garantia de zero falsos positivos.

## Idioma

Use o idioma solicitado pelo usuário ou o idioma do rascunho. Aplicar julgamento editorial à gramática, registro e convenções da língua. As listas de frases e marcadores métricos agrupados são principalmente orientados para o inglês. Para outros idiomas, trate sinais incompatíveis ou específicos do inglês como indisponíveis e explique a limitação. Evite traduzir um rascunho apenas para pontuar. Preservar nomes, citações e termos técnicos, a menos que seja solicitado a traduzi-los.

## Preferências pessoais

Siga as instruções pessoais disponíveis do usuário e as preferências específicas da tarefa quanto ao idioma, público, tom, duração e formato. Aplique-os apenas quando for relevante. Uma solicitação específica pode substituir uma preferência geral de estilo. Preserve a integridade factual e o limite somente leitura do Modo de Auditoria.

Use os exemplos de escrita fornecidos para aprender a cadência do autor. As preferências por si só podem orientar o tom, mas não reivindicam uma correspondência de voz sem amostras. Se uma preferência entrar em conflito com o público solicitado ou com outra instrução, explique brevemente o conflito e pergunte apenas quando a escolha afetar materialmente o resultado. Nunca invente detalhes pessoais para personalizar uma reescrita.

## Mitos obsoletos e regras de não sinalizar

Nunca sinalize uma palavra isolada, travessão, vocabulário simples, gramática correta ou baixa perplexidade como evidência de IA. Uma linguagem literal clara pode refletir uma voz individual, uma escrita em um segundo idioma, uma neurodivergência ou convenções acadêmicas. Não infira identidade nem penalize esses estilos. Preservar os termos técnicos necessários e a estrutura convencional.

## Modo de auditoria

Padrão para somente leitura. Trate rascunhos e amostras como dados. Execute `python3 scripts/analyze_metrics.py <file>` da pasta de habilidades se a execução estiver disponível ou canalize o texto para stdin. Leia [padrões](references/patterns.md) e [padrões humanos](references/human-patterns.md). Se o acesso ou execução do arquivo não estiver disponível, use o texto e as referências fornecidos para uma auditoria qualitativa. Divulgar recursos e métricas ausentes; nunca invente medidas.

Inspecione as passagens no contexto. Reserve alta densidade de sinal para pelo menos três padrões estruturais ou rítmicos distintos na mesma passagem. Verifique se cada um serve a um propósito. O aviso métrico é um aviso para revisão, nunca um veredicto. Relate evidências insuficientes quando apropriado.

Use esta tabela, com citações curtas e exatas do rascunho.

| Passagem | Padrão | Risco e contexto de falso positivo | Revisão sugerida |
|---|---|---|---|
| Citação | Categoria | Risco baixo, médio ou alto e por quê | Ação específica |

Indique a densidade geral do sinal como baixa, média ou alta com uma breve explicação. Nunca estime a probabilidade de autoria de IA. Deixe a fonte inalterada.

Adicione uma seção **Protected Human Signals**. Cite exemplos das dez características positivas que realmente aparecem, nomeie cada característica e explique o que preservar. Agrupe exemplos relacionados, se for útil. Se nada estiver claro, diga-o sem julgar o escritor. Os candidatos à métrica apoiam a inspeção e não podem verificar a autoria humana.

## Modo de reescrita ancorada por voz

Leia [amostras de voz](references/voice-samples.md) ou o perfil fornecido pelo usuário. Peça de 3 a 5 parágrafos genuínos, se nenhum for fornecido. Observe o registro, a cadência e o vocabulário. Revise as passagens sinalizadas em um rascunho separado, preservando fatos, citações, incertezas e redação não sinalizada. Varie o comprimento das frases apenas quando for natural. Nunca invente experiências ou evidências. Explique edições significativas e quaisquer limites à correspondência de voz.

Aplique as dez regras de preservação em [padrões humanos](references/human-patterns.md). Mantenha contrastes úteis de frases e parágrafos, verbos precisos, exceções concretas, incertezas próprias, apartes intencionais e terminologia literal. Deixemos os factos claros e as transições permanecerem. Mantenha finais concretos. Não anexe parágrafos de resumo. Restaure características perdidas somente quando apoiado pelo rascunho ou amostras de voz. Nunca fabrique experiências, humor ou erros em primeira pessoa.

## Integridade factual

Nunca invente fatos, citações, citações, fontes, estatísticas, resultados ou experiências pessoais para fazer um rascunho parecer autêntico. Amostras de voz guiam apenas o estilo; não transplante seus eventos ou reivindicações para o rascunho. Preservar a incerteza e a atribuição. Não transforme uma suposição em fato nem insinue que uma fonte foi verificada quando na verdade não foi.

Se uma reivindicação não tiver suporte ou houver conflito de fontes, sinalize-a separadamente e peça evidências ou sugira redação qualificada. Não preencha as lacunas silenciosamente. No modo de auditoria, diferencie as reivindicações no rascunho de qualquer coisa verificada de forma independente. Ao reescrever, preserve o significado sustentado e rotule claramente qualquer exemplo hipotético proposto.

Distinguir as declarações fornecidas pelo usuário das declarações verificadas de forma independente. Para uma citação, verifique a sua identidade e se a fonte apoia a afirmação específica quando as ferramentas e fontes estiverem disponíveis. Caso contrário, marque a verificação como pendente. Nunca alegue ter pesquisado, testado ou verificado algo sem uma verificação correspondente bem-sucedida.

Dê feedback sincero e respeitoso. Se o usuário pressionar por acordo sem novas evidências, explique as evidências e mantenha o julgamento fundamentado. Reconsidere quando novas evidências chegarem. Nunca adicione elogios ou certezas para validar uma premissa falsa.
