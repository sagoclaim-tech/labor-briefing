# 카카오 채널 발송 인계 파일 규칙 (데일리 브리핑 발행 직후 작업)

2026. 11. 29. 노무사님 지시로 정리. 카카오 채널 「청아노무법인 노동뉴스 데일리 브리핑」에 매일 보내는 메시지를 PC의 ASIDE 브라우저가 준비할 수 있도록, 그날 넣을 값을 파일로 올려 둔다. 발송 버튼은 노무사님이 직접 누른다. Claude는 카카오 채널로 발송하지 않는다.

## 1. 실제 메시지 형태 (2026. 11. 27. 발송본 기준)
- 유형: 기본 텍스트형. 전주 같은 요일 메시지를 불러와(복사해) 고쳐 쓴다. 이미지는 불러온 메시지의 것을 그대로 둔다.
- 본문: 날짜 한 줄. 형식 `YYYY년 M월 D일(요일)` 예: `2026년 11월 27일(금)`
- 버튼 1: 이름 `노동뉴스 브리핑`, 주소는 그날 브리핑 주소에 카톡 집계용 꼬리표를 붙인 것
  `https://sagoclaim-tech.github.io/labor-briefing/daily/YYYY-MM-DD.html?utm_source=kakao&utm_medium=briefing&utm_campaign=daily_briefing&utm_content=YYYY-MM-DD`
- 버튼 2: 그날 뉴스와 관련 있는 청아노무법인 홈페이지 「판례·해석」 게시글로 연결. 이름은 그 글의 핵심 내용을 8자 이내로 요약한 키워드(예: `임신기 근로시간`)
- 공유하기 버튼 노출, 발송 대상 전체 친구, 푸시 알림 보내지 않음(불러온 메시지 설정 그대로)

## 2. 버튼 2 고르는 법
- 대상: 홈페이지 `https://xn--o80bq8pj4a8ztxwcn2k.com` 의 판례·해석 게시판(bo_table=precedent, 분류: 노동판례 / 중노위 판정례 / 법제처 해석 / 행정해석 / 민원답변).
- 검색: `https://xn--o80bq8pj4a8ztxwcn2k.com/bbs/board.php?bo_table=precedent&sfl=wr_subject&sop=and&stx=<검색어>` (제목 검색), 같은 주소에 `sfl=wr_content` 를 쓰면 본문 검색. 그날 Top 3와 주요 뉴스의 쟁점어(예: 수습기간, 통상임금, 직장 내 괴롭힘, 중대재해, 부당해고, 연차휴가)로 찾는다.
- 기준: 그날 Top 3 중 하나와 쟁점이 같은 글을 1순위로 한다. 없으면 주요 뉴스와 쟁점이 같은 글, 그것도 없으면 최근 2주 안에 올라온 글 중 실무 관심이 큰 것을 고르고, 관련 글을 찾지 못했다는 사실을 보고한다.
- 고른 글은 반드시 열어 제목과 내용이 실제로 그 쟁점을 다루는지 확인한다. 주소는 `https://xn--o80bq8pj4a8ztxwcn2k.com/bbs/board.php?bo_table=precedent&wr_id=N` 형식으로 쓴다.
- 최근 5회 발송에 쓴 글과 겹치지 않게 한다(`handoff/kakao-log.txt` 참조).
- 버튼 이름(노무사님 2026. 11. 29. 지시): 띄어쓰기 포함 8자 이내. 그 글의 핵심 내용을 요약한 키워드로, 읽는 사람이 눌러 보고 싶도록 관심을 끄는 말로 쓴다.
  - 글의 결론이나 쟁점이 드러나게 쓴다. 예: `수습 연장 무효`, `임신기 근로시간`, `통상임금 재산정`, `괴롭힘 인정기준`, `해고 서면통지`
  - 분류명만 쓰지 않는다(예: `행정해석`, `판례 보기`, `관련 자료`는 쓰지 않음).
  - 글 내용과 다른 과장이나 낚시성 표현, 물음표와 느낌표, 긴 줄표, 화살표, 이모지를 쓰지 않는다.
  - 8자를 넘으면 조사와 꾸밈말을 빼서 줄인다. 대안 2개에도 같은 규칙을 적용한다.
