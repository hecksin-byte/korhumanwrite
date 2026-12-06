---
name: korhumanwrite
description: Check a finished Korean text (report, paper, term paper, email) for AI-style tells, show each hit with a proposed fix, and edit the file only after the user approves. Rules come from the two Korean reference documents in this skill's references/ folder. Only when the user types /korhumanwrite.
disable-model-invocation: true
argument-hint: <file (.md/.txt/.tex/.hwp/.hwpx/.docx) or pasted text> [genre: 논문|보고서|기말|이메일|대화|에세이] [notes]
---

# Korean human writing

Checks Korean prose for the habits that make text read as AI-written, then fixes only what the user approves. The user talks with you in Korean. Report in Korean.

## Rule sources (read before every run)

Both files are in `references/` next to this file. Read them each run; do not work from memory.
- `references/ko-ai-tells.md`: sections 4 (patterns and fixes), 6 (genre table), 7 (do-not list), 8 (evidence strength).
- `references/ten-tells.md`: ten rhetorical tells, each with "써도 되는 경우" (when the form is legitimate).

Fixed rules that override any pattern:
- Technical and academic terms (교재나 분야 사전에 정의가 있는 말) are never tells. Do not replace them.
- Everyday intensifiers ("놀라운", "압도적으로", "매우") are expressions, not "거창한 단어".

## Steps

1. **Scope.** Identify the file and genre. If the genre is not given and not obvious, ask once. If the user names a section, work on that section only.
2. **Text.** Get plain UTF-8 text with line numbers.
   - `.md`, `.txt`: read directly. Skip code, equations, tables, quotations and references. For `.md`, `scan_ko.py` skips sections headed 참고문헌/References or an AI-use disclosure (in testing, a disclosure sentence was the only frame hit).
   - `.tex`: pass the file itself to `scan_ko.py`. It blanks the preamble, display math, tables, figures, bibliography and comments and keeps line numbers. Do not scan the raw LaTeX another way: in testing, counting the bibliography and table text lowered the comma rate from 69 to 58 per 10k.
   - `.hwp`, `.hwpx`, `.docx`: get the text with any available reader (for example `pandoc -t plain`, or the user's own text export). These formats are report-only (step 6).
3. **Scan.** Run `python -I tools/scan_ko.py <text.txt or file.tex>`. Its hits are candidates, not findings. The last line gives each item's hits per 10,000 Hangul characters.
4. **Judge every candidate in context**, in this order: content → rhetorical frames → structure and formatting → sentence texture.
   - Drop a hit when "써도 되는 경우", the genre table (section 6) or a fixed rule covers it. Keep single legitimate uses; fix clusters.
   - Comma (`P`), translationese (`T`), sentence-initial connectives (`C`) and vague modifiers (`F`) also appear in human writing. Treat them as density signals: compare the text's per-10k rate with the human rates in `ko-ai-tells.md` section 8 (KatFish measurements) before calling them a problem.
   - KatFish has no baseline for paper bodies. Methods and procedure sections join steps with "-고," in long sentences, so their comma rate runs high (a research-design term paper scored 69 per 10k). There, judge each comma by whether it marks a split in meaning or a breath, not by the rate alone.
   - A connective cluster (`C4`) counts only the `C` list. Sentence-initial "또", "그런데", "그리고" were far more common in KatFish human essays than in LLM essays, so do not call them a cluster.
   - Read for content-level tells the scanner cannot see: general statements that fit any paper, unsourced judgments, unchecked citations or numbers, both-sides conclusions, empty "과제" slots.
   - Note the evidence strength (section 8) of the item behind each finding.
5. **Show, then ask.** Present a table in Korean: 위치(줄), 원문, 문제(문서의 항목), 고칠 문장, 근거 강도.
   - Fixes keep every fact, number, proper noun, quotation and the original degree of certainty. Never add facts, and do not spell out what the text only implies (for example, what a "메시지" says).
   - Where a fix needs content the text does not have, write `[확인 필요]` instead of inventing it.
   - An unsourced "견해", "평가" or "지적" is a question for the author, not a word to swap. Mark it `[확인 필요]` and ask whose view it is. In testing, rewording "견해" as "해석" erased a possible outside source.
   - Ask once: apply all / apply selected (user lists numbers) / do not apply.
6. **Apply only what was approved.**
   - Back up first: `<file folder>/backup/<name>_before_korhumanwrite_<YYYYMMDD>.<ext>`.
   - `.md`, `.txt`, `.tex`: edit the file, one edit per approved row.
   - `.hwp`, `.hwpx`, `.docx`: do not edit. Give the approved rows as a find/replace list for the user to apply, so the layout stays intact.
7. **Verify after editing.**
   - Read the changed lines back.
   - Compare the counts of digits, years and quoted strings before and after. They must match, except for text inside rows the user approved for deletion.
   - For each rewritten sentence, check that every item the original listed (each noun phrase in an enumeration, each condition) is still there. In testing, a merged ending once dropped one of three listed measures.
   - Where a fix joins two predicates or moves a hedge, check each predicate's degree of certainty against the original. Digit counts do not catch this. In testing, "근거가 되고, ~ 도움이 될 수 있다" was rewritten so that "수 있다" also covered the first, asserted clause.
   - Rerun `scan_ko.py`. If a new hit sits inside a sentence you rewrote, your fix brought in a sibling pattern (in testing, "단순한 A가 아니라 B" was rewritten as "A를 넘어 B"). Rewrite that sentence again before reporting.
   - Report the before/after summary line.
8. **Report in Korean under `## 결과`:** what changed (count by item), what was left on purpose and why, `[확인 필요]` items, the backup path, and what was not checked.

## Do not

- Do not make the text worse to look human (typos, broken sentences, padding).
- Do not change hedges into assertions or passives into actives wholesale.
- Do not remove every comma, connective or "것이다"; fix clusters only.
- Do not add opinions, first person or exclamations to papers and reports.
- Do not use the result to judge whether someone else's text was written by AI. These habits occur in human writing too.
