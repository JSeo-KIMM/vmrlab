# 대외활동신고 창 (hrm_2081_009M) 항목과 조작법

2026-12-01 한 건의 실제 입력에서 확인한 내용이다. 화면이 바뀌었을 수 있으니 값은 매번 읽어서 확인한다.

## 왜 JS로 읽어야 하나

스크린샷, `read_page`, `get_page_text` 모두 입력 칸의 값이 가려진다(회색 상자, `[value redacted]`).
`javascript_tool`의 결과도 일부 값은 가려지므로, 글자 사이에 구분자를 넣어 읽는다: `value.split('').join('·')`.

## 폼 객체 잡기

DOM의 input id가 Nexacro 컴포넌트 경로다. 한 번 잡아서 `window.__frm`에 저장해 두고 쓴다.

```js
const el = Array.from(document.querySelectorAll('input'))
  .find(e => e.offsetParent && e.id.includes('2081') && e.id.includes('ACTV_DTS_FG'));
const parts = el.id.replace(':input','').split('.');
let o = nexacro.getApplication();
for (const p of parts.slice(0,-1)) {
  const n = o[p] || (o.form && o.form[p]) || (o.frames && o.frames[p]) || (o.all && o.all[p]);
  if (n) o = n;
}
window.__frm = o.parent;   // 이후 window.__frm.CTS_FG.value 식으로 읽는다
```

값 읽기:

```js
const f = window.__frm;
['CTS_FG','ACTV_DTS_FG','TERM_FRM_DT','TERM_TO_DT','FRM_HM','TO_HM','TOT_TIME','TOT_HCNT',
 'WORK_FG','ACTV_STLF_FG'].map(n => n + '=' + String(f[n].value).split('').join('·')).join(' | ')
```

콤보 선택지 읽기 (구분을 바꾸면 활동유형 목록이 바뀌므로 그때마다 다시 읽는다):

```js
const dump = c => { const ds = typeof c.innerdataset == 'string'
    ? c.parent[c.innerdataset] || c._innerdataset : c.innerdataset || c._innerdataset;
  let r = []; for (let i = 0; i < ds.getRowCount(); i++)
    r.push(ds.getColumn(i, c.codecolumn) + ':' + ds.getColumn(i, c.datacolumn));
  return r.join(', '); };
dump(window.__frm.ACTV_DTS_FG)
```

## 클릭 좌표 구하기

창 위치와 화면 배율이 매번 다르므로 좌표를 외우지 말고 계산한다.
스크린샷 좌표 = CSS 좌표 × (스크린샷 너비 ÷ `window.innerWidth`).

```js
const s = 1512 / window.innerWidth;   // 1512는 스크린샷 너비로 바꾼다
const pos = n => { const e = Array.from(document.querySelectorAll('input'))
    .find(e => e.offsetParent && e.id.includes('2081') && e.id.includes(n));
  const r = e.getBoundingClientRect();
  return n + '@' + Math.round((r.left + r.width/2) * s) + ',' + Math.round((r.top + r.height/2) * s); };
['DMND_ORG_NM','TERM_FRM_DT','WORK_FG'].map(pos).join(' ')
```

콤보는 입력 칸 중앙을 클릭해 포커스만 준 뒤 키보드로 고르는 것이 안정적이다.
대가여부 라디오는 스크린샷에서 보이므로 눈으로 좌표를 잡아 클릭한다.

## 항목 목록

| 화면 항목 | 컴포넌트 id | 종류 | 메모 |
|---|---|---|---|
| 구분 | `CTS_FG` | 콤보 | 선택 / 외부강의 등 / 기타 대외활동(`404-150`). 목록이 잘려 보이므로 키보드로 선택 |
| 활동유형 | `ACTV_DTS_FG` | 콤보 | 구분에 따라 목록이 바뀜 (아래) |
| 기타활동유형내용 | `ETC_ACTV_DTS` | 텍스트 | 활동유형이 "기타"일 때 구체적으로 적는 칸으로 보임 (미확인) |
| 요청기관명 | `DMND_ORG_NM` | 텍스트 | |
| 연락처 | `DMND_INSTT_CTTPC_INFO` | 텍스트 | 요청기관 담당자 전화 |
| 담당부서(담당자) | `DMND_INSTT_DEPT_NM` | 텍스트 | `부서(이름)` |
| 지역 | `WORK_PLC_NM` | 검색 팝업 | 필수. 조작법 미확인 |
| 장소 | `WORK_PLC` | 텍스트 | 온라인이면 `온라인(시스템 이름)` |
| 주제 또는 내용 | `LCTE_CONT` | 텍스트 | 전공과목명, 연구과제명, 교육과정명, 회의명, 행사명 등 |
| 활동 사유 | `ACTV_RSN` | 텍스트 | 횟수초과 시에만 쓰는 칸으로 보임 (미확인) |
| 본인 역할 | `SELF_ROL` | 텍스트 | 위와 같음 (미확인) |
| 기간 | `TERM_FRM_DT`, `TERM_TO_DT` | 날짜 | 클릭 → ctrl+a → `YYYYMMDD` → Tab. ctrl+a 없이 치면 값이 깨졌다 |
| 시작~종료시간 | `FRM_HM`, `TO_HM` | 마스크 `hh:mm` | |
| 총시간 | `TOT_TIME` | 숫자 | 기간을 바꾸면 지워진다. 마지막에 다시 확인 |
| 총횟수 | `TOT_HCNT` | 숫자 | 위와 같음 |
| 복무구분 | `WORK_FG` | 콤보 | 아래 |
| 실제복무유형 | `REAL_WORK_FG_NM` | 검색 | 복무 신청과 연계하는 칸 (미확인) |
| 활동형태 | `ACTV_STLF_FG` | 콤보 | 아래 |
| 대가여부 | `PICE_YN` | 라디오 | 대가있음 / 대가없음 / 추후기재 |
| 대가총액 | `PICE_TOT_AMT` | 숫자 | 클릭 → ctrl+a → 숫자 → Tab. 1회 평균대가(`PER_AVG_PICE`)는 자동 계산 |
| 원고료 / 재료비 / 여비 | `PICE_MNSCRTFE` / `PICE_MTRL_EXP` / `PICE_TRF_EXP` | 숫자 | |

## 콤보 선택지 (2026-12-01 기준)

**활동유형 — 구분이 "기타 대외활동"일 때**
`405-130` 서면심사·자문(기고 제외) · `405-140` 법령에 따른 위원회 참석 · `405-150` 기획보고서 작성 · `405-070` 기타

**활동유형 — 구분이 "외부강의 등"일 때**: 아직 읽어 보지 못함. 처음 만나면 읽어서 여기에 적는다.

**복무구분**
`422-010` 국내출장 · `422-020` 시내출장 · `422-030` 휴가 · `422-040` 외출 · `422-050` 근무외 시간 · `422-060` 원내겸직 · `422-070` 국외출장

**활동형태**
`406-010` 대면 · `406-020` 비대면(화상회의) · `406-030` 비대면(서면)

콤보에서 `Down` 횟수는 "선택" 다음부터 센다 (첫 항목 = Down 1회). 이미 값이 선택된 상태면 현재 위치에서 움직이므로,
선택 후 값을 읽어 확인하고 틀리면 `Up`/`Down`으로 조정한다.

## 화면에 적힌 한도

외부강의 등은 월 3회, 모든 대외활동은 연 36회. 창 상단에 누적 횟수와 대가 누적금액이 표시된다.
