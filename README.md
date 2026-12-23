# 기계 채용 보드

기계공학·메카트로닉스 신입과 채용연계형 인턴 공고를 모아 보는 보드입니다. 로그인 없이 열리고, 휴대폰 홈 화면에 앱처럼 설치할 수 있습니다.

- 공고 데이터(`data.json`)는 매일 오후 5시쯤 자동 수집 뒤 갱신됩니다.
- "🔔 알림 받기"를 누르면 매일 수집 뒤 새 공고 요약 알림을 받습니다 (안드로이드·PC 크롬, 아이폰은 홈 화면에 설치한 앱에서 iOS 16.4 이상).
- 설치: 안드로이드·PC 크롬은 화면의 "앱 설치" 버튼, 아이폰은 Safari 공유 버튼 → "홈 화면에 추가".
- ★관심 공고와 필터는 각자의 브라우저에만 저장됩니다.

## 파일

- `index.html` 화면 · `sw.js` 오프라인 저장 · `manifest.webmanifest`, `icon-*.png` 설치용
- `push/onesignal/OneSignalSDKWorker.js` 알림(OneSignal 웹 푸시) 수신용
- `data.json` 공고 데이터
- `tools/site_export.py` 수집 결과를 `data.json`으로 바꾸는 스크립트
