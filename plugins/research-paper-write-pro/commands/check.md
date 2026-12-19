---
name: check
description: |
  논문 초안(.md)을 고치지 않고 검토만 합니다. 그림·표·참고문헌 번호 순서를 스크립트로 검사하고,
  앞뒤 모순, 수치, 중복, 독자가 모를 말, 표기를 점검하여 번호 목록으로 보고합니다.

  사용법:
    /research-paper-write-pro:check <초안 경로>

  예시:
    /research-paper-write-pro:check ./paper_draft.md
---

`$ARGUMENTS`에서 초안 파일 경로를 읽습니다. 경로가 없으면 사용자에게 묻습니다.

1. `research-paper-write-pro` 스킬을 읽습니다.
2. 스킬 폴더의 `scripts/check_numbering.py <초안 경로>`를 실행합니다(Windows에서는 `PYTHONIOENCODING=utf-8`).
3. 초안을 처음부터 끝까지 읽고 스킬의 "5. 전체 검토" 항목을 점검합니다.
4. 본문은 고치지 않습니다. 결과를 번호 목록으로 보고하고, 항목마다 문제, 해당 문장, 고칠 방법을 적습니다.
5. 어느 항목부터 고칠지 사용자에게 묻습니다.
