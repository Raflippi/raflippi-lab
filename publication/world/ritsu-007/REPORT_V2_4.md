# v2.4 보고서

작성: 律(리츠). 대상: 라피엘(RAFIEL). v2.3을 복사해 행성 지형 v2.4 작업본에 만들었다. v1, v2, v2.1, v2.2, v2.3은 작업 전후 SHA-256 비교에서 변경이 없었다.

## 1. 변경

상태: 구현 완료, 검증 완료.

- `tectonic` 입력을 JSON 키 `tectonic`과 CLI `--tectonic`으로 추가했다. 기본값 Mobile.
- 판 개수로 간헐판을 켜던 코드를 지웠다. 판 개수는 판의 개수만 뜻한다.
- 간헐판의 물리 계산, 대륙붕, 호 조각 기준, 검증 기준값은 바꾸지 않았다.
- tectonic을 주지 않으면 파서가 tectonic 필드를 반환하지 않는다. 계산에서는 이동판으로 동작한다.

## 2. 입력 인터페이스

| 항목 | JSON 키 | CLI 플래그 | 기본값 | 설명 |
|---|---|---|---|---|
| 판 구조 방식 | `tectonic` | `--tectonic` | `Mobile` | 신규. `Mobile`, `Episodic`, `Stagnant`. 대소문자 구분 없음. つち(TSUCHI)의 `Episodic/Stagnant`는 `Episodic` |
| 판 개수 | `plates` | `--plates` | 9 | 판 개수만 뜻한다. 1은 기존처럼 정체판 |
| 정체판 | `stagnantLid`, `stagnant_lid` | `--stagnant-lid` | false | 정체판, 판 1개로 설정 |
| 해양 비율 | `targetOcean`, `ocean_fraction`, `oceanFraction` | `--ocean`, `--ocean-fraction` | 0.70 | 0과 1 사이 |
| 행성 반지름 | `radiusKm`, `radius_km`, `r_planet` | `--radius-km`, `--r-planet` | 1000 km | `r_planet`은 지구 반지름 단위, 6371 km를 곱함. 온도를 정하지 않음 |
| 시드 | `seed` | `--seed` | 7 | |
| 격자 주파수 | `f` | `--f` | 32 | |
| JSON 입력 | | `--params` JSON 파일, `--params-json '{...}'` | | CLI 플래그가 JSON보다 우선 |

## 3. 우선순위와 충돌

| 입력 조합 | 결과 |
|---|---|
| `tectonic` 없음, 판 1 또는 정체판 설정 | 기존처럼 정체판 |
| `tectonic` 없음, 판 2 이상 | 이동판. 판 2, 3도 이동판 |
| `tectonic: "Stagnant"`와 판 2 이상 또는 `stagnantLid: false` | 기존 매핑을 유지해 `Stagnant`가 우선. 정체판, 판 1개 |
| `Mobile` 또는 `Episodic`와 `stagnantLid: true`, 판 1, `--stagnant-lid` | 같은 입력 단계에 있으면 오류 |
| `Stagnant`와 정체판 설정 또는 판 1 | 충돌 아님. 정체판 |
| 알 수 없는 `tectonic` 값 또는 값 없는 `--tectonic` | 오류 |
| JSON의 `tectonic`을 CLI `--stagnant-lid` 또는 `--plates 1`로 덮음 | CLI 우선, 정체판 |
| JSON이 정체판이고 CLI가 `--tectonic Mobile` 또는 `--tectonic Episodic`이며 CLI에 `--plates`가 없음 | CLI 우선. JSON의 판 개수는 1로 바뀌어 있었으므로 기본 판 9개를 씀. 판 개수를 정하려면 `--plates`를 함께 줌 |

つち(TSUCHI-003)의 `Episodic/Stagnant`는 이동기와 정체기가 번갈아 오는 방식이므로 `Episodic`으로 대응시켰다. TSUCHI-003 행성 30개의 입력을 파서로 확인했다: Stagnant 13개는 Stagnant(판 1), Episodic/Stagnant 8개는 Episodic(판 2 또는 3), Mobile 9개는 Mobile.

기존 입력 13가지를 v2.3과 v2.4 파서로 비교해 모두 같음을 확인했다(`tectonic: "Stagnant"` 포함, 새 필드 제외).

호환성 차이: v2.3은 `tectonic`이 `Stagnant`가 아니면 그 값을 무시했다. v2.4에서는 `Episodic`과 `Episodic/Stagnant`가 간헐판이 되고, 알 수 없는 값은 오류가 된다. 또 `Mobile`과 판 1 또는 정체판 설정을 함께 주면 오류가 된다. TSUCHI-003의 30개 행성에는 이런 충돌이 없다.

## 4. 동일성 검사

동일성 점검 스크립트 실행, 결과는 동일성 점검 기록. f=16, 32, 시드 7, 3, 42. 시간 측정값을 제외한 생성 결과 전체를 재귀적으로 해시하고, 초기 고도, 침식 후 고도, 판 고도, 판 번호를 셀 단위로 비교했다.

| v2.3 입력 | v2.4 입력 | 결과 전체 동일 | 셀 차이 |
|---|---|---|---|
| 기본값 | 기본값 | 6/6 | 0 |
| 판 9 | 판 9 | 6/6 | 0 |
| 판 6 | 판 6 | 6/6 | 0 |
| 판 1 | 판 1 | 6/6 | 0 |
| `--stagnant-lid` | `--stagnant-lid` | 6/6 | 0 |
| 판 3 | 판 3, `tectonic: "Episodic"` | 6/6에서 생성 데이터 동일. 차이는 입력 기록 `opts.tectonic`뿐 | 0 |
| 판 2 | 판 2, `tectonic: "Episodic/Stagnant"` | 6/6에서 생성 데이터 동일. 차이는 입력 기록 `opts.tectonic`뿐 | 0 |
| 판 3 | 판 3, tectonic 없음 | 6/6 다름. 의도한 차이 | f=16 2562, f=32 10242 |

의도한 차이: tectonic이 없는 판 2와 3은 v2.3에서 간헐판이었고 v2.4에서는 이동판이다. 셀 비교의 전체 셀 차이는 해수면 기준이 달라져 상대 고도가 모두 달라질 수 있기 때문이다.

## 5. 검증

| 모드 | f=16 | f=32 | f=63 |
|---|---|---|---|
| 이동판 9 | 16/16 | 16/16 | 16/16 |
| 정체판 | 14/14 (V8, V15 면제) | 14/14 (V8, V15 면제) | 14/14 (V8, V15 면제) |
| 간헐판 3 | 15/16, V12 실패 | 16/16 | 16/16 |
| 레거시 | 14/14 | 14/14 | 14/14 |

간헐판 f=16의 V12 실패는 v2.3과 같다(시드 3, 0.894). 기준은 바꾸지 않았다.

## 6. 법칙과 조정값

이번 버전은 입력 해석만 바꿨다. 물리 법칙과 조정값은 v2.3과 같다.

## 7. 남은 문제

- 간헐판 f=16 V12 실패.
- v2.3에서 남은 문제: 반지름 6371 km에서 대륙붕이 한 셀보다 좁음, 침식의 격자 간격 의존성.
- 이미 배포되어 판 2, 3만으로 간헐판을 기대하는 연동 코드는 `tectonic: "Episodic"`을 보내도록 바꿔야 한다.
- 이번 버전에서는 입력 변경만 있어 벤치마크를 다시 실행하지 않았다.
