# research-paper-write-pro

공학 논문 초안을 저자와 대화하며 함께 쓰고 고칠 때 따르는 작성 규칙 플러그인.
여러 번의 논문 작업에서 저자가 지적한 내용을 모은 것이며, 특정 논문의 주제와는 무관하다.

## 담긴 내용

- 작업 방식: 같은 파일을 저자와 동시에 고칠 때의 규칙, 답하는 규칙
- 문장: 짧게, 저자만 아는 말 금지, 모호한 지시어 금지, 약어 표기
- 절별 규칙: 제목, 초록, 서론, 방법, 실험, 고찰, 결론
- 그림, 표, 인용: 인용 형식, 번호 순서, 표의 길이, 패널 배치
- 전체 검토 절차와 번호 검사 스크립트(`scripts/check_numbering.py`)

## 사용법

```
/research-paper-write-pro:write ./paper_draft.md 초록을 다시 써줘
/research-paper-write-pro:check ./paper_draft.md
```

명령 없이 "이 단락 다듬어줘", "그림·표 번호 맞춰줘", "전체 다시 검토해줘"처럼 요청해도 스킬이 적용된다.

## 관련 플러그인

- 논문 심사, 심사 의견 반영, PDF 변환, 양식 변환은 `research-paper-pro`를 쓴다.

## 규칙을 더할 때

`skills/research-paper-write-pro/SKILL.md`에 한 줄로 더한다. 규칙이 나온 저자의 말을 괄호 안에 함께 적어 두면 나중에 그 규칙을 왜 두었는지 알 수 있다.
