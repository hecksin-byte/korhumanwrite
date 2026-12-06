# korhumanwrite

다 쓴 한국어 글(보고서, 논문, 기말 과제, 이메일)에서 AI가 쓴 것처럼 읽히는 버릇을 찾아 고치는 Claude Code 스킬입니다. 고칠 문장을 표로 먼저 보여 주고, 승인한 것만 고칩니다.

A Claude Code skill that checks finished Korean prose for AI-style tells, shows each hit with a proposed fix, and edits only what you approve.

## 무엇이 다른가

- **근거를 밝힌 규칙.** 패턴마다 출처와 근거의 강도(강·중·약)를 적었습니다. 한국어 실증 연구(KatFishNet, LREAD, KCI 초록 39.8만 편 분석 등)와 공개 목록을 원문과 대조해 정리했습니다. 규칙 문서는 `skills/korhumanwrite/references/`에 있습니다.
- **장르별 적용.** 학술 논문, 정책·용역 보고서, 이메일·공문, 대화 답변, 에세이마다 그대로 둘 것과 볼 것을 나눕니다. 예를 들어 학술 초록에서 크게 늘어난 "시사하다", "구조적", "규명하다"를 따로 봅니다.
- **전문용어는 건드리지 않습니다.** 교재나 분야 사전에 정의가 있는 말은 고칠 대상이 아닙니다.
- **승인 후 수정.** 위치, 원문, 문제, 고칠 문장, 근거 강도를 표로 보여 주고, 승인한 줄만 고칩니다. 원본은 먼저 백업합니다. 고친 뒤에는 숫자·연도·인용의 개수를 대조하고 다시 점검합니다.
- **사람 글 기준선.** 점검 도구를 KatFish 데이터에 돌려, 사람 글과 LLM 글의 항목별 빈도를 쟀습니다(`eval/`).

## 설치

`skills/korhumanwrite` 폴더를 `~/.claude/skills/`에 복사합니다. 새 세션부터 쓸 수 있습니다.

```bash
cp -r skills/korhumanwrite ~/.claude/skills/
```

Python 3.8 이상이 필요합니다(표준 라이브러리만 씀).

## 사용법

```
/korhumanwrite 보고서.md 보고서
/korhumanwrite thesis.tex 논문
```

- `.md`, `.txt`, `.tex`는 승인한 줄을 직접 고칩니다.
- `.hwp`, `.hwpx`, `.docx`는 서식을 지키려고 고치지 않습니다. 바꿀 문장 목록을 드립니다.
- 점검 도구만 따로 쓸 수도 있습니다: `python -I skills/korhumanwrite/tools/scan_ko.py 글.txt`

## 측정 결과 요약

`scan_ko.py`를 KatFish 데이터(논술문 사람 181편·LLM 590편, 논문 초록 사람 100편·LLM 278편)에 돌렸습니다. 숫자는 한글 1만 자당 적중 수입니다.

| 항목 | 논술문 사람 | 논술문 LLM | 초록 사람 | 초록 LLM |
|---|---|---|---|---|
| 상투 마무리("결론적으로" 등) | 0.2 | 9.7 | 0.4 | 5.0 |
| 빈 수식어("다양한", "효과적으로") | 1.5 | 16.3 | 11.4 | 20.5 |
| "단순한 A가 아니라 B" | 0.5 | 3.9 | 0.0 | 0.1 |
| 쉼표(연결어미·접속부사 뒤) | 23.3 | 95.4 | 35.3 | 85.4 |
| 문두 접속어 | 8.1 | 35.7 | 11.4 | 12.0 |
| 한 문단 문두 접속어 4회 이상 | 0.0 | 3.4 | 0.0 | 0.0 |

전체 표와 해석은 `eval/README.md`에 있습니다.

## 한계

- 이것은 문체 점검 도구입니다. **어떤 글을 AI가 썼는지 판정하는 데 쓰지 마십시오.** 여기 있는 버릇은 사람도 씁니다. 쉼표, 문두 접속어, 번역투는 사람 논술문의 27~43%에서도 걸렸습니다.
- 정규식은 후보만 뽑습니다. 판정은 스킬이 문맥을 읽고 합니다.
- 측정 데이터는 2024년 모델(GPT-4o, Solar, Qwen2, Llama3.1)의 논술문과 초록입니다. Claude나 최신 모델, 사람이 고친 혼합 글, 정책 보고서와 논문 본문은 측정하지 않았습니다.
- 학술 초록에서는 판별력이 약합니다. 장르 관례상 사람 글에도 쉼표와 번역투가 많습니다.

## 출처와 감사

- 패턴 분류와 오탐 처리 방식은 [epoko77-ai/im-not-ai](https://github.com/epoko77-ai/im-not-ai)(MIT)를 많이 참고했습니다. 코드는 가져오지 않았고, 규칙은 새로 썼습니다.
- 측정에는 [KatFish 데이터](https://github.com/Shinwoo-Park/katfishnet)(Park et al., ACL 2025)를 썼습니다. 데이터는 이 저장소에 넣지 않았습니다.
- 그 밖의 연구, 도구, 기사는 `skills/korhumanwrite/references/ko-ai-tells.md` 9절에 있습니다.

## 라이선스

MIT. `LICENSE`를 보십시오.
