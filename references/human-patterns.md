# Positive Human Baseline

Use these ten signals to identify choices worth preserving in a particular draft. They can occur in human, assisted, and generated prose. Their absence says nothing about authorship or quality. Examples below are invented for illustration. Restore a lost feature only when the original draft or supplied voice samples support it.

## Four periods of writing craft

- **Classical rhetoric** used periodic and cumulative sentences, selective emphasis and appeals adapted to an audience. Both balanced and uneven structures can be deliberate.
- **Twentieth-century plain style** includes journalism, Orwell's criticism of stale language and Strunk and White's advice on concise prose. These are editorial traditions with different aims, not universal rules.
- **Early web and blogging** made personal accounts, hyperlinks, asides and informal register shifts visible in many genres. Formal web writing also exists.
- **Post-AI writing, 2023–2026** includes discussion of “proof of human” details and voice. Such details can be fabricated or generated. Verify claims independently and never manufacture personal experience.

Flower and Hayes describe composing as recursive planning, translating and reviewing. The theory motivates attention to purpose and revision choices. It does not predict a unique sentence rhythm. Burrows' Delta compares standardized frequencies of common words across texts in a reference set. The current analyzer does not calculate Delta. Zipf describes a broad rank-frequency relationship in language. It does not distinguish authors. GLTR visualizes model token probabilities, which require a language model and are not computed here. Liang et al. found bias in the detectors and non-native English samples they studied. Their study does not establish a neurodivergence-specific effect.

## Ten positive writing signals

| # & Signal Name | Concrete Human Example | Why Humans Write This Way | How AI Typically Flattens It | Preservation / Restoration Rule |
|---|---|---|---|---|
| 1. Sentence-Length Burstiness (rhythmic) | “It failed. The retry waited for the queue to drain before checking the lease again, which made the delay much harder to reproduce.” | Emphasis and explanation can require different lengths. | A revision may equalize sentence lengths. | Keep useful short sentences near longer explanations. Restore contrast only when supported by the voice. |
| 2. Plain-Verb Lexical Spikiness (lexical) | “We ripped out the cache and fixed the retry loop.” | Familiar verbs can pair with precise domain nouns. | A revision may replace direct verbs with abstract nouns. | Preserve precise verbs and technical terms. Respect formal register where needed. |
| 3. Lived Failure and Edge-Case Anchors (evidentiary) | “On 12 May, the import failed with E104 in Lyon.” | A specific exception may explain why a decision mattered. | A revision may generalize the exception into a vague risk. | Retain supplied dates, places, errors and anecdotes. Never invent them. |
| 4. Owned Epistemic Uncertainty (pragmatic) | “I haven't tested this on ARM yet.” | Writers can identify the limits of their own knowledge. | A revision may replace the speaker with impersonal hedging. | Preserve who knows what and how certain they are. |
| 5. Asymmetric Paragraph Weight (structural) | A two-line result follows a detailed account of an unusual failure. | Writers may spend more space on the surprising part. | A revision may redistribute material into equal blocks. | Keep emphasis proportional to the argument and the writer's intent. |
| 6. Abrupt or Concrete Endings (discourse) | “The patch shipped at 5:12 p.m.” | A fact can provide sufficient closure. | A revision may append a general takeaway. | Keep an effective concrete ending. Add a summary only when the format or user requires it. |
| 7. Register Shifts and Dry Asides (voice) | “The migration ran twice (a feature nobody requested).” | Humor and parentheticals can reflect the relationship with the reader. | A revision may remove an aside or make it overly explicit. | Preserve intentional shifts and asides when consistent with the audience. |
| 8. Unexplained Omission (rhetorical) | “The backup was empty.” | Readers can infer a consequence from a sufficiently clear fact. | A revision may add a clause such as “highlighting the importance of backups.” | Let clear facts stand. Explain consequences when the reader needs them. |
| 9. Implicit Transitions (discourse) | “The queue filled overnight. By noon, three workers had stopped.” | Adjacent facts may already establish the connection. | A revision may insert mechanical connectors. | Preserve clear links between ideas. Add transitions only to resolve ambiguity. |
| 10. Literal and Plain-English Clarity (inclusive baseline) | “The client sends a token. The server checks the token.” | Repeated terms and literal syntax can support precision, including for multilingual and neurodivergent writers. | A revision may substitute synonyms or figurative language unnecessarily. | Keep simple syntax and repeated terms when they serve clarity. Never penalize them. |

## Evidence and limits

These are editorial possibilities. The examples of flattening describe possible revision errors, not measured frequencies. Do not assign a positive score to a person, demand a trait, infer disability or language background, or add first-person claims to make prose seem authentic. The analyzer counts only a subset of observable candidates. It cannot verify lived experience, factual accuracy, intent or voice.

## References

1. Burrows, J. (2002). [Delta: A Measure of Stylistic Difference and a Guide to Likely Authorship](https://doi.org/10.1093/llc/17.3.267). Relative stylistic comparison.
2. Flower, L. and Hayes, J. R. (1981). [A Cognitive Process Theory of Writing](https://doi.org/10.58680/ccc198115885). A model of composing processes.
3. Gehrmann, S., Strobelt, H. and Rush, A. M. (2019). [GLTR](https://aclanthology.org/P19-3019/). Model-based token visualization.
4. Kobak, D. et al. (2025). [Delving into LLM-assisted writing in biomedical publications through excess vocabulary](https://pubmed.ncbi.nlm.nih.gov/40601754/). Aggregate vocabulary changes.
5. Liang, W. et al. (2023). [GPT detectors are biased against non-native English writers](https://arxiv.org/abs/2304.02819). Bias in the evaluated setting.
6. Orwell, G. (1946). [Politics and the English Language](https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-%20works/politics-and-the-english-language/). Editorial essay.
7. SIGHUM/LaTeCH-CLfL (2026). [Workshop proceedings](https://aclanthology.org/2026.latechclfl-1/). Research collection covering varied texts.
8. Strunk, W. Jr. and White, E. B. (1959). *The Elements of Style*. [Publication history](https://news.cornell.edu/stories/2009/03/omit-needless-words-elements-style-turns-50). Style advice.
9. Wikipedia contributors. [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). A changing community essay.
10. Zipf, G. K. (1949). [Human Behavior and the Principle of Least Effort](https://www.ncbi.nlm.nih.gov/nlmcatalog/274664). Rank-frequency context.
