# Initial local pilot: eight synthetic writing cases

**Scope:** assistant rubric review, not independent human review. Eight
paired tasks compared a generic writing assistant with the previous Original
Writer skill and its references. Both variants used the same local
`dolphin-mistral:latest` model (digest prefix `5dc8c5a2be65`), Ollama 0.40.25,
temperature 0.1, seed 42, context 12288, and output limit 384. All 16 actual
responses were saved. The reviewer graded blinded A/B outputs before revealing
which was which, using four 0–4 rubric dimensions.

| Result | Generic baseline | Previous skill |
| --- | ---: | ---: |
| Average rubric score (out of 4) | 0.875 | 1.906 |
| Critical errors (of 8) | 4 | 4 |
| Truncations (of 8) | 2 | 2 |

The skill improved seven pairs and tied one, but did not reduce the number of
critical errors. Observed weaknesses included unsupported guarantees,
inaccurate test counts, invented source titles, rewriting despite an audit-only
request, and needless edits of good short text. These are reasons to improve
and test the instructions, not proof of broad effectiveness. This small pilot
cannot establish results for other models, languages, or actual integrations.
