---
name: fill
description: |
  작업 폴더의 대외활동 공문(요청 메일·공문 PDF 등)을 읽어, 크롬에 열려 있는
  KIMM 통합정보시스템 "대외활동신고" 창에 정보를 입력합니다.
  저장·결재올림은 누르지 않습니다.

  사용법:
    /external-activity-pro:fill
    /external-activity-pro:fill <공문_파일경로>

  예시:
    /external-activity-pro:fill
    /external-activity-pro:fill ./평가위원_요청메일.pdf
---

`$ARGUMENTS`에서 공문 파일 경로를 파싱합니다.

- 경로가 있으면 그 파일을 공문으로 사용
- 경로가 없으면 현재 작업 폴더에서 공문 후보(`.pdf`, `.hwp`, `.hwpx`, `.docx`, `.eml`, `.msg`, 이미지)를 찾음.
  후보가 하나면 그대로 쓰고, 여러 개면 어느 파일이 요청 공문인지 사용자에게 물음

그 뒤 `external-activity-pro` 스킬의 절차(1단계~6단계)를 그대로 따릅니다.