- 후보를 1순위와 대안 2개까지 골라 보고한다.

## 3. 인계 파일
- 위치: main 브랜치 `handoff/kakao-today.txt` (공개 주소 `https://sagoclaim-tech.github.io/labor-briefing/handoff/kakao-today.txt`). 매일 덮어쓴다.
- 형식(줄마다 `이름: 값`, 순서 고정):
```
date: 2026-11-27
text: 2026년 11월 27일(금)
button1_name: 노동뉴스 브리핑
button1_url: https://sagoclaim-tech.github.io/labor-briefing/daily/2026-11-27.html?utm_source=kakao&utm_medium=briefing&utm_campaign=daily_briefing&utm_content=2026-11-27
button2_name: 임신기 근로시간
button2_url: https://xn--o80bq8pj4a8ztxwcn2k.com/bbs/board.php?bo_table=precedent&wr_id=000
post_title: [청아노무법인] 노동뉴스 데일리 브리핑
post_text: 2026.11.27(금)
post_url: https://sagoclaim-tech.github.io/labor-briefing/daily/2026-11-27.html?utm_source=kakao&utm_medium=briefing&utm_campaign=daily_briefing&utm_content=2026-11-27
```
- post_ 세 줄은 채널 「소식」 게시용 값이다(아래 4번). 반드시 맨 아래에 두고 앞의 여섯 줄 순서는 바꾸지 않는다.
- 같은 커밋에서 `handoff/kakao-log.txt` 맨 아래에 `YYYY-MM-DD | button2_name | button2_url` 한 줄을 덧붙인다(최근 30줄만 유지).
- 브리핑 공개 주소가 열리는 것을 확인한 뒤에 올린다. 노무사님이 버튼 2를 대안으로 바꾸라고 하면 파일을 고쳐 다시 올린다.
- 올린 뒤 공개 주소에서 date 줄이 오늘 날짜로 보이는지 확인한다(반영에 몇 분 걸릴 수 있음).

## 4. 채널 「소식」 게시 (노무사님 2026. 11. 29. 지시로 추가)
- 노무사님은 매일 메시지 발송 전에 채널에 「소식」 게시글을 먼저 올린다(2026. 11. 27. 기준 07:36 소식, 07:47 메시지). 네이버 블로그 글에 들어가는 카카오 링크가 이 소식 게시글 주소다. 따라서 순서는 소식 게시, 메시지 발송, 블로그 게시다.
- 소식 글 형태: 제목 `[청아노무법인] 노동뉴스 데일리 브리핑`(고정), 내용은 날짜 한 줄 `YYYY.MM.DD(요일)` 예: `2026.11.27(금)`, 그리고 그날 브리핑 주소의 링크 카드.
- 인계 파일 값: `post_title`(고정 문구), `post_text`(위 날짜 형식. 블로그 인계 파일의 kakao_post_date 와 글자 하나까지 같아야 한다), `post_url`(button1_url 과 같은 주소. 노무사님이 다른 꼬리표를 쓰라고 하시면 그에 따른다).
- 소식 등록 버튼은 노무사님이 직접 누른다. ASIDE는 작성 화면까지만 준비한다.
- 올라간 소식의 주소는 공개 목록 `https://pf.kakao.com/rocket-web/web/profiles/_xkxfgCX/posts` 에서 내용이 post_text 와 같은 글의 id 로 만든다: `https://pf.kakao.com/_xkxfgCX/contents/posts/{id}?post_only=true`
- 보고에는 소식용 날짜 문구(post_text)도 한 줄 적는다.
