# English editorial playbook

Use this guide for English prose, including informal messages, technical work,
reports, academic writing and personal essays. Do not apply English-specific
pattern checks to a different language. Preserve required authorship disclosures.

## Decide whether editing helps

A complete, readable message is already a good result. If it is clear for its
intended recipient, do not manufacture a fault, ask for unnecessary background,
or rewrite it simply to demonstrate effort. A proofread can return the exact
original. If the caller expects no changes and two local files are available,
`python3 scripts/check_revision.py draft.txt proposed.txt --exact` checks exact
bytes (including punctuation and line endings), without judging whether the
original is good. An audit can say that the text works and explain why in a sentence.

If changes are useful, prefer edits to the smallest relevant span. Before
changing a sentence, identify what the reader will gain. If the proposed edit
merely trades one vague phrase for another, leave the original or cut the filler.

## Edit for information, not a list of forbidden words

- Make the supplied action, actor, evidence or limitation easy to find. Do not
  invent a person or cause to force an active sentence.
- Remove empty scene-setting, self-announcements and conclusions that repeat
  the same information. Retain an introduction or conclusion that has a real job.
- Distinguish the observed event from interpretation. Do not replace vague praise
  with a number, example or positive claim unless the writer supplied it.
- Prefer wording that matches what the reader needs to know. Precise technical
  language is often better than a conversational synonym.
- Vary sentence and paragraph structure only when it clarifies the relationship
  between ideas. A genuine contrast, a useful three-item list, a fragment or an
  em dash can be entirely appropriate. Never remove these mechanically.
- Preserve the writer's contractions, humor, regional spellings and directness
  when they serve the audience. A requested register can justify a change, but
  a voice sample is not permission to import its events or opinions.

## Match the writing situation

| Situation | What matters most |
| --- | --- |
| Casual text or chat | Answer the immediate question, use natural wording and avoid converting a friendly note into a formal email. |
| Professional request | State the request, responsible party, any deadline and necessary context without inventing a commitment. |
| Technical documentation | Lead with the task or result; retain exact commands, identifiers, version numbers and limitations. |
| Incident update | State what occurred, what is known, what remains unknown and the next step only if supplied. |
| Personal reflection | Ask about a real action, observation or changed understanding when it is missing; do not write an invented scene. |
| Academic writing | Preserve citations, qualification, context and terminology; do not turn association into causation or remove necessary caveats. |

## Original examples (fictional)

**Overwritten status.** “It is with great enthusiasm that we announce a major
milestone in our journey: the export now includes an invoice date.”

Edited: “The export now includes an invoice date.” The long opening adds no
supported reason why the change matters.

**Already effective.** “I’m running late. Can we meet at 6:20 instead?”

Leave it as written. It is polite, clear and specific; the recipient can answer.

**Deliberate contrast.** “The test passed on the lab network, but we have not
checked the office Wi-Fi.”

Keep the contrast and the uncertainty. Polishing it into “The test passed on all
networks” would introduce a false claim.

**A real missing detail.** “I got better at repairing bikes, and it changed me.”

An audit should ask what the writer can now do or what changed in a real repair.
A rewrite should not fabricate a new anecdote to answer that question.

## Final editorial pass

Before delivering, compare the proposed text with the supplied material. Restore
any omitted condition, actor, quote, figure, attribution or uncertainty; delete
any unsupported addition. Then check whether the language and format fit the
reader. A shorter result is useful only if it preserves what matters. If tools
are available, the optional literal check and strict evidence host can provide
additional safeguards for factual content. Neither establishes external truth.
For a narrow, optional opening review, run `python3 scripts/english_review.py draft.txt --language en`. It proposes at most one edit and never writes to the draft; review the suggestion in context (especially a greeting or deliberate emphasis). Use `python3 scripts/check_revision.py original.txt proposed.txt --exact` when the user explicitly requires unchanged text. None of these checks can determine authorship.

Stop when the draft works; do not add a generic concluding sentence or a report
about the editing process unless asked.
