# Guía editorial de patrones

Estos nueve patrones son indicaciones de revisión. Se inventan ejemplos. Las posibles causas a continuación son hipótesis sobre el comportamiento del modelo y las convenciones de escritura comunes. No pueden establecer una causa de entrenamiento o aprendizaje reforzado a partir de retroalimentación humana (RLHF) para ningún pasaje. Busque tres patrones distintos en el mismo pasaje antes de asignar alta densidad.

| Patrón y categoría | Ejemplo | Posible causa | Riesgo de falso positivo | Revisión |
|---|---|---|---|---|
| Paralelismo negativo, retórica. | "No es sólo un escritorio, es un movimiento". | Los marcos contrastantes pueden hacer que una respuesta suene enfática. | Medio | Indique la distinción real. |
| Simetría de tres partes, retórica | "Rápido, confiable y escalable". | Las listas equilibradas son comunes en la prosa promocional refinada. | Medio | Conserve únicamente elementos significativos y proporcione pruebas cuando estén disponibles. |
| Importancia indebida, argumento | "Un testimonio fundamental del progreso". | El elogio puede sustituir la explicación de la importancia. | Medio | Describe el cambio específico y sus consecuencias. |
| Análisis participativo, sintaxis. | "Se inauguró en mayo, destacando su compromiso". | Un participio final puede adjuntar una interpretación sin fundamento. | Medio | Explique la conexión o elimine la interpretación. |
| Falsos rangos, retórica. | "Desde escritorios silenciosos hasta movimientos globales". | Los rangos amplios pueden implicar amplitud sin una escala compartida. | Medio | Nombra puntos finales comparables o enumera ejemplos reales. |
| Atribución vaga, evidencia | "Los expertos coinciden en que funciona". | La atribución genérica puede llenar un vacío en el apoyo. | Medio | Pregunte qué expertos y qué pruebas ofrecen. |
| Reformulación de resúmenes, estructura. | “En conclusión, el escritorio ha cambiado”. | Un resumen de cierre puede repetir la apertura sin agregar información. | Medio | Mantenga una implicación útil o elimine el resumen. |
| Direcciones escénicas, estructura. | "Aquí está la cuestión. Analicemos esto". | El diálogo del asistente a menudo anuncia el siguiente paso. | Medio | Comience con el punto a menos que la señal conversacional se ajuste a la audiencia. |
| Micropárrafos uniformes, ritmo. | Tres párrafos sucesivos de dos oraciones de extensión similar | El formateo repetido puede producir una cadencia uniforme. | Medio | Agrupe las ideas por propósito y varíe la extensión cuando el significado lo requiera. |

## Mitos obsoletos y altas trampas de falsos positivos

1. Prohibiciones de una sola palabra. "Profundizar" y guiones largos son opciones de lenguaje comunes. Revise su función en contexto.
2. Baja perplejidad y vocabulario sencillo. El lenguaje predecible puede reflejar claridad, escritura en un segundo idioma, discapacidad o un registro formal. El guión no mide la perplejidad. Nunca infieras la identidad de un escritor a partir del estilo.

## Contexto de la investigación

Los cuatro períodos siguientes resumen la evolución, con límites aproximados. Las nueve reglas son heurísticas editoriales y no han sido validadas como clasificador de 2026.

- 2014-2018: la investigación estadística sobre autoría examina la variación estilística entre textos y géneros.
- 2019-2022: la generación neuronal motiva a herramientas como GLTR a visualizar probabilidades de tokens.
- 2023-2024: una gran investigación de detección de modelos lingüísticos examina los métodos de probabilidad y los sesgos contra algunos escritores de una segunda lengua.
- 2025-2026: estudios de vocabulario a gran escala y tareas compartidas exploran el uso cambiante y la solidez entre modelos y condiciones de texto.

## lista de lectura

1. Gehrmann, Strobelt y Rush, 2019, [GLTR](https://aclanthology.org/P19-3019/). Visualización de probabilidad de token.
2. Liang et al., 2023, [Los detectores GPT están sesgados contra los escritores no nativos en inglés](https://arxiv.org/abs/2304.02819). Evidencia de sesgo en los detectores y muestras estudiadas.
3. Mitchell et al., 2023, [DetectGPT](https://arxiv.org/abs/2301.11305). Curvatura de probabilidad para la detección.
4. Bao et al., [Fast-DetectGPT](https://arxiv.org/abs/2310.05130), publicado en ICLR 2024. Curvatura de probabilidad condicional.
5. Kobak et al., 2025, [Profundizando en la escritura asistida por LLM en publicaciones biomédicas a través del exceso de vocabulario](https://pubmed.ncbi.nlm.nih.gov/40601754/). Cambios de vocabulario a nivel de población.
6. Kestemont, 2014, [Palabras funcionales en atribución de autoría](https://aclanthology.org/W14-0908/). Palabras funcionales y atribución estilística.
7. Editores de Wikipedia, [Signos de escritura con IA](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Un ensayo sobre una comunidad cambiante, no un estudio revisado por pares.
8. [PAN 2026](https://pan.webis.de/clef26/pan26-web/generated-content-analysis.html), tarea Voight-Kampff. Evaluación de la detección en condiciones cambiantes.
9. [Procedimientos SIGHUM LaTeCH-CLfL 2026](https://aclanthology.org/2026.latechclfl-1/). Investigación sobre análisis computacional de textos literarios y de otro tipo.
10. [Un examen práctico de detectores de texto generados por IA para modelos de lenguajes grandes](https://aclanthology.org/2025.findings-naacl.271/), 2025. Evaluación de configuraciones invisibles.
11. Juzek y Ward, 2025, [Uso excesivo y alineación de palabras](https://arxiv.org/abs/2508.01930). Un experimento sobre aprendizaje de preferencias y elecciones léxicas.

La investigación sobre detectores no valida las reglas editoriales ni el umbral de 0,35.
