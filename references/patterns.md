# Editorial pattern guide

These nine patterns are review prompts. Examples are invented. The possible causes below are hypotheses about model behavior and common writing conventions. They cannot establish a training or reinforcement learning from human feedback (RLHF) cause for any passage. Look for three distinct patterns in the same passage before assigning high density.

| Pattern and category | Example | Possible cause | False-positive risk | Revision |
|---|---|---|---|---|
| Negative parallelism, rhetoric | “It’s not just a desk, it’s a movement.” | Contrast frames can make an answer sound emphatic. | Medium | State the actual distinction. |
| Three-part symmetry, rhetoric | “Fast, reliable, and scalable.” | Balanced lists are common in polished promotional prose. | Medium | Keep only meaningful items and supply evidence where available. |
| Undue significance, argument | “A pivotal testament to progress.” | Praise can substitute for explaining importance. | Medium | Describe the specific change and its consequence. |
| Participial analysis, syntax | “It opened in May, highlighting its commitment.” | A trailing participle can attach an unsupported interpretation. | Medium | Explain the connection or remove the interpretation. |
| False ranges, rhetoric | “From quiet desks to global movements.” | Broad ranges can imply breadth without a shared scale. | Medium | Name comparable endpoints or list actual examples. |
| Vague attribution, evidence | “Experts agree it works.” | Generic attribution can fill a gap in support. | Medium | Ask which experts and what evidence they offer. |
| Restating summaries, structure | “In conclusion, the desk has changed.” | A closing recap can repeat the opening without adding information. | Medium | Keep a useful implication or remove the recap. |
| Stage directions, structure | “Here’s the thing. Let’s break this down.” | Assistant dialogue often announces the next step. | Medium | Start with the point unless the conversational cue fits the audience. |
| Uniform micro-paragraphs, rhythm | Three successive two-sentence paragraphs of similar length | Repeated formatting can produce an even cadence. | Medium | Group ideas by purpose and vary length where meaning calls for it. |

## Obsolete myths and high false-positive traps

1. Single-word bans. “Delve” and em dashes are ordinary language choices. Review their function in context.
2. Low perplexity and simple vocabulary. Predictable language can reflect clarity, second-language writing, disability, or a formal register. The script does not measure perplexity. Never infer a writer’s identity from style.

## Research context

The four periods below summarize developments, with approximate boundaries. The nine rules are editorial heuristics and have not been validated as a 2026 classifier.

- 2014–2018: statistical authorship research examines stylistic variation across texts and genres.
- 2019–2022: neural generation motivates tools such as GLTR to visualize token probabilities.
- 2023–2024: large language model detection research examines probability methods and bias against some second-language writers.
- 2025–2026: large-scale vocabulary studies and shared tasks explore changing usage and robustness across models and text conditions.

## Reading list

1. Gehrmann, Strobelt and Rush, 2019, [GLTR](https://aclanthology.org/P19-3019/). Token probability visualization.
2. Liang et al., 2023, [GPT detectors are biased against non-native English writers](https://arxiv.org/abs/2304.02819). Evidence of bias in the detectors and samples studied.
3. Mitchell et al., 2023, [DetectGPT](https://arxiv.org/abs/2301.11305). Probability curvature for detection.
4. Bao et al., [Fast-DetectGPT](https://arxiv.org/abs/2310.05130), published at ICLR 2024. Conditional probability curvature.
5. Kobak et al., 2025, [Delving into LLM-assisted writing in biomedical publications through excess vocabulary](https://pubmed.ncbi.nlm.nih.gov/40601754/). Population-level vocabulary changes.
6. Kestemont, 2014, [Function Words in Authorship Attribution](https://aclanthology.org/W14-0908/). Function words and stylistic attribution.
7. Wikipedia editors, [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). A changing community essay, not a peer-reviewed study.
8. [PAN 2026](https://pan.webis.de/clef26/pan26-web/generated-content-analysis.html), Voight-Kampff task. Evaluation of detection under changing conditions.
9. [SIGHUM LaTeCH-CLfL 2026 proceedings](https://aclanthology.org/2026.latechclfl-1/). Research on computational analysis of literary and other texts.
10. [A Practical Examination of AI-Generated Text Detectors for Large Language Models](https://aclanthology.org/2025.naacl-findings.271/), 2025. Evaluation on unseen settings.
11. Juzek and Ward, 2025, [Word Overuse and Alignment](https://arxiv.org/abs/2508.01930). An experiment on preference learning and lexical choices.

The requested BIRA 2025/2026 reference could not be identified reliably. Supply a title or DOI to add it. The PubMed record in item 5 is the requested longitudinal study. Research on detectors does not validate the editorial rules or the 0.35 threshold.
