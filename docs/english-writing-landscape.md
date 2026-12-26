# English writing-skill landscape (December 26, 2026)

## Search method and scope

I searched GitHub repository names and descriptions (excluding GitHub-marked
forks and archived repositories), and used public project documentation to
select comparable writing skills. At this snapshot, GitHub returned 435 results
for `humanize writing skill in:name,description`, 620 for `"ai writing" "skill"
in:name,description`, 87 for `"anti-slop" writing in:name,description` and 1,197
for `humanizer skill in:name,description`. The queries overlap, and contain
unrelated/general writing collections. These are search-result counts, not a
verified count of unique comparable projects. There is no defensible exact total.

## Twenty public projects reviewed

This is a qualitative review of project documentation, not a claimed performance
ranking. Several projects share upstream ideas; the sample is not independent.
No external skill was installed, run, or copied into Original Writer. GitHub API metadata confirmed the first 17 repositories; one is marked as a fork. The leading two in that sample, blader/humanizer and conorbronsdon/avoid-ai-writing, had 84,559 and 7,067 stars respectively at the snapshot. Stars measure popularity, not writing quality.

| Project | Relevant documented approach | Editorial lesson for Original Writer |
| --- | --- | --- |
| [blader/humanizer](https://github.com/blader/humanizer) | Pattern-based rewriting and writer samples; explicitly warns about invented details | Preserve supported details and confirm changes rather than equating smoothness with truth |
| [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | Separate audit/edit modes and writing context options | Match the requested action and audience |
| [fmschulz/stop-slop-skill](https://github.com/fmschulz/stop-slop-skill) | Reader comprehension and context-sensitive sentence editing | Repair confusing meaning before superficial patterns |
| [westonhancock/unslop](https://github.com/westonhancock/unslop) | Retains author voice and purpose above blanket rules | Keep distinctive wording when it works |
| [codxt/humanizer](https://github.com/codxt/humanizer) | Protects work commitments and technical literals; separates stronger lint violations from candidates | Use clear, narrow checks and avoid changing responsibilities |
| [msimchowitz/writing-skills](https://github.com/msimchowitz/writing-skills) | General line editing and explicit clarity guidance | Put information in a usable order |
| [adewale/anti-slop-writing](https://github.com/adewale/anti-slop-writing) | Examines the substance underneath rhetorical phrasing | Remove empty emphasis without adding an explanation not supported by the draft |
| [DaganGera/humanize](https://github.com/DaganGera/humanize) | Compares writing with genre-specific baselines | Treat metrics as context, not a target or authorship score |
| [ccf/humanize](https://github.com/ccf/humanize) | Surface inspection and context-sensitive questions | Ask a focused question only when meaning depends on it |
| [xr0zv/no-ai-slop](https://github.com/xr0zv/no-ai-slop) | Rereading pass and structural heuristics | A final review is useful; do not make sentence-length rules absolute |
| [edithatogo/authentext](https://github.com/edithatogo/authentext) | Protects citations, voice and factual content across modes | Leave text unchanged if a change would distort the meaning |
| [ryanmaule/humanize](https://github.com/ryanmaule/humanize) | Context-sensitive line editing and audit only; GitHub identifies it as a fork | Do not count a fork as an independent invention |
| [smillunchick/writing-skill](https://github.com/smillunchick/writing-skill) | Multiple draft alternatives and span edits with anti-fabrication limits | Consider alternatives without importing unsupported experiences; no license was identified in API metadata |
| [shir-danishyar/humanize](https://github.com/shir-danishyar/humanize) | Register awareness and a deterministic lint tool | Prefer review findings to mandatory stylistic bans |
| [ml-lubich/humanizer](https://github.com/ml-lubich/humanizer) | Writing sample profile and explicit preservation of facts | Keep writer-specific speech patterns only where genuine samples support them |
| [rockyandtom/humanizer-skill](https://github.com/rockyandtom/humanizer-skill) | Distinguishes several families of generic writing habits | Organize corrections around reader problems rather than word counts |
| [hannsxpeter/humanizer](https://github.com/hannsxpeter/humanizer) | Voice calibration, separate workflow stages, documented verification cases | Include good existing prose among regression fixtures |
| [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) | Specific sentence-level guidelines for filler and vague rhetoric | Learn from clarity guidance while rejecting mandatory punctuation, syntax and active-voice rules |
| [ehmo/slopkit](https://github.com/ehmo/slopkit) | Separate writing and assistant-status guidance; reports comparative test limitations | Retain honest completion claims and regression checks for false positives |
| [phuryn/work-humanizer](https://github.com/phuryn/work-humanizer) | Work-writing fidelity, author interviews and blind-comparison caveats | Use real author input; do not invent more interesting specifics |

## Changes chosen

The earlier Original Writer benchmark exposed weak natural rewrites and excessive
editing of already effective short messages. The new English guidance therefore
puts preservation and purposeful deletion first, followed by register-sensitive
editing and a brief final factual/voice check. The detailed guidance is separate
from the concise entrypoint and contains only original synthetic examples. No
word, dash, conjunction, sentence length or list structure is banned outright.

The enforced evidence workflow is retained. The project makes no claim that
these editorial techniques bypass AI detectors or establish authorship, and no
external project's reported score is treated as an independently verified result.
