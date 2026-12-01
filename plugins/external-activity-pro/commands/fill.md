---
name: fill
description: |
  작업 폴더의 대외활동 공문(요청 메일·공문 PDF 등)을 읽어, 크롬에 열려 있는
  KIMM 통합정보시스템 "대외활동신고" 창에 정보를 입력하고 공문을 첨부합니다.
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
  후보가 하나면 그대로 쓰고, 여러 개면 파일 이름과 내용으로 요청 공문을 가려냄
  (자문동의서·서약서 같은 회신 서류는 공문이 아님). 그래도 가릴 수 없을 때만 사용자에게 물음

그 뒤 `external-activity-pro` 스킬의 절차(1단계~6단계)를 그대로 따릅니다.
첫 단계는 크롬에 Claude 탭 그룹을 만들고 그 안에서 통합정보시스템 탭을 찾는 것이며,
탭이 없으면 사용자에게 그 그룹으로 탭을 끌어다 놓도록 안내합니다.
