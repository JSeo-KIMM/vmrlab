---
name: write
description: |
  논문 초안(.md)을 작성 규칙에 따라 함께 쓰고 고칩니다. 규칙을 읽어 들인 뒤 요청한 부분을 고치거나,
  요청이 없으면 초안을 파악하고 대화를 준비합니다.

  사용법:
    /research-paper-write-pro:write <초안 경로> [요청]

  예시:
    /research-paper-write-pro:write ./paper_draft.md
    /research-paper-write-pro:write ./paper_draft.md 초록을 다시 써줘
---

`$ARGUMENTS`에서 초안 파일 경로와 그 뒤의 요청을 읽습니다.

- 파일 경로가 없으면 사용자에게 초안 경로를 묻습니다.
- `research-paper-write-pro` 스킬을 읽고, 이후의 모든 수정에 그 규칙을 따릅니다.
- 초안을 처음부터 끝까지 읽습니다.
- 요청이 있으면 그 범위만 고칩니다. 고치기 전에 백업을 만들고, 본문에 넣은 문장을 답변에 그대로 보여 줍니다.
- 요청이 없으면 초안의 구성(장·절, 그림·표·참고문헌의 수)을 짧게 요약하고 어느 부분부터 고칠지 묻습니다.
