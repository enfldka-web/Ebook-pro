# S1 E1 컷별 제작안 (극장판 3D 애니메이션 스타일, 미생성)

참고 톤: 사용자가 보낸 릴스의 커버 이미지(부드러운 3D 인물, 실제 같은 옷감, 젖은 바닥, 차가운 밤 + 따뜻한 등).
인물·의상·장면은 새로 만든다. 특정 제작사 이름이나 참고 릴스의 인물은 프롬프트에 쓰지 않는다.

## 공통 스타일 (모든 프롬프트 앞에 붙임)
Original stylized 3D animated feature film look, expressive rounded character design, soft subsurface skin, detailed fabric and hair, cinematic low-key lighting, cool blue night with one warm practical light, shallow depth of field, vertical 9:16, no text, no logos.

## 캐릭터 시트 (먼저 만들고 모든 컷의 기준 이미지로 사용)
- YOU: mid-20s, messy curly dark-brown hair, freckles, large tired hazel eyes, thick eyebrows, oversized moss-green knit sweater, grey sweatpants. Front, side, 3/4 view and four expressions: calm, suspicious, shocked, tempted.
- THE MAN: exactly the same face as YOU, dark baseball cap low over the eyes, red varsity jacket with white sleeves and a blank white chest patch, dark jeans, white sneakers.
- 소품: 낡은 갈색 가죽 트렁크 / 복도: 초록 벽, 무늬 카펫, 붉은 비상등

## 컷 (현재 녹음과 자막 길이에 맞춤)
| # | 시간 | 대사 | 화면 | 움직임 |
|---|---|---|---|---|
| 1 | 0.0-2.6 | $84,000 just landed | 침대에 앉은 YOU의 얼굴을 휴대폰 빛이 비춤 | 눈이 커지며 휴대폰을 가까이 당김 |
| 2 | 2.6-3.6 | It isn't yours | 어깨 너머 휴대폰 (화면은 빈 상태로 생성, 금액은 편집에서 합성) | 천천히 전진 |
| 3 | 3.6-5.4 | For your silence | 휴대폰 근접 (메모는 합성) | 엄지가 멈칫함 |
| 4 | 5.4-6.8 | You haven't seen anything | YOU 얼굴 근접 | 눈동자가 좌우로 움직이고 침을 삼킴 |
| 5 | 6.8-16.1 | Pennsylvania couple | 은행 창구에 돈다발이 쌓였다가 회수됨. 부부는 뒷모습만 | 두 컷으로 나눔, 규칙 카드는 합성 |
| 6 | 16.1-18.8 | Then, a text | 어두운 방에서 휴대폰이 진동하고 YOU가 움찔함 | 문자는 합성 |
| 7 | 18.8-23.8 | Tuesday, 3:12 A.M. | 빈 복도, 깜빡이는 등 | 도어벨 광각, 고정 화면 |
| 8 | 23.8-27.7 | A man drags a trunk | THE MAN이 앞집에서 트렁크를 끌고 나옴 | 무게가 느껴지는 뒷걸음 |
| 9 | 27.7-29.9 | He looks right at your door | THE MAN이 멈춰 고개를 돌림 | 모자 그림자 아래 눈이 드러남 |
| 10 | 29.9-31.4 | Your jacket | 빨간 재킷 가슴 근접 (51은 합성) | 빠른 전진 |
| 11 | 31.4-34.7 | The hook is empty | 현관의 빈 옷걸이, 문틈 아래 발 그림자 | YOU의 손이 빈 고리를 만짐 |
| 12 | 34.7-36.4 | Someone is outside | 문을 등지고 얼어붙은 YOU | 문고리가 천천히 돌아감 |
| 13 | 36.4-41.4 | Report / Stay silent | YOU와 THE MAN의 얼굴 대비, 이어서 돈다발을 보는 YOU | 두 컷 |
| 14 | 41.4-45.1 | Comment... | 문 앞에 선 YOU의 뒷모습 | 선택지는 합성 |

## 제작 순서
1. 캐릭터 시트 2종 → 사용자 확인
2. 컷별 시작 이미지 → 얼굴·의상 일관성 검수
3. 이미지→영상 변환 (720p 시험 후 확정 컷만 고해상도)
4. 글자·규칙 카드·선택지 합성, 기존 음성과 효과음 결합
5. 손가락·얼굴 변형, 글자 깨짐, 안전 영역 검수

16컷 안팎이 필요하다. Kling 3.0 720p가 5초에 약 7크레딧이라는 외부 추정으로는 한 번에 약 112크레딧, 재생성을 포함해 약 200~250크레딧을 예상한다. 실제 차감은 생성 화면에서 확인한다.

## 결정 변경: Google Flow 무료로 제작 (2026-12-28)
- 유료 도구 대신 Google Flow 무료 계정을 쓴다. 하루 50크레딧, Veo 3.1 Lite 1개 10크레딧(4·6·8초, 720p).
- 위 14컷을 영상 12개로 줄였다. 프롬프트는 flow-kit.html. 재생성 없이 3일.
- Gemini API 무료 등급은 이미지·영상 생성을 지원하지 않으므로 Flow 화면에서 직접 만든다.
- 한국 무료 계정 영상에는 보이는 워터마크가 자동으로 들어간다. 지우거나 가리지 않는다.
- 출처: https://support.google.com/flow/answer/16526234 , https://support.google.com/flow/answer/16353333
