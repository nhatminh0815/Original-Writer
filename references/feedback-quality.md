# Feedback that helps the writer revise

This is a shared editorial protocol, not an authorship classifier. Use it in the language and genre requested by the writer; examples below are invented.

## Establish the writing goal

Identify the intended audience, purpose, genre and requested scope from the draft and the user's instructions. If missing, state a reasonable assumption and proceed. Ask only if the answer would materially change the feedback. Evaluate what the writing needs to accomplish, not how many patterns the analyzer reports.

## Prioritize problems by reader impact

- **Fix first**: a misleading claim, unclear central point, contradictory evidence, missing information required for the task, or a serious comprehension problem. Separate factual verification from style. A reported metric can never establish a factual error on its own.
- **Improve next**: a concrete weakness that makes the draft less convincing, specific, coherent or useful for its intended reader.
- **Optional**: a stylistic alternative that depends on taste, register or available space. Say why the original might be better.
- **Keep**: an effective existing choice, including an appropriate convention, repetition or simple sentence.

Assess each candidate independently. Severity measures its impact on the writing; confidence measures how clear the evidence is. Neither is the probability of AI authorship. One consequential issue can merit attention even when structural pattern density is low. Several harmless patterns do not make a draft weak.

## Make the feedback actionable

For each material finding, use the shortest suitable form (a table only when useful) and provide:
1. An exact, short quote (or a precise location when an omission cannot be quoted).
2. The observable problem and its effect on the intended reader, rather than a label alone.
3. Whether the wording may be intentional or appropriate for the genre.
4. A priority and a concrete revision action. If useful and the user allows suggested wording, show a concise alternative using only information already supplied; do not supply a rewritten passage for an audit-only or advice-only request. If a detail is missing, ask one focused question instead of supplying a fictional detail.

Lead with the most important one to three changes. Group repeated instances; do not inventory every minor phrase unless the user asks for an exhaustive audit. Show at least one specific strength when supported, identifying what to retain. If the draft already works, say so and avoid manufacturing edits. Audit mode remains read-only. When the writer says no rewrite, give actions or questions without drafting replacement text.

Keep the overall signal-density label separate from the assessment of writing quality. When the evidence is too limited for a pattern judgment, say "insufficient evidence" rather than assign a rating. If the user requests numerical writing scores, use explicit anchors for their requested criteria and show the textual evidence and limitations. Do not invent a detector score, authorship score, or external review result.

## Adapt to the genre

- **Personal narrative or application essay:** look for a clear experience, the author's concrete actions, and a meaningful reflection. An opening should establish a real tension or question, not simply seek attention. Ask for the writer's recollection instead of inventing details. Honor any applicable submission or authorship rules; offer feedback or questions when writing on the person's behalf is not permitted.
- **Technical documentation:** check whether a reader can act correctly, find prerequisites, understand conditions and distinguish tested from untested behavior. Literal repeated terms, commands and exact error messages are often strengths.
- **Research or argumentative writing:** check whether reasons support the claim, qualifications and attribution remain accurate, and the conclusion follows from evidence. A plain or conventional structure may be appropriate.
- **Professional or everyday message:** lead with the recipient's action or decision, keep necessary context, and match the relationship and purpose. A short effective message does not need extra personality.

## Review a rewrite before returning it

Compare the revision with the original, not just the metric output. Check non-negotiable facts, numbers, dates, quotations, links, citations, technical identifiers, negation, scope and uncertainty. Check that the selected changes solve the stated problem without removing a protected strength. Retain the original when an edit offers no benefit. Use voice samples for writing habits, not for facts or personal events. Ask for samples only if a close voice match is essential; otherwise use the requested style and disclose the limitation.

Explain the main changes in a few words and note any claims still awaiting verification. Do not promise a detection outcome or treat a lower metric as proof of better writing.

## Examples of useful feedback

| Draft context | Weak feedback | More useful feedback |
|---|---|---|
| A project report says "It worked" after describing two tests. | "Too generic." | **Fix first:** specify what passed and what was not tested. If the test outcomes are absent, ask for them; do not claim a successful deployment. |
| An essay says "This changed me forever" without explaining what changed. | "Make it more emotional." | **Improve next:** name a change in behavior or belief that the writer actually remembers. Ask: What did you do differently the next time? Keep the original incident. |
| A manual repeatedly says "access token" in exact instructions. | "Vary your vocabulary." | **Keep:** repeated terminology helps the reader distinguish the token from other credentials. Use the same term consistently. |
| A brief email says "Can we move the meeting to Tuesday at 10?" | "Add a creative hook." | **Keep:** the request and proposed time are already clear. Add only a time zone if needed. |
