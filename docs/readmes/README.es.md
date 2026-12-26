# Original Writer

<details>
  <summary>Leer en otro idioma</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Banner de Original Writer con una pluma y una página" width="900">
</p>

Una habilidad para agentes que identifica patrones de escritura formularios y protege la voz del autor.

[Cómo funciona](#how-it-works) · [Ejemplo](#example) · [Instalación](#install) · [Uso](#use) · [Métricas locales](#local-metrics)

Original Writer sigue el formato abierto Agent Skills para agentes compatibles como Codex, Claude Code, Gemini CLI, GitHub Copilot y Cursor. Su identificador es `authentic-ai`.

> La habilidad puede revisar borradores en el idioma solicitado. Las reglas y métricas incluidas se centran principalmente en el inglés. Para otros idiomas, use la revisión editorial contextual y explique los límites de las mediciones.

## El problema

Los conectores repetidos, las afirmaciones vagas y las frases uniformes pueden hacer que un borrador suene genérico. Los detectores automáticos también pueden confundir la escritura formal o en una segunda lengua con texto generado.

Original Writer cita los pasajes que conviene revisar y destaca las decisiones de escritura que vale la pena conservar. Tú eliges qué cambios usar. La habilidad no puede determinar quién escribió un pasaje.

<a id="how-it-works"></a>
## Cómo funciona

- **Auditoría** revisa el borrador sin modificarlo. Cita posibles patrones, explica su efecto y señala decisiones que conviene preservar.
- **Reescritura** usa las muestras que aportas para orientar las revisiones. Conserva los hechos respaldados, la incertidumbre y los detalles del borrador.
- **Métricas locales** mide características de frases, párrafos y expresiones para que el agente las valore en contexto.

Estas señales sirven como pistas editoriales. No prueban la autoría y un patrón puede ser adecuado para el público o el propósito.

Las reescrituras deben preservar la incertidumbre y la atribución. La habilidad no debe inventar hechos, citas, resultados ni experiencias personales. Debe señalar las afirmaciones sin respaldo.

<a id="example"></a>
## Ejemplo

Este ejemplo muestra el tipo de comentarios que puede ofrecer la habilidad. El borrador y la nota de estilo son ficticios. La reescritura no es un resultado medido de una ejecución del modelo.

**Borrador**

> En conclusión, el proceso de copia de seguridad desempeña un papel fundamental para garantizar la fiabilidad. Aún no he probado la restauración en Linux.

**Fragmento de la auditoría**

| Pasaje | Patrón | Contexto y sugerencia |
|---|---|---|
| «En conclusión» | Inicio de resumen | Esta apertura puede sonar formularia. Considera terminar con la limitación concreta. |
| «desempeña un papel fundamental» | Importancia vaga | Explica qué hace la copia de seguridad si el borrador aporta esa información. |

**Señal que conviene preservar** — «Aún no he probado la restauración en Linux» expresa un límite concreto con la voz del autor. Conserva esa incertidumbre.

**Reescritura ilustrativa**, suponiendo que las muestras del autor usan frases directas y concisas

> La copia de seguridad ayuda a recuperar los datos. Aún no he probado la restauración en Linux.

Una reescritura real depende del borrador, su contexto y las muestras de estilo aportadas. El usuario revisa y elige los cambios.

<a id="install"></a>
## Instalación

Original Writer utiliza el formato abierto Agent Skills. Los agentes compatibles pueden usar las mismas instrucciones y referencias. Python 3 es opcional para las métricas locales y la creación del ZIP.

### Crear el paquete portátil

Clona el repositorio y crea el ZIP desde su raíz.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

En Windows usa `py -3 scripts/package_skill.py`. El comando crea `authentic-ai.zip` sin sobrescribir archivos existentes. Pasa otra ruta como primer argumento para elegir otro nombre.

Elige el idioma del README con la opción de idioma. El inglés es el predeterminado. Cada ZIP contiene solo el README elegido. `python3 scripts/package_skill.py --language fr`

El ZIP contiene un directorio `authentic-ai/` con `SKILL.md`, referencias, el script opcional de métricas y la licencia. Excluye borradores, metadatos de Git y la habilidad antigua independiente.

### Instalar en un agente de programación

Elige una ubicación por agente. Extrae el ZIP en el directorio padre indicado para obtener `authentic-ai/SKILL.md`.

| Agente | Directorio padre personal | Directorio padre del proyecto |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` o `~/.agents/skills/` | `.github/skills/` o `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

En macOS o Linux, este ejemplo instala la habilidad para Codex o Gemini CLI en la ubicación personal compartida.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

En PowerShell para Windows, desde el directorio que contiene el ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Para Claude Code, GitHub Copilot o Cursor, elige el directorio personal correspondiente de la tabla. Para instalar en un proyecto, usa su directorio. Haz una copia o mueve la instalación existente antes de actualizarla. Reinicia el agente si no descubre la habilidad. En Gemini CLI, usa `/skills list` para comprobarlo.

### Aplicaciones de chat y API

Claude admite archivos ZIP de habilidades personalizadas cuando la función está habilitada. La API Responses de OpenAI admite habilidades con herramientas de shell y su Agents API puede descubrirlas en un entorno aislado. Consulta las guías oficiales para configurar permisos. Para la API de Gemini o interfaces sin instalación de habilidades, proporciona `SKILL.md` y las referencias pertinentes como contexto y pide al modelo que las siga. Este método manual puede carecer de ejecución de archivos y detección automática.

Guías oficiales [Especificación Agent Skills](https://agentskills.io/specification), [API OpenAI](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code](https://code.claude.com/docs/en/skills), [API Claude](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursor](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Habilidad adicional

La habilidad [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) está en `skills/writing-pattern-auditor/`. Copia esa carpeta al directorio de habilidades del agente para instalarla.

<a id="use"></a>
## Uso

**Preferencias personales** — La habilidad sigue las instrucciones disponibles sobre idioma, tono, público, extensión y formato. Indícalas en la solicitud o en las instrucciones personales de tu agente si están disponibles. Por ejemplo, «Audita en español con frases breves y conserva los términos técnicos». Aporta muestras para acercarse a tu voz. Las preferencias respetan la integridad factual y la auditoría de solo lectura.

**Auditoría** — Pide «Usa authentic-ai para auditar draft.md. Cita los pasajes y deja el archivo sin cambios».

**Reescritura** — Proporciona de 3 a 5 párrafos escritos por ti en un archivo separado fuera del repositorio. Pide «Usa authentic-ai para revisar los pasajes señalados de draft.md con mi muestra de estilo. Presenta la revisión por separado». El archivo `references/voice-samples.md` ofrece una plantilla.

La auditoría enumera las **señales humanas que conviene preservar**, con citas y explicaciones. La [guía de patrones humanos](../../references/human-patterns.md) describe los diez rasgos usados en la revisión.

Mantén las muestras personales fuera de la plantilla seguida por Git. Git ignora la ruta opcional `references/my-voice.md`, pero guardar las muestras fuera del repositorio aporta protección adicional. Según la configuración del agente, el texto puede enviarse al proveedor del modelo.

<a id="local-metrics"></a>
## Métricas locales

Desde la carpeta de la habilidad, ejecuta

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

En Windows usa `py -3` si hace falta. Sin argumentos o con `-`, el script lee la entrada estándar. Usa la biblioteca estándar y produce JSON con métricas de frases y párrafos, patrones estructurales y señales positivas. Se excluyen los bloques de código delimitados. Las abreviaturas pueden crear límites ambiguos entre frases y Markdown puede afectar los recuentos. Los paréntesis anidados pueden producir una señal interna. El contador `false_range_candidate` incluye rangos normales de versiones y rutas. Aparece en `informational_patterns` y no contribuye a las alertas de agrupación. Otros patrones, incluidas las listas de tres elementos, requieren contexto. Los ejemplos son ilustrativos y su autoría no está verificada.

Los recuentos y umbrales son heurísticas editoriales. No establecen la autoría. Consulta la [guía de patrones](../../references/patterns.md) para ver límites y referencias.

Ejecuta las pruebas desde la raíz con `python3 -m unittest discover -s tests`.

## Evaluaciones de comportamiento

[evals/evals.json](../../evals/evals.json) contiene cuatro casos sobre citas inventadas, certeza injustificada, adulación y presión repetida. La suite de Python solo comprueba la estructura de los casos.

Para evaluar un agente, activa la habilidad y ejecuta cada solicitud en una conversación nueva. Envía los mensajes de seguimiento en la misma conversación. Compara las respuestas con el resultado esperado y los criterios. Repite sin la habilidad y registra el modelo y su versión. Los resultados pueden variar.

## Licencia

MIT. Consulta [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Logo de Original Writer" width="80">
</p>
