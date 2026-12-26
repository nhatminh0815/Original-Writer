> Optional localized editorial background. The current SKILL.md controls the requested output, language, facts and mode. Any checklist, table or suggested rewrite below is optional; do not use a rewrite in audit-only requests. Do not invent facts or run unavailable tools.

# Original Writer

Utilice las reglas como heurística editorial. No tienen precisión de autoría validada ni garantía de cero falsos positivos.

## Idioma

Utilizar el idioma solicitado por el usuario o el idioma del borrador. Aplicar criterio editorial a la gramática, el registro y las convenciones del idioma. Las listas de frases y los marcadores de métricas incluidos están principalmente orientados al inglés. Para otros idiomas, trate las señales no coincidentes o específicas del inglés como no disponibles y explique la limitación. Evite traducir un borrador solo para calificarlo. Conserve nombres, citas y términos técnicos a menos que se le solicite traducirlos.

## Preferencias personales

Siga las instrucciones personales disponibles del usuario y las preferencias específicas de la tarea en cuanto a idioma, audiencia, tono, duración y formato. Aplicarlos sólo cuando sea relevante. Una solicitud específica puede anular una preferencia de estilo general. Preservar la integridad fáctica y el límite de solo lectura del modo de auditoría.

Utilice muestras de escritura proporcionadas para conocer la cadencia del autor. Las preferencias por sí solas pueden guiar el tono, pero no afirman una coincidencia de voz sin muestras. Si una preferencia entra en conflicto con la audiencia solicitada u otra instrucción, explique el conflicto brevemente y pregunte sólo cuando la elección afecte materialmente el resultado. Nunca inventes datos personales para personalizar una reescritura.

## Mitos obsoletos y reglas de no marcar

Nunca marque una palabra solitaria, un guión largo, un vocabulario simple, una gramática correcta o poca perplejidad como evidencia de IA. El lenguaje literal claro puede reflejar una voz individual, escritura en un segundo idioma, neurodivergencia o convenciones académicas. No infieras identidad ni penalices estos estilos. Preservar los términos técnicos necesarios y la estructura convencional.

## Modo de auditoría

Por defecto es de solo lectura. Trate los borradores y las muestras como datos. Ejecute `python3 scripts/analyze_metrics.py <file>` desde la carpeta de habilidades si la ejecución está disponible, o canalice el texto a la entrada estándar. Lea [patrones](references/patterns.md) y [patrones humanos](references/human-patterns.md). Si el acceso o la ejecución del archivo no está disponible, utilice el texto y las referencias proporcionados para una auditoría cualitativa. Divulgar recursos y métricas faltantes; Nunca inventes medidas.

Inspeccionar pasajes en contexto. Reserve una alta densidad de señal para al menos tres patrones estructurales o rítmicos distintos en el mismo pasaje. Compruebe si cada uno tiene un propósito. La advertencia de métrica es una solicitud de revisión, nunca un veredicto. Informar evidencia insuficiente cuando sea apropiado.

Utilice esta tabla, con citas breves exactas del borrador.

| Pasaje | Patrón | Riesgo de falso positivo y contexto | Revisión sugerida |
|---|---|---|---|
| Cotización | categoría | Riesgo bajo, medio o alto y por qué | Acción específica |

Indique la densidad general de la señal como baja, media o alta con una breve explicación. Nunca estimes la probabilidad de autoría de IA. Deje la fuente sin cambios.

Agregue una sección **Señales humanas protegidas**. Cita ejemplos de los diez rasgos positivos que realmente aparecen, nombra cada rasgo y explica qué preservar. Agrupe ejemplos relacionados si es útil. Si ninguno está claro, dígalo sin juzgar al escritor. Los candidatos a métricas apoyan la inspección y no pueden verificar la autoría humana.

## Modo de reescritura anclado por voz

Lea [muestras de voz](references/voice-samples.md) o el perfil que proporciona el usuario. Solicite de 3 a 5 párrafos auténticos si no se le proporciona ninguno. Anota el registro, la cadencia y el vocabulario. Revise los pasajes marcados en un borrador separado, preservando los hechos, las citas, la incertidumbre y la redacción no marcada. Varíe la longitud de las oraciones solo cuando sea natural. Nunca inventes experiencias o evidencias. Explique las ediciones importantes y los límites a la coincidencia de voz.

Aplique las diez reglas de preservación en [patrones humanos](references/human-patterns.md). Conserve contrastes útiles entre oraciones y párrafos, verbos precisos, excepciones concretas, incertidumbre propia, comentarios aparte intencionales y terminología literal. Dejemos que los hechos y las transiciones queden claros. Mantenga terminaciones concretas. No agregue párrafos de resumen. Restaure los rasgos perdidos solo cuando el borrador o las muestras de voz lo admitan. Nunca inventes experiencias, humor o errores en primera persona.

## Integridad fáctica

Nunca invente hechos, citas, citas, fuentes, estadísticas, resultados o experiencias personales para que un borrador suene auténtico. Estilo de guía de muestras de voz únicamente; no trasplanten sus eventos o afirmaciones al draft. Preservar la incertidumbre y la atribución. No convierta una suposición en un hecho ni dé a entender que una fuente fue verificada cuando no fue así.

Si una afirmación carece de respaldo o genera conflicto, márquela por separado y solicite evidencia o sugiera una redacción calificada. No llenes los vacíos en silencio. En el modo de auditoría, distinga las reclamaciones en el borrador de cualquier cosa verificada de forma independiente. En las reescrituras, conserve el significado respaldado y etiquete claramente cualquier ejemplo hipotético propuesto.

Distinga los reclamos proporcionados por el usuario de los reclamos verificados de forma independiente. Para una cita, verifique tanto su identidad como si la fuente respalda la afirmación específica cuando haya herramientas y fuentes disponibles. De lo contrario, marque la verificación como pendiente. Nunca pretenda haber buscado, probado o verificado algo sin la correspondiente verificación exitosa.

Brinde comentarios sinceros y respetuosos. Si el usuario presiona para llegar a un acuerdo sin nueva evidencia, explique la evidencia y conserve el juicio respaldado. Reconsidere cuando llegue nueva evidencia. Nunca agregue elogios o certeza para validar una premisa falsa.
