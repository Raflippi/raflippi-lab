# 빅뱅에서 판 구조와 행성군 생성까지: 《세계의 마지막 기억》 우주론-행성 법칙 사슬 참고 연구

작성: つち | 의뢰: 라피엘(게임 개발) | 문서 코드: TSUCHI-003 | 성격: 참고 자료

## 0. 이 자료의 목적과 읽는 법

이 자료는 행성의 지각판 개수나 기후를 임의로 손수 지정하지 않고, 빅뱅 직후의 원소 조성에서 출발해 항성 형성, 원시행성계 원반, 암석 행성 강착, 맨틀 대류와 판 구조, 물 전달, 기후와 온실효과, 자전과 자전축, 그리고 단일 우주 내 행성군 생성까지 이어지는 물리 법칙의 계산 사슬을 정리한 참고 기준서다. 향후 세계관이 우주 규모로 확장될 때에도 같은 법칙 틀을 재사용할 수 있도록, 풀 스케일 우주 시뮬레이션이 아니라 게임이 밀리초(ms) 단위로 결정론적 계산을 수행할 수 있는 근사식과 경험식을 중심으로 구성했다.

이 문서는 참고 자료이며, 게임의 최종 설계나 미결 설정을 임의로 확정하지 않는다. 과학적으로 합의된 법칙과 현재 논쟁 중인 가설, 그리고 과학적 공식이 없어 게임용으로 제안하는 휴리스틱(경험 규칙)을 명확히 구분해 표기한다. 본문 인용은 저자-연도 표기법을 따르며, 끝부분에 확인 한계와 52건의 출처 목록을 수록했다.

![8단계 계산 사슬 개요](figures/fig0_overview_chain.png)

### 전체 8단계 계산 사슬 요약표

| 단계 | 핵심 입력 | 핵심 출력 | 대표 법칙·경험식 | 과학적 확정도 | 게임 연산 비용(행성 1개) |
|---|---|---|---|---|---|
| 1단계: 빅뱅·원소 합성 | 우주 나이, 항성 탄생 시점 | H/He 질량비, 금속함량 [Fe/H], Z | BBN 원시비 + 은하 화학 진화(큰 분산) | 원시비 높음 / 나이-금속함량 분산 큼 | O(1), 약 1 us |
| 2단계: 항성 형성·HZ | 시드(IMF), Z | 항성 질량 M*, 광도 L*, 수명, HZ 경계 | Kroupa/Chabrier IMF, 구간별 M-L, Kopparapu HZ | 높음 (주계열 기준) | O(1), 약 2 us |
| 3단계: 원반·암석 행성 강착 | M*, Z, Fe/Mg/Si, 궤도 a | 행성 질량 M_p, 반지름 R_p, 핵비 CMF, 초기열 | MMSN/조약돌 강착, R ~ M^0.27, 방사성 붕괴식 | 반지름·붕괴 높음 / 질량·핵비 분산 큼 | O(1), 약 5 us |
| 4단계: 맨틀 대류·판 구조 | M_p, R_p, 내부열, 물 | 레일리 수 Ra, 이동판/정체판 여부, 판 수 | Ra 스케일링, 항복응력 기준 (판 수는 휴리스틱) | 판 발생 논쟁 중 / **판 개수 법칙 없음** | O(1)+LUT, 약 5 us |
| 5단계: 물·휘발성 전달 | 설선, a, M_p, 탈출속도 | 물 질량비, 해양 피복률, 육지 비율 | 설선 T~170 K, Cowan & Abbot 물 분배 | 중간 (전달량 분산 큼) | O(1), 약 3 us |
| 6단계: 기후·온실·빙하 | a, L*, 반사율, 대기/판 | 복사 평형온도 T_eq, 평균온도, 빙하 상태 | T_eq 공식, Budyko-Sellers, 탄산염-규산염 순환 | 높음 (1차원 에너지 평형 기준) | O(1), 약 5 us |
| 7단계: 자전·하루 길이·자전축 | 충돌 각운동량, 조석, 위성 | 자전주기(하루 길이), 조석고정, 자전축 기울기 | Kokubo-Genda 스핀, Gladman 조석고정, Laskar 안정성 | 조석고정 높음 / 초기 스핀·중원생대 정체 논쟁 | O(1), 약 3 us |
| 8단계: 30개 행성군 생성·분류 | 단일 시드(IMF + 발생률) | 30개 행성 전 체인 + 거주가능성 라벨(비삭제) | Kepler 발생률, 반지름 간극, 우주 해안선 | 통계 분포 높음 / 필터는 초기 선별 한계 존재 | 30행성 전체 < 1 ms |

---

## 1단계: 빅뱅과 원소 합성 (원시 조성에서 금속함량까지)

**입력 -> 출력:** 우주 나이(약 13.8 Gyr) 및 항성계 탄생 시점 -> 원시 수소/헬륨 질량비(X, Y), 세대 누적 중원소 질량비(Z) 및 철 기준 금속함량([Fe/H]).

### 핵심 물리 법칙과 경험식
빅뱅 후 약 3분 사이에 일어난 빅뱅 핵합성(BBN)은 우주의 초기 바리온 물질을 질량 기준으로 수소 약 75%(정밀 관측 및 표준 BBN 모델 기준 약 75.3%), 헬륨-4 약 24.7%(Y_p ≈ 0.247), 그리고 극미량의 중수소, 헬륨-3, 리튬-7로 고정했다(Cyburt et al., 2016; Planck Collaboration, 2020). 탄소, 산소, 규소, 마그네슘, 철 같은 암석 행성의 주재료(천문학에서는 헬륨보다 무거운 모든 원소를 '금속'이라 부르며 질량 분율을 Z로 표기)는 BBN에서 거의 만들어지지 않았으며, 이후 여러 세대의 항성 내부 핵융합, 핵붕괴 초신성, Ia형 초신성, 중성자별 병합을 거쳐 성간 매질에 누적되었다(Kobayashi et al., 2020).

천문학에서는 태양의 철-수소 비를 기준으로 금속함량을 로그 척도 [Fe/H] = log10((Fe/H) / (Fe/H)_sun)으로 표기하며, 태양의 중원소 질량 분율은 Z_sun ≈ 0.0134(약 1.34%)다(Asplund et al., 2009). 게임 근사에서는 태양 기준 스케일링으로 Z ≈ 0.0134 × 10^[Fe/H]을 사용할 수 있다.

![1단계: BBN 원시 조성과 은하 화학 진화](figures/fig1_bbn_metallicity.png)

### 대표 수치 범위와 불확실성
우리 은하 원반 별들의 금속함량은 대체로 [Fe/H] ∈ [-1.0, +0.5] 범위에 놓이며, 오래된 헤일로 별은 -2.0 이하로 내려간다. 중요한 점은 **나이-금속함량 관계(Age-Metallicity Relation, AMR)의 분산이 매우 크다**는 사실이다. 제네바-코펜하겐 탐사(Nordström et al., 2004)와 이후 은하 원반 연구들은 시간이 흐를수록 평균 금속함량이 완만히 증가하지만, 같은 시기에 태어난 별이라도 은하 중심부와의 거리와 별의 반경 방향 이동(radial migration) 때문에 ±0.20~0.25 dex 이상의 큰 산포를 보임을 확인했다. 즉, "늦게 태어났으니 무조건 금속이 많다"는 단조 결정식보다 "평균 추세 + 시드 기반 국소 분산" 모델이 현실에 가깝다.

### 게임 계산 비용과 결정론적 근사 옵션
우주 시간 t(Gyr)에 따른 평균 [Fe/H] 곡선(예: 지수 포화식)과 고정 시드 기반 결정론적 편차(해시 기반 정규분포 근사 또는 룩업 테이블)로 계산하면 O(1), 약 1 마이크로초(us) 미만이다.

---

## 2단계: 항성 형성, 주계열 특성과 거주가능영역(HZ)

**입력 -> 출력:** 초기 질량 함수(IMF) 시드, 금속함량 Z -> 항성 질량 M*, 광도 L*, 유효온도 T_eff, 주계열 수명 t_MS, 거주가능영역 내·외측 경계(a_in, a_out).

### 핵심 물리 법칙과 경험식
성간 분자운이 중력 붕괴해 태어나는 별들의 질량 분포는 초기 질량 함수(IMF)로 기술된다. 대표적으로 Kroupa(2001)의 구간 거듭제곱 법칙(0.08~0.5 M_sun에서 지수 α = 1.3, 0.5 M_sun 이상에서 α = 2.3)이나 Chabrier(2003)의 로그정규+거듭제곱 분포가 쓰인다. 두 분포 모두 우주 별의 약 70~75%가 질량이 작은 M형 적색왜성임을 보여 준다.

주계열성의 광도는 질량에 매우 민감하며, 단일 거듭제곱이 아니라 구간별 질량-광도 관계(Piecewise Mass-Luminosity Relation)로 근사하는 것이 정확하다(Eker et al., 2018).
- M < 0.43 M_sun: L / L_sun ≈ 0.23 × (M / M_sun)^2.3
- 0.43 <= M < 1.05 M_sun: L / L_sun ≈ (M / M_sun)^4.0
- 1.05 <= M < 2.4 M_sun: L / L_sun ≈ 1.05^4 × (M / 1.05)^3.5

주계열 수명은 가용 연료(질량)를 소비율(광도)로 나눈 값에 비례하므로 t_MS ≈ 10 Gyr × (M / M_sun) / (L / L_sun) ≈ 10 Gyr × (M / M_sun)^-2.5(태양 질량 부근 기준)로 근사된다. 또한 주계열성은 핵 내 수소가 헬륨으로 바뀌면서 평균 분자량이 증가해 시간이 갈수록 서서히 밝아진다. 초기 태양은 현재 광도의 약 70% 수준이었으며, Gough(1981)의 근사식 L(t) / L_0 ≈ [1 + (2/5)(1 - t / t_0)]^-1로 잘 표현된다. 이 때문에 초기 지구가 왜 얼어붙지 않았는지를 설명하는 '어두운 젊은 태양 역설(Faint Young Sun Paradox)'이 중요한 기후 제약이 된다(Feulner, 2012).

표면에 액체 물이 유지될 수 있는 거주가능영역(HZ)은 Kasting et al.(1993)의 고전 모델을 확장한 Kopparapu et al.(2013, 2014)의 4차 다항식으로 계산한다. 항성 유효온도 편차 T_* = T_eff - 5780 K에 대해 임계 입사 복사 플럭스 S_eff = S_eff,sun + a T_* + b T_*^2 + c T_*^3 + d T_*^4를 구하고, 궤도 거리 d = sqrt((L / L_sun) / S_eff) AU를 산출한다. 1 M_earth 행성의 보수적 HZ 기준(Kopparapu et al., 2014)으로 폭주 온실(내측)은 S_eff,sun = 1.107(태양 기준 약 0.95 AU), 최대 온실(외측)은 S_eff,sun = 0.356(태양 기준 약 1.68 AU)이다.

![2단계: 항성 질량-광도·수명 및 Kopparapu HZ](figures/fig2_star_hz.png)

### 대표 수치 범위와 불확실성
M형 왜성(0.1~0.45 M_sun)은 수명이 수백억~수조 년에 달하지만 HZ가 0.03~0.25 AU로 매우 좁고 가까워 강력한 초기 XUV 플레어와 조석고정 위험에 노출된다. 반면 F형 항성(>1.2 M_sun)은 HZ가 넓지만 주계열 수명이 2~5 Gyr로 짧다. 3차원 기후 모델은 행성 자전 속도나 구름 피드백에 따라 HZ 내측 경계가 Kopparapu 1차원 모델보다 안쪽으로 당겨질 수 있음을 시사하므로, HZ 경계는 단단한 벽이 아니라 ±10~20%의 폭을 가진 전이대로 다루는 편이 타당하다.

### 게임 계산 비용과 결정론적 근사 옵션
구간 거듭제곱 역변환(IMF 샘플링)과 4차 다항식(HZ) 모두 닫힌 수식이므로 행성계당 약 2 us면 충분하다. 고정소수점 구현 시 0.1~2.0 M_sun 구간을 64~128칸 룩업 테이블로 미리 구워 선형 보간하면 부동소수점 오차 없이 결정론을 보장할 수 있다.

---

## 3단계: 원시행성계 원반과 암석 행성 강착

**입력 -> 출력:** 항성 질량 M*, 금속함량 Z, 항성 원소 조성비(Fe/Mg/Si), 궤도 거리 a -> 행성 질량 M_p, 반지름 R_p, 핵 질량비(CMF), 초기 내부열(강착열·핵분화열·방사성 발열량).

### 핵심 물리 법칙과 경험식
원시행성계 원반의 고체 표면 밀도는 최소질량 태양성운(MMSN; Hayashi, 1981) 기준 Σ_solid(r) ∝ Z × r^-1.5로 근사된다. 고체 먼지는 미행성(planetesimal)으로 뭉친 뒤, 중력 집중을 통한 과두 성장(oligarchic growth; Kokubo & Ida, 1998)과 cm~m 크기 입자의 가스 항력 포획인 조약돌 강착(pebble accretion; Lambrechts & Johansen, 2012)을 거쳐 화성급 원시행성 배아를 만든다. 마지막으로 가스 원반이 흩어진 뒤 수천만 년에 걸친 거대 충돌기(giant impact phase; Chambers, 2001)를 지나 최종 암석 행성 질량과 궤도가 정해진다.

암석 행성의 질량-반지름 관계는 내부 압력에 따른 광물 압축을 반영해 약 R / R_earth ≈ (M / M_earth)^0.27(1~10 M_earth 범위)로 잘 근사된다(Seager et al., 2007). 핵 질량비(CMF, 지구는 약 0.325)를 반영한 Zeng et al.(2016)의 경험식은 다음과 같다.
- R / R_earth ≈ (1.07 - 0.21 × CMF) × (M / M_earth)^(1/3.7)

호스트 항성의 내화성 원소 비(Fe/Mg/Si)는 행성의 핵/맨틀 비율과 유의한 상관관계를 보이지만, 거대 충돌에 의한 맨틀 박탈(수성 사례) 때문에 1:1 직선 관계는 아니며 기울기가 1보다 크고 분산이 존재한다(Adibekyan et al., 2021).

행성의 초기 내부열은 세 가지에서 온다. 첫째, 강착 중력 위치에너지(E_acc ≈ 3 G M_p^2 / (5 R_p))의 일부가 행성 내부에 갇힌 열. 둘째, 철핵이 규산염 맨틀 아래로 가라앉으며 방출하는 핵 분화 에너지. 셋째, 방사성 동위원소 붕괴열이다. 형성 직후 1~3 Myr 동안은 단수명 핵종인 알루미늄-26(26Al)이 미행성 용융을 주도하고, 이후 수십억 년의 맨틀 대류는 4종의 장수명 핵종(40K, 232Th, 235U, 238U)이 지탱한다. Ruedas(2017)가 최신 핵물리 데이터로 산출한 정밀 상수는 아래 표와 같다.

| 동위원소 | 반감기 T_1/2 (Myr) | 현재 동위원소 비율 X_iso | 비발열량 H (W/kg, 핵종 기준) | 주요 역할 |
|---|---|---|---|---|
| 26Al | 0.717 | 0 (소멸) | 3.583 × 10^-1 | 형성 초기 1~3 Myr 미행성 용융·탈수 |
| 60Fe | 2.62 | 0 (소멸) | 3.658 × 10^-2 | 초기 미행성 보조 가열 |
| 235U | 704 | 0.0072045 | 5.684 × 10^-4 | 초기 1~2 Gyr 강한 보조 발열 |
| 40K | 1248 | 1.1668 × 10^-4 | 2.876 × 10^-5 | 초기~중기 맨틀 주요 발열원 |
| 238U | 4468 | 0.9927955 (234U 포함) | 9.495 × 10^-5 | 현재 지구 방사성 열의 핵심 축 |
| 232Th | 14000 | 1.0 | 2.637 × 10^-5 | 수십억 년 장기 맨틀 열원 유지 |

시간 t(행성 형성 후 경과 시간)에서의 방사성 발열은 각 핵종에 대해 H_i(t) = H_i(t_0) × 2^(-(t - t_0) / T_1/2,i)의 합으로 즉시 계산된다.

![3단계: 암석 행성 질량-반지름 관계와 방사성 발열 감쇠](figures/fig3_accretion_heat.png)

### 대표 수치 범위와 불확실성
암석 행성은 대개 0.05~5 M_earth(반지름 약 0.4~1.6 R_earth) 구간에 분포하며, 그 이상에서는 두꺼운 수소·헬륨 대기를 붙잡아 미니해왕성으로 전이한다(8단계 Fulton 반지름 간극 참조). 현재 지구 전체의 내부 열유출은 약 44~47 TW이며, 이 중 방사성 발열이 약 20 TW(±약 5~10 TW의 조성 모델 불확실성)를 차지한다. 26Al 초기 함량은 탄생 당시 인근에 초신성이 있었는지에 따라 행성계마다 10배 이상 달라질 수 있어, 초기 탈수율에 큰 변동성을 만든다.

### 게임 계산 비용과 결정론적 근사 옵션
질량-반지름 거듭제곱식과 4개 지수함수의 합(방사성 발열)은 O(1), 약 5 us이다. 거대 충돌의 N-체 시뮬레이션은 게임에서 생략하고, 시드 기반으로 행성 질량과 CMF에 분산(가우시안/로그정규)을 부여하는 방식이 현실적이다.

---

## 4단계: 맨틀 대류와 판 구조 (과학적 논쟁과 판 개수 휴리스틱)

**입력 -> 출력:** 행성 질량 M_p, 반지름 R_p, 핵/맨틀 깊이 d, 내부 발열량, 표면 물 유무 -> 레일리 수 Ra, 대류 양식(정체판 Stagnant Lid vs 이동판 Mobile Lid vs 간헐판 Episodic Lid), 게임용 판 개수(휴리스틱).

### 핵심 물리 법칙과 경험식
맨틀 대류의 강도는 무차원 레일리 수(Rayleigh number)로 정량화된다.
- Ra = (ρ g α ΔT d^3) / (κ η)

여기서 ρ는 맨틀 밀도, g는 표면 중력, α는 열팽창계수, ΔT는 맨틀 상하부 온도차, d는 맨틀 두께, κ는 열확산도, η는 맨틀 점성도다. 임계 레일리 수(Ra_c ≈ 10^3)를 크게 넘으면 대류가 일어나며, 매개변수화 대류 모델에서 열전달 효율(누셀트 수 Nu)은 Nu ~ (Ra / Ra_c)^β(고전적 등점성 대류 β ≈ 1/3)로 스케일링된다(Solomatov, 1995).

그러나 **Ra가 크다고 해서 자동으로 판 구조(이동판)가 생기지는 않는다.** 차가운 암석권(lithosphere)은 점성도가 극도로 높아 그대로 두면 하나의 단단한 껍질(정체판, Stagnant Lid)로 굳어 버린다. 판 구조가 작동하려면 대류가 암석권에 가하는 전단응력 τ_conv가 암석권의 항복응력(yield stress) τ_yield를 넘어섭입을 일으켜야 한다(Moresi & Solomatov, 1998).

### 슈퍼지구 판 구조 논쟁과 태양계 반례
"행성이 클수록 판 구조가 잘 생기는가?"에 대해서는 행성지구물리학계에서 지난 20년간 치열한 논쟁이 이어져 왔으며, 아직 단일 합의가 없다.
- **대질량 유리설 (Valencia et al., 2007):** 행성 질량이 커질수록 중력과 대류 응력이 증가하고 암석권은 얇아지므로, 슈퍼지구에서는 판 구조가 필연적(inevitable)에 가깝다고 주장했다.
- **대질량 억제설 (O'Neill & Lenardic, 2007):** 질량이 커지면 중력 증가에 따라 암석권 내부 정수압과 단층 마찰 항복응력도 함께 커지므로, 대류 응력 대비 항복응력 비가 불리해져 오히려 슈퍼지구는 정체판이나 간헐판에 빠지기 쉽다고 반박했다.
- **물 약화·점성도·초기조건 복합설:** Korenaga(2010)는 암석권 균열에 물이 스며들어 마찰 계수를 크게 낮추는 '물 약화(water weakening)'가 없다면 지구 크기에서도 판 구조가 어렵다고 지적했다. Stamenković et al.(2012)은 고압 하에서 맨틀 점성도가 급격히 커져 슈퍼지구 하부 맨틀이 정체될 수 있음을 보였다. Foley et al.(2012)은 입자 손상(grain damage) 유변학을 도입해 슈퍼지구에서도 물과 낮은 표면온도가 맞물리면 이동판이 가능함을 제시했고, Noack & Breuer(2014)는 초기 맨틀 온도와 유변학 조건에 따라 1~5 M_earth 부근에 판 구조 최적 구간이 나타날 수 있음을 보였다.

태양계 실측 사례는 이 복잡성을 뚜렷이 보여 준다. **금성**은 질량(0.815 M_earth)과 크기가 지구와 거의 같지만 표면 물이 없고 온도가 높아 현재 지속적인 판 구조가 없는 정체판(또는 주기적 전지구 재표면화 간헐판) 상태다. **화성**(0.107 M_earth)과 **수성**(0.055 M_earth)은 작은 크기 때문에 내부열을 빨리 잃어 정체판으로 굳었다.

![4단계: 판 구조 발생 논쟁 모식도와 지구 판 면적 누적 분포](figures/fig4_rayleigh_plates.png)

### 판의 개수와 크기: 과학적 사실 vs 게임 휴리스틱
**확립된 과학적 사실:** 행성의 질량이나 레일리 수로부터 "판이 정확히 몇 개 생기는가"를 예측하는 확립된 물리 법칙은 **존재하지 않는다.** 현재 지구에는 흔히 7개의 주요 대판과 약 15개의 중·대판이 있다고 서술되며, Bird(2003)의 표준 디지털 판 경계 모델(PB2002)은 미세판까지 포함해 총 52개의 판을 구분한다. 지구의 판 면적 분포는 대판 몇 개가 전체 표면적의 대부분을 차지하고 수많은 소판·미세판이 따르는 멱법칙(power-law) 형태를 띤다(Sornette & Pisarenko, 2003). 또한 지난 2억 년 동안에도 초대륙의 분열과 합체에 따라 판의 개수와 면적 분포가 계속 변해 왔다(Morra et al., 2013).

**게임용 휴리스틱 후보 (과학 법칙이 아닌 설계 옵션):** 게임에서 판 개수를 물리 변수와 연동해 결정론적으로 산출해야 한다면, 아래 세 가지 휴리스틱 중 하나를 선택해 명확히 '근사 규칙'으로 문서화하는 방식을 권장한다.
1. **대류 셀 종횡비 스케일링(추천 기본안):** 하나의 대류 셀 폭이 맨틀 깊이 d의 k배(지구에서 k ≈ 2~3)라고 가정하면, 표면적 4π R_p^2을 셀 면적으로 나눈 대판 수는 N_major ≈ c × (R_p / d)^2 × (Ra / Ra_earth)^0.15로 근사할 수 있다. (정체판이면 N = 1 고정).
2. **멱법칙 샘플링안:** 먼저 총 면적의 85%를 채울 대판 수(5~12개 범위, R_p와 Ra에 완만히 비례)를 정한 뒤, 나머지 15% 면적을 Sornette & Pisarenko(2003)의 멱법칙 기울기에 따라 미세판으로 분할한다.
3. **레짐 3분류안:** 정체판(N=1), 간헐판(N=2~5, 주기적 리셋), 이동판(N=7~25, 지질 시대에 따라 분열·합체 변동)으로 나누어 시뮬레이션 시대에 따라 판 수가 변하도록 설계한다.

### 게임 계산 비용과 결정론적 근사 옵션
상대 레일리 수와 항복응력 조건 판별, 휴리스틱 판 수 계산은 모두 닫힌 식과 분기문으로 O(1), 약 5 us에 끝난다.

---

## 5단계: 물과 휘발성 물질의 전달 및 해양 분배

**입력 -> 출력:** 항성 광도 L*(설선 위치), 행성 궤도 a, 행성 질량 M_p, 탈출속도 v_esc -> 총 물 질량비, 표면 해양 질량비, 해양 피복률(건조 / 대륙+해양 / 전지구 해양 행성).

### 핵심 물리 법칙과 경험식
원시행성계 원반에서 물이 얼음으로 응축하는 경계인 설선(snow line, 진공·저압 원반에서 약 T ≈ 170 K)은 광학적으로 얇은 원반 근사에서 a_snow ≈ 2.7 × sqrt(L / L_sun) AU 부근에 놓인다(Hayashi, 1981). 설선 안쪽에서 자란 암석 행성은 원래 건조하게 태어나며, 설선 바깥의 물이 풍부한 미행성과 원시행성 배아가 목성형 거대 행성의 중력 섭동으로 안쪽으로 산란·충돌하면서 물을 전달받는다(Morbidelli et al., 2000).

물의 기원에 대한 핵심 증거는 중수소-수소 비(D/H)다. 지구 해양의 D/H 비는 대부분의 장주기 혜성보다 낮고, 외곽 소행성대의 탄소질 콘드라이트(carbonaceous chondrite) 운석과 거의 일치한다(Alexander et al., 2012). 따라서 지구 물의 주공급원은 혜성보다는 설선 부근 및 외곽 소행성대 기원의 습윤 미행성·배아로 해석된다.

행성에 도달한 물은 초기 마그마 바다의 탈기(degassing)를 거쳐 대기와 해양으로 빠져나오거나, 고압 광물(링우다이트 등)의 형태로 맨틀 내부에 저장된다. 현재 지구 표면 해양의 질량은 약 1.4 × 10^21 kg으로 지구 전체 질량의 약 **0.023%(2.3 × 10^-4)**에 불과하며, 맨틀 내부에는 현재 해양의 약 1~3배(추정 범위에 따라 최대 수 배)에 해당하는 물이 저장된 것으로 추정된다(Peslier et al., 2017).

표면 물이 대륙을 얼마나 덮느냐는 행성 중력과 물 순환에 좌우된다. Cowan & Abbot(2014)은 해양-맨틀 간 물 순환 모델을 통해, 질량이 큰 슈퍼지구일수록 중력이 강해 지형 기복(산과 해구의 높이차)이 납작해지므로 같은 비율의 물이라도 대륙이 쉽게 잠길 수 있지만, 맨틀 압력 증가에 따른 심부 물 저장 효과가 이를 부분적으로 상쇄해 슈퍼지구가 반드시 전지구 해양 행성(waterworld)이 되지는 않음을 보였다.

![5단계: 원반 설선 위치와 물 질량비별 해양/대륙 분배](figures/fig5_water_delivery.png)

### 대표 수치 범위와 불확실성
암석 행성의 물 질량비는 거의 0%(건조 암석)부터 수 wt%(설선 바깥에서 형성 후 안쪽으로 이동한 해양 행성)까지 5자리 수 이상 폭넓게 변한다. 지구처럼 대륙과 바다가 공존하는 '대륙+해양' 창은 대략 표면 물 질량비 10^-5 ~ 10^-3(0.001~0.1 wt%) 부근으로 좁은 편이며, 대륙이 완전히 잠긴 해양 행성은 규산염 풍화가 약화되어 장기 기후 안정성이 달라질 수 있다(Cowan & Abbot, 2014).

### 게임 계산 비용과 결정론적 근사 옵션
설선 거리(a_snow)와 행성 궤도(a)의 비율에 시드 기반 로그정규 분산을 곱해 총 물 함량을 뽑고, 대기 유지 여부(6·8단계)와 Cowan & Abbot 식 해양 피복 곡선으로 육지 비율을 계산하면 O(1), 약 3 us이다.

---

## 6단계: 항성 거리, 대기, 온실효과와 '작은 행성이 추운 이유'의 교정

**입력 -> 출력:** 항성 유효온도·반지름(또는 광도 L*), 궤도 거리 a, 본드 반사율 A, 대기 유지 여부, 판 구조 활성도 -> 복사 평형온도 T_eq, 온실효과 보정 평균온도 T_mean, 빙하 피복 상태(눈덩이 지구 / 부분 빙하 / 온대 / 고온).

### 핵심 물리 법칙과 경험식
대기가 없는 행성의 복사 평형온도(equilibrium temperature)는 항성으로부터 받는 복사 에너지(단면적 π R_p^2)와 행성이 우주로 방출하는 흑체 복사 에너지(표면적 4π R_p^2)가 같아지는 조건에서 유도된다.
- T_eq = T_* × sqrt(R_* / (2 a)) × (1 - A)^(1/4) ≈ 278.5 K × (S / S_earth)^(1/4) × (1 - A)^(1/4)

지구(S = 1 S_earth, 본드 반사율 A ≈ 0.30)의 T_eq는 약 **255 K(-18 °C)**이지만, 수증기·이산화탄소·메테인에 의한 온실효과가 약 +33 K를 더해 실제 지표 평균온도는 **288 K(+15 °C)**로 유지된다.

기후가 차가워져 눈과 얼음이 늘어나면 반사율 A가 0.30에서 0.60 이상으로 급상승해 더 많은 햇빛을 반사하고 온도가 더 떨어지는 **얼음-알베도 양의 되먹임(ice-albedo feedback)**이 작동한다. Budyko(1969)와 Sellers(1969)의 1차원 에너지 평형 모델(EBM)은 입사 복사가 임계치 아래로 떨어지면 행성 전체가 어는 '눈덩이 상태(snowball state)'로 급전환할 수 있음을 보였다.

반대로 지구가 수십억 년간 안정적인 액체 바다를 유지한 핵심 장치는 **탄산염-규산염 순환(carbonate-silicate cycle)**이라는 음의 되먹임 온도조절기다(Walker et al., 1981). 기온이 오르면 강수와 대륙 규산염 암석의 풍화가 빨라져 대기 CO2가 탄산염으로 바다에 고정되고 온실효과가 줄어든다. 반대로 기온이 떨어져 빙하가 퍼지면 풍화가 멈추는 동안 화산 활동(판 구조·맨틀 탈기)이 CO2를 계속 공급해 대기 온실효과가 다시 커져 행성을 녹인다.

![6단계: 복사 평형온도·온실효과 및 작은 행성 냉각 인과 교정](figures/fig6_climate_small_planet.png)

### 핵심 교정: "작은 행성은 춥다"는 주장의 정확한 물리적 해석
흔히 "작은 행성은 춥다"고 단순화하지만, **복사 평형온도 T_eq 공식에는 행성 반지름 R_p가 분자(흡수 단면적 π R_p^2)와 분모(방출 표면적 4π R_p^2)에서 완전히 소거된다.** 따라서 같은 궤도와 같은 반사율·대기를 가진다면 작은 행성이라고 해서 크기 자체 때문에 더 추워지지는 않는다.

그럼에도 현실에서 화성 같은 작은 행성이 춥게 귀결되는 이유는 세 가지 간접적인 물리 경로 때문이다.
1. **빠른 내부열 손실 (표면적/부피 비 ∝ 1/R_p):** 작은 행성은 부피 대비 표면적이 커서 내부열을 훨씬 빨리 잃는다. 그 결과 액체 외핵 대류(다이나모)가 일찍 멈춰 행성 자기장이 약화·소멸한다.
2. **낮은 탈출속도와 대기 손실 (v_esc = sqrt(2 G M_p / R_p)):** 중력이 약하고 자기장 방어막까지 잃으면 항성풍 스퍼터링과 XUV 광증발로 대기가 우주로 빠르게 빠져나간다. 화성 궤도선 MAVEN 관측은 초기 화성의 두꺼운 대기가 태양풍 침식을 통해 대량 손실되었음을 실증했다(Jakosky et al., 2018).
3. **판 구조 및 탄산염-규산염 온도조절기 붕괴:** 내부 냉각으로 정체판이 되고 화산 CO2 재공급이 끊어지면, 대기 온실효과가 유지되지 못한다. 화성의 현재 복사 평형온도는 약 210 K, 실제 평균온도는 약 215 K로 온실효과가 +5 K 수준에 불과하며 대기압은 지구의 0.6%(0.006 bar)뿐이다.

따라서 게임에서는 "작은 행성 -> 온도 감소"라는 직접 수식 대신, **"작은 반지름 -> 빠른 냉각 + 낮은 탈출속도 -> 대기·판 구조 상실 -> 온실효과 붕괴 -> 한랭화"**라는 인과 사슬로 구현해야 물리적으로 정확하다.

### 게임 계산 비용과 결정론적 근사 옵션
T_eq 계산과 온실 보정 ΔT_GH(대기 유지 여부, 판 구조 온도조절기 활성 여부, 폭주 온실 임계 판별), 그리고 2단계 반사율 피드백(T_mean < 250 K 시 A=0.60 재계산)은 O(1), 약 5 us로 결정론적 구현이 가능하다.

---

## 7단계: 행성의 자전 속도, 하루 길이와 자전축 기울기

**입력 -> 출력:** 거대 충돌 각운동량 분포, 항성 질량·궤도 거리 a, 행성 조석 소산 계수 Q, 대형 위성 유무 -> 초기 자전주기, 현재 하루 길이(시간), 조석고정 여부, 자전축 기울기(obliquity) 및 계절성 안정성.

### 핵심 물리 법칙과 경험식
암석 행성의 초기 자전은 원반 가스의 원시 각운동량보다 **후기 거대 충돌(giant impacts)**이 지배한다. Kokubo & Genda(2010)의 N-체 강착 시뮬레이션에 따르면, 거대 충돌을 거친 암석 행성의 초기 자전 각속도는 임계 붕괴 속도(breakup spin limit, 지구 밀도 기준 자전주기 약 1.4~2.3시간)의 상당 비율까지 치솟을 수 있으며, 대체로 초기 자전주기는 수 시간에서 수십 시간 사이의 넓은 분포(평균 약 4~15시간 부근)를 보이고, 자전축 기울기는 0°~180° 사이에 거의 등방적으로 분포한다. 지구의 경우 달을 만든 거대 충돌 직후 하루 길이가 약 4~6시간 수준이었던 것으로 추정된다.

이후 행성의 자전은 **위성 조석과 항성 조석 마찰**로 점차 느려진다. 항성에 의한 조석고정 시간척도(tidal locking timescale)는 Gladman et al.(1996)의 고전 공식에 따라 궤도 거리의 6제곱에 극도로 민감하게 비례한다.
- t_lock ≈ (4 / 9) × (ω_0 C Q / (G M_*^2 k_2 R_p^5)) × a^6 ∝ a^6 × M_*^-2 × (Q / k_2)

여기서 ω_0는 초기 자전 각속도, C는 관성모멘트, Q는 조석 소산 계수(암석 행성은 대략 10~500), k_2는 러브 수(Love number)다. a^6 의존성 때문에 G형 항성(태양)의 1 AU에 있는 지구는 항성에 의한 조석고정 시간이 수조 년에 달해 고정되지 않지만, **M형 적색왜성의 HZ(0.03~0.2 AU)에 놓인 행성은 수천만~수억 년 만에 항성에 조석고정(1:1 동기 자전 또는 수성형 3:2 공명)**될 가능성이 매우 높다.

자전축 기울기(obliquity)의 장기 안정성은 계절의 규칙성을 결정한다. Laskar, Joutel & Robutel(1993)은 지구의 대형 위성인 달이 지구의 세차 운동 속도를 빠르게 만들어 다른 행성들의 궤도 공명 영역을 벗어나게 함으로써, 지구 자전축 기울기를 약 22.1°~24.5°의 좁은 범위에 묶어 두고 있음을 보였다. 반대로 대형 위성이 없는 **화성**은 0°~60° 이상을 넘나드는 혼돈적 자전축 변동(chaotic obliquity)을 겪어 극단적인 기후 변화를 반복한다(Laskar & Robutel, 1993).

### 지구 하루 길이 진화 사례와 불확실성
지구의 과거 하루 길이는 달의 조석 감속을 추적할 수 있는 유일한 실측 기준이다.
- **현대 실측 감속률:** 고대 일식 기록과 현대 측지 자료를 종합하면 지구 하루 길이는 세기당 평균 약 **1.7~1.8 ms**(조석 마찰만으로는 약 2.3 ms/세기이나 빙하 후 융기에 의한 관성모멘트 감소가 일부 상쇄)씩 길어지고 있다(Stephenson, Morrison & Hohenkerk, 2016).
- **신원생대(약 620 Ma) 실측:** 호주 엘라티나 지층 등의 조석 리듬암(tidal rhythmites) 분석에 따르면 약 6억 2천만 년 전 지구의 하루는 약 **21.9 ± 0.4시간**, 1년은 약 400일이었다(Williams, 2000).
- **원생대 하루 길이와 '중원생대 정체(Stalled Day)' 가설:** 만약 현재의 빠른 해양 조석 감속률을 과거로 단순 외삽하면 약 15~20억 년 전에 달이 지구와 충돌한다는 모순이 생긴다. 이에 대해 지질 기록은 원생대(약 20~10억 년 전)에 하루가 약 18~19시간 수준으로 유지되었음을 시사하며, Bartlett & Stevenson(2016)과 Mitchell & Kirscher(2023) 등은 태양의 대기 열조석(atmospheric thermal tide)이 달의 해양 조석 감속과 공명해 약 10억 년 동안 지구 하루 길이가 약 19시간 부근에 고정(stalled)되었다는 가설을 제시했다. 다만 원생대 퇴적암의 연대·주기 해석과 과거 대륙 배치에 따른 해양 공명 변화에는 여전히 큰 불확실성이 남아 있다.

![7단계: 지구 하루 길이 진화와 항성 질량별 조석고정 경계](figures/fig7_rotation_daylength.png)

### 게임 계산 비용과 결정론적 근사 옵션
초기 자전주기 샘플링, Gladman 스케일링 기반 t_lock 비교(t_lock < age이면 조석고정 판정), 대형 위성 유무에 따른 감속 계수와 자전축 안정성 분기는 O(1), 약 3 us로 계산된다.

---

## 8단계: 단일 우주에서 30개 행성 결정론적 생성과 거주가능성 분류

**입력 -> 출력:** 단일 고정 시드(SEED = 20261231), 은하 항성 분포(IMF + 나이·금속함량) 및 행성 발생률 -> 30개 항성계·행성의 1~7단계 전체 출력값 + 거주가능성 라벨·점수(불모 행성 비삭제 전수 기록).

### 단일 우주 샘플링 방법과 관측 근거
하나의 우주 안에서 30개 행성을 일관되게 뽑으려면, 각 행성을 독립적으로 손수 꾸미지 않고 **동일한 은하 모수 분포에서 결정론적 의사난수(고정 시드)로 순차 샘플링**한다.
1. **항성 질량:** Kroupa(2001) IMF(0.15~1.40 M_sun 구간)에서 추출. 자연스럽게 M형 왜성이 약 70% 내외, K형이 20% 내외, G·F형이 10% 내외로 구성된다.
2. **나이 및 금속함량:** 은하 원반 나이(0.6~10 Gyr, 주계열 수명 상한 적용)와 평균 추세 + ±0.22 dex 분산(Nordström et al., 2004).
3. **행성 발생률과 크기·궤도 분포:** 케플러 우주망원경 통계는 태양형 별 주변에 암석 행성이 매우 흔함을 보였다(Petigura et al., 2013). Bryson et al.(2021)은 태양형 별의 보수적 HZ 내 암석 행성 발생률(η_earth)을 약 0.37~0.60(불확실성 범위 포함)으로 추정했다. 또한 Fulton et al.(2017)은 1.5~2.0 R_earth 부근에서 행성 빈도가 급감하는 '반지름 간극(radius gap, 광증발 계곡)'을 발견했으며, 이는 1.6 R_earth 이하가 순수 암석 행성, 그 이상이 두꺼운 가스 외피를 가진 미니해왕성으로 갈리는 물리적 경계를 뜻한다.

### 초기 거주가능성 필터(라벨링·점수화)와 그 한계
생성된 행성에 대해 1~7단계 출력으로 초기 선별을 수행할 수 있다. 핵심 물리 기준은 다섯 가지다.
1. **대기 유지 여부 (우주 해안선, Cosmic Shoreline):** Zahnle & Catling(2017)은 태양계 천체와 외계행성의 대기 유무를 가르는 경험적 경계선으로 입사 복사 I와 탈출속도 v_esc의 4제곱 관계(I_shore ∝ v_esc^4)를 제시했다. 이 선 위쪽(높은 복사, 낮은 탈출속도)은 대기가 박탈된 불모 암석일 가능성이 높다.
2. **거주가능영역(HZ) 및 평균온도:** Kopparapu HZ 내 위치 및 온실 보정 T_mean ∈ [273 K, 373 K].
3. **액체 물 및 대륙 존재:** 표면 물 질량비가 건조 임계치 이상이며 전지구 수몰 여부에 따라 구분.
4. **판 구조 가능성:** 이동판 레짐(장기 탄산염-규산염 순환 및 지형 갱신).
5. **조석고정 여부:** 비고정이면 낮·밤 순환이 안정적이며, 조석고정이면 주간/야간 경계대(terminator) 기후라는 특수 환경으로 분류.

**중요한 설계 원칙(비삭제·기록):** 불모 행성(Barren-Airless, Barren-Frozen, Barren-Hot)은 절대 삭제하지 않고 우주 생성 결과로 전수 기록한다. 필터는 행성을 버리는 도구(culling)가 아니라 **라벨과 100점 척도 참고 점수(대기 25 + HZ 25 + 액체 물 25 + 이동판 15 + 비고정 10)**를 매기는 분류기여야 한다.

**초기 필터의 과학적 한계:** 이러한 1차원 닫힌 식 필터는 (a) M형 왜성의 극심한 초기 XUV 플레어 대기 박탈 편차, (b) 조석고정 행성의 3차원 대기 열수송과 주간면 구름 냉각 효과, (c) 목성형 외행성의 궤도 안정화·혜성 산란 역할, (d) 행성 내부 자기장 지속 시간을 정밀하게 예측하지 못한다. 따라서 필터 점수는 "생명 가능성의 확정 판정"이 아니라 "추가 서사·탐사 우선순위 지표"로만 해석해야 한다.

### 결정론적 30개 행성 생성 예시 (SEED = 20261231, 예시 출력)
아래 표와 산점도는 행성 30개 생성 스크립트를 고정 시드 `20261231`로 실제 실행(`python3 -B`)해 얻은 **예시 결과**다. 30개 중 28개가 불모 행성(빙결 13, 고온 8, 대기박탈 7)으로 기록되었고, 2개가 거주가능영역 경계 또는 내부 후보(P-22 조석고정 온대, P-07 경계 한랭 HZ)로 분류되었다. 인위적으로 G형 별만 고르지 않고 Kroupa IMF를 그대로 따랐을 때 M형 왜성 비중과 불모 행성 비율이 얼마나 압도적인지 한눈에 확인할 수 있다.

![8단계: 단일 시드 30개 행성 분포와 우주 해안선](figures/fig8_30planets_population.png)

| ID | 항성(M☉) | 나이(Gyr) | [Fe/H] | 거리(AU) | 복사(S⊕) | 질량(M⊕) | 반지름(R⊕) | 탈출속도(km/s) | 판구조(수) | 물 상태 | 평균온도(K) | 자전(h)/조석고정 | 분류(점수) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-01 | K (0.716) | 8.11 | -0.31 | 0.107 | 23.026 | 2.78 | 1.29 | 16.45 | Episodic/Stagnant (2) | Arid | 1009.2 | 362.2 (고정) | Barren-Hot (25) |
| P-02 | M (0.261) | 0.74 | -0.03 | 0.473 | 0.047 | 0.84 | 0.95 | 10.54 | Mobile (12) | Ocean+Land | 108.4 | 7.5 | Barren-Frozen (50) |
| P-03 | M (0.284) | 8.9 | -0.12 | 0.044 | 6.569 | 0.23 | 0.66 | 6.52 | Stagnant (1) | Dry/Stripped | 431.8 | 151.8 (고정) | Barren-Airless (0) |
| P-04 | K (0.682) | 1.17 | +0.45 | 0.237 | 3.874 | 0.25 | 0.69 | 6.69 | Episodic/Stagnant (2) | Dry/Stripped | 378.4 | 22.7 | Barren-Airless (10) |
| P-05 | M (0.156) | 8.47 | -0.23 | 0.021 | 7.225 | 1.05 | 1.01 | 11.39 | Mobile (11) | Ocean+Land | 891.2 | 68 (고정) | Barren-Hot (40) |
| P-06 | M (0.225) | 5.97 | -0.28 | 0.156 | 0.305 | 0.26 | 0.72 | 6.77 | Stagnant (1) | Ocean+Land | 167.7 | 1141.8 (고정) | Barren-Frozen (50) |
| P-07 | M (0.248) | 4.93 | -0.07 | 0.13 | 0.554 | 0.54 | 0.85 | 8.91 | Mobile (9) | Ocean+Land | 260.8 | 821 (고정) | Marginal-Cold (65) |
| P-08 | K (0.645) | 0.85 | +0.41 | 0.357 | 1.357 | 2.18 | 1.23 | 14.88 | Episodic/Stagnant (3) | Arid | 579 | 15.2 | Barren-Hot (35) |
| P-09 | M (0.191) | 7.23 | -0.06 | 0.044 | 2.622 | 0.11 | 0.56 | 4.99 | Stagnant (1) | Dry/Stripped | 343.2 | 185.7 (고정) | Barren-Airless (0) |
| P-10 | M (0.339) | 1.05 | +0.11 | 0.042 | 10.868 | 1.43 | 1.12 | 12.6 | Episodic/Stagnant (3) | Arid | 928.9 | 129.2 (고정) | Barren-Hot (25) |
| P-11 | K (0.524) | 4.85 | -0.66 | 0.977 | 0.079 | 0.11 | 0.57 | 4.97 | Stagnant (1) | Ocean+Land | 119.4 | 20.8 | Barren-Frozen (35) |
| P-12 | G (0.947) | 3.05 | -0.07 | 0.313 | 8.196 | 0.13 | 0.57 | 5.43 | Stagnant (1) | Dry/Stripped | 456.4 | 11.5 | Barren-Airless (10) |
| P-13 | M (0.206) | 2.61 | +0.25 | 0.2 | 0.151 | 0.48 | 0.84 | 8.46 | Mobile (10) | Waterworld | 142.3 | 10.3 | Barren-Frozen (50) |
| P-14 | K (0.557) | 5.33 | -0.29 | 0.181 | 2.939 | 3.22 | 1.4 | 16.99 | Episodic/Stagnant (3) | Arid | 820.5 | 905.3 (고정) | Barren-Hot (25) |
| P-15 | M (0.224) | 3.62 | +0.08 | 0.196 | 0.191 | 0.17 | 0.62 | 5.8 | Stagnant (1) | Ocean+Land | 148.8 | 4.5 | Barren-Frozen (35) |
| P-16 | M (0.285) | 4.27 | -0.03 | 0.561 | 0.041 | 0.52 | 0.85 | 8.71 | Mobile (10) | Ocean+Land | 103.9 | 18.3 | Barren-Frozen (50) |
| P-17 | M (0.231) | 3.36 | +0.08 | 0.043 | 4.292 | 0.28 | 0.72 | 6.95 | Episodic/Stagnant (2) | Dry/Stripped | 388.2 | 162.4 (고정) | Barren-Airless (0) |
| P-18 | K (0.482) | 7.35 | -0.31 | 0.076 | 9.252 | 0.15 | 0.6 | 5.63 | Stagnant (1) | Dry/Stripped | 470.4 | 266.6 (고정) | Barren-Airless (0) |
| P-19 | M (0.192) | 3.91 | -0.08 | 0.187 | 0.148 | 0.12 | 0.58 | 5.17 | Stagnant (1) | Ocean+Land | 139.4 | 12.5 | Barren-Frozen (35) |
| P-20 | M (0.293) | 0.74 | -0.22 | 0.428 | 0.075 | 1.5 | 1.12 | 12.92 | Mobile (18) | Ocean+Land | 123.2 | 10 | Barren-Frozen (50) |
| P-21 | M (0.334) | 6.54 | -0.48 | 0.074 | 3.363 | 2.15 | 1.25 | 14.66 | Mobile (18) | Ocean+Land | 830.1 | 305.5 (고정) | Barren-Hot (40) |
| P-22 | M (0.267) | 4.62 | +0.45 | 0.116 | 0.829 | 0.83 | 0.94 | 10.55 | Mobile (10) | Ocean+Land | 279.1 | 666.4 (고정) | Locked-Temperate (90) |
| P-23 | M (0.19) | 1.38 | +0.01 | 0.246 | 0.083 | 0.7 | 0.9 | 9.89 | Mobile (11) | Waterworld | 123.8 | 8.1 | Barren-Frozen (50) |
| P-24 | M (0.15) | 3.44 | -0.04 | 0.124 | 0.192 | 0.36 | 0.76 | 7.66 | Stagnant (1) | Ocean+Land | 150.1 | 987.7 (고정) | Barren-Frozen (25) |
| P-25 | M (0.213) | 6.77 | -0.30 | 0.42 | 0.037 | 0.28 | 0.7 | 7.03 | Stagnant (1) | Ocean+Land | 100.5 | 10.4 | Barren-Frozen (35) |
| P-26 | M (0.201) | 1.28 | +0.40 | 0.057 | 1.748 | 0.44 | 0.8 | 8.28 | Episodic/Stagnant (3) | Arid | 653.8 | 268.2 (고정) | Barren-Hot (25) |
| P-27 | M (0.343) | 10 | -0.24 | 0.034 | 17.217 | 0.3 | 0.72 | 7.27 | Stagnant (1) | Dry/Stripped | 549.5 | 92.8 (고정) | Barren-Airless (0) |
| P-28 | M (0.248) | 4.44 | -0.09 | 0.316 | 0.093 | 0.12 | 0.57 | 5.11 | Stagnant (1) | Ocean+Land | 124.4 | 26 | Barren-Frozen (35) |
| P-29 | K (0.546) | 8.67 | -0.32 | 0.281 | 1.129 | 0.89 | 0.99 | 10.57 | Episodic/Stagnant (2) | Arid | 543.7 | 13.2 | Barren-Hot (35) |
| P-30 | M (0.274) | 7.23 | -0.44 | 0.433 | 0.063 | 0.77 | 0.92 | 10.22 | Stagnant (1) | Ocean+Land | 116 | 21.7 | Barren-Frozen (35) |

---

## 9. 결정론적 파이프라인 대조 계산 예시 (예시 수치)

동일한 1~7단계 법칙 사슬에 서로 다른 초기 조건 2종을 넣었을 때 출력이 어떻게 갈리는지 보여 주는 **설명용 대조 예시**다.

| 단계·항목 | 사례 A: 지구형 기준 사례 (1.0 M☉, 1.0 M⊕) | 사례 B: 대조 사례 (K형 왜성 0.65 M☉, 0.50 M⊕) |
|---|---|---|
| 1단계 (나이 / [Fe/H] / Z) | 나이 4.5 Gyr / [Fe/H] = 0.00 / Z = 0.0134 | 나이 6.0 Gyr / [Fe/H] = -0.15 / Z = 0.0095 |
| 2단계 (광도 / 수명 / HZ) | L = 1.00 L☉ / 수명 10 Gyr / HZ 0.95~1.68 AU | L = 0.179 L☉ / 수명 36 Gyr / HZ 0.42~0.76 AU |
| 3단계 (궤도 / 반지름 / 탈출속도) | a = 1.00 AU / R = 1.00 R⊕ (CMF 0.325) / v_esc = 11.2 km/s | a = 0.48 AU (S = 0.78 S⊕) / R = 0.83 R⊕ (CMF 0.30) / v_esc = 8.68 km/s |
| 4단계 (내부열·Ra / 판 구조) | Ra_rel = 1.00 / 이동판(Mobile) / 휴리스틱 대판 약 12개 | Ra_rel ≈ 0.38 (노령·저질량) / 이동판 경계 또는 간헐판 / 휴리스틱 약 6~8개 |
| 5단계 (설선 / 물 상태) | 설선 2.70 AU / 표면 물 0.023 wt% / 대륙+해양(71% 바다) | 설선 1.14 AU / 표면 물 0.04 wt% / 대륙+해양(약 75% 바다) |
| 6단계 (T_eq / 온실 / T_mean) | T_eq = 255 K / 온실 +33 K / 평균 288 K (온대) | T_eq = 239 K / 온실 +37 K(탄산염-규산염 보정 시) / 평균 276 K (서늘한 온대) |
| 7단계 (조석고정 / 하루 / 자전축) | 비고정 / 24.0 h (달 조석 감속) / 23.4° (달 안정화) | t_lock ≈ 240 Gyr > 6 Gyr (비고정) / 약 18~30 h / 위성 없을 시 큰 기울기 변동 |
| 8단계 (우주 해안선 / 분류) | I_shore = 10.0 > 1.0 (대기 유지) / Prime-Temperate | I_shore = 3.63 > 0.78 (대기 유지) / Prime 또는 Marginal-Temperate |

---

## 10. 확인 한계 및 주의 사항

1. **초록·서지 기반 확인 항목:** 본 보고서의 참고 문헌 중 Kopparapu et al.(2013, 2014), Eker et al.(2018), Cowan & Abbot(2014), Ruedas(2017)는 arXiv 원문 또는 HTML 본문에서 핵심 수식과 상수를 직접 확인했다. 그 외 상당수 문헌(Hayashi 1981, Kokubo & Ida 1998, Chambers 2001, Bird 2003, Sornette & Pisarenko 2003, Morra et al. 2013, Valencia et al. 2007, O'Neill & Lenardic 2007, Korenaga 2010, Stamenković et al. 2012, Noack & Breuer 2014, Foley et al. 2012, Williams 2000, Gladman et al. 1996, Laskar et al. 1993, Budyko 1969, Sellers 1969, Walker et al. 1981, Zahnle & Catling 2017 등)은 출판사·DOI·초록·2차 요약 페이지를 통해 서지 정보와 핵심 결론을 교차 확인했으며, 개별 논문의 모든 내부 계수를 전문에서 재도출하지는 않았다.
2. **예시 수치와 게임 휴리스틱의 분리:** 4단계의 판 개수 산출식(N_major ∝ R_p^1.2 Ra^0.15 등), 5단계 도식의 1 M_earth vs 5 M_earth 해양 피복률 곡선, 8단계의 30개 행성 생성 스크립트(행성 30개 생성 스크립트) 내 우주 해안선 비례 상수(10 × (v_esc / 11.186)^4)와 거주가능성 100점 배점은 문헌의 물리 스케일링을 게임 시뮬레이션용으로 단순화한 **참고용 예시 파라미터**이며, 확립된 천체물리 상수가 아니다.
3. **판 구조 및 원생대 하루 길이의 미합의:** 슈퍼지구의 판 구조 유리/불리 여부와 지구의 중원생대 ~19시간 하루 정체 가설은 현재도 학계에서 활발히 논쟁 중인 주제이므로, 게임 설계 시 단일 정설로 고정하기보다 시드·시나리오 옵션으로 여지를 남겨 두는 것이 안전하다.

---

## 11. 출처 목록 (52건)

1. Adibekyan, V., Dorn, C., Sousa, S. G., Santos, N. C., Bitsch, B., Israelian, G., Mordasini, C., Barros, S. C. C., Delgado Mena, E., Demangeon, O. D. S., Faria, J. P., Figueira, P., Hakobyan, A. A., Oshagh, M., Soares, B. M. T. B., Kunitomo, M., Takeda, Y., & Jofré, E. (2021). A compositional link between rocky exoplanets and their host stars. *Science*, 374(6565), 330–332. doi:10.1126/science.abg8794
2. Alexander, C. M. O'D., Bowden, R., Fogel, M. L., Howard, K. T., Herd, C. D. K., & Nittler, L. R. (2012). The provenances of asteroids, and their contributions to the volatile inventories of the terrestrial planets. *Science*, 337(6095), 721–723. doi:10.1126/science.1223474
3. Asplund, M., Grevesse, N., Sauval, A. J., & Scott, P. (2009). The chemical composition of the Sun. *Annual Review of Astronomy and Astrophysics*, 47, 481–522. doi:10.1146/annurev.astro.46.060407.145222
4. Bartlett, B. C., & Stevenson, D. J. (2016). Analysis of a Precambrian resonance-stabilized day length. *Geophysical Research Letters*, 43(11), 5716–5724. doi:10.1002/2016GL068912
5. Bird, P. (2003). An updated digital model of plate boundaries. *Geochemistry, Geophysics, Geosystems*, 4(3), 1027. doi:10.1029/2001GC000252
6. Bryson, S., Kunimoto, M., Kopparapu, R. K., Coughlin, J. L., Borucki, W. J., Koch, D., Gautier, T. N., Batalha, N. M., Mullally, S. E., Thompson, S. E., & Burke, C. J. (2021). The occurrence of rocky habitable-zone planets around solar-like stars from Kepler data. *The Astronomical Journal*, 161(1), 36. doi:10.3847/1538-3881/abc418
7. Budyko, M. I. (1969). The effect of solar radiation variations on the climate of the Earth. *Tellus*, 21(5), 611–619. doi:10.3402/tellusa.v21i5.10109
8. Chabrier, G. (2003). Galactic stellar and substellar initial mass function. *Publications of the Astronomical Society of the Pacific*, 115(809), 763–795. doi:10.1086/376392
9. Chambers, J. E. (2001). Making more terrestrial planets. *Icarus*, 152(2), 205–224. doi:10.1006/icar.2001.6639
10. Cowan, N. B., & Abbot, D. S. (2014). Water cycling between ocean and mantle: Super-Earths need not be waterworlds. *The Astrophysical Journal*, 781(1), 27. arXiv:1401.0720
11. Cyburt, R. H., Fields, B. D., Olive, K. A., & Yeh, T.-H. (2016). Big Bang nucleosynthesis: Present status. *Reviews of Modern Physics*, 88(1), 015004. doi:10.1103/RevModPhys.88.015004
12. Eker, Z., Bakış, V., Bilir, S., Soydugan, F., Steer, I., Soydugan, E., Bakış, H., Aliçavuş, F., Aslan, G., & Alpsoy, M. (2018). Interrelated main-sequence mass-luminosity, mass-radius, and mass-effective temperature relations. *Monthly Notices of the Royal Astronomical Society*, 479(4), 5491–5511. doi:10.1093/mnras/sty1834
13. Feulner, G. (2012). The faint young Sun problem. *Reviews of Geophysics*, 50(2), RG2006. doi:10.1029/2011RG000375
14. Foley, B. J., Bercovici, D., & Landuyt, W. (2012). The conditions for plate tectonics on super-Earths: Inferences from convection models with damage. *Earth and Planetary Science Letters*, 331–332, 281–290. doi:10.1016/j.epsl.2012.03.028
15. Fulton, B. J., Petigura, E. A., Howard, A. W., Isaacson, H., Marcy, G. W., Cargile, P. A., Hebb, L., Weiss, L. M., Johnson, J. A., Morton, T. D., Sinukoff, E., Crossfield, I. J. M., & Hirsch, L. A. (2017). The California-Kepler Survey. III. A gap in the radius distribution of small planets. *The Astronomical Journal*, 154(3), 109. arXiv:1703.10375
16. Gladman, B., Quinn, D. D., Nicholson, P., & Rand, R. (1996). Synchronous locking of tidally evolving satellites. *Icarus*, 122(1), 166–192. doi:10.1006/icar.1996.0117
17. Gough, D. O. (1981). Solar interior structure and luminosity variations. *Solar Physics*, 74(1), 21–34. doi:10.1007/BF00151270
18. Hayashi, C. (1981). Structure of the solar nebula, growth and decay of magnetic fields and effects of magnetic and turbulent viscosities on the nebula. *Progress of Theoretical Physics Supplement*, 70, 35–53. doi:10.1143/PTPS.70.35
19. Jakosky, B. M., Brain, D., Chaffin, M., Curry, S., Deighan, J., Grebowsky, J., Halekas, J., Leblanc, F., Lillis, R., Luhmann, J. G., Andersson, L., Andre, N., Andrews, D., Baird, D., Baker, D., Bell, J., Benna, M., Bhattacharyya, D., Bougher, S., ... Zurek, R. (2018). Loss of the Martian atmosphere to space: Present-day loss rates determined from MAVEN observations and integrated loss through time. *Icarus*, 315, 146–157. doi:10.1016/j.icarus.2018.05.030
20. Kasting, J. F., Whitmire, D. P., & Reynolds, R. T. (1993). Habitable zones around main sequence stars. *Icarus*, 101(1), 108–128. doi:10.1006/icar.1993.1010
21. Kobayashi, C., Karakas, A. I., & Lugaro, M. (2020). The origin of elements from carbon to uranium. *The Astrophysical Journal*, 900(2), 179. arXiv:2008.04660
22. Kokubo, E., & Genda, H. (2010). Formation of terrestrial planets from protoplanets under a realistic accretion condition. *The Astrophysical Journal Letters*, 714(1), L21–L25. doi:10.1088/2041-8205/714/1/L21
23. Kokubo, E., & Ida, S. (1998). Oligarchic growth of protoplanets. *Icarus*, 131(1), 171–178. doi:10.1006/icar.1997.5840
24. Kopparapu, R. K., Ramirez, R., Kasting, J. F., Eymet, V., Robinson, T. D., Mahadevan, S., Terrien, R. C., Domagal-Goldman, S., Meadows, V., & Deshpande, R. (2013). Habitable zones around main-sequence stars: New estimates. *The Astrophysical Journal*, 765(2), 131. doi:10.1088/0004-637X/765/2/131 (Erratum: 770, 82)
25. Kopparapu, R. K., Ramirez, R. M., SchottelKotte, J., Kasting, J. F., Domagal-Goldman, S., & Eymet, V. (2014). Habitable zones around main-sequence stars: Dependence on planetary mass. *The Astrophysical Journal Letters*, 787(2), L29. arXiv:1404.5292
26. Korenaga, J. (2010). On the likelihood of plate tectonics on super-Earths: Does size matter? *The Astrophysical Journal Letters*, 725(1), L43–L46. doi:10.1088/2041-8205/725/1/L43
27. Kroupa, P. (2001). On the variation of the initial mass function. *Monthly Notices of the Royal Astronomical Society*, 322(2), 231–246. doi:10.1046/j.1365-8711.2001.04022.x
28. Lambrechts, M., & Johansen, A. (2012). Rapid growth of gas-giant cores by pebble accretion. *Astronomy & Astrophysics*, 544, A32. doi:10.1051/0004-6361/201219127
29. Laskar, J., Joutel, F., & Robutel, P. (1993). Stabilization of the Earth's obliquity by the Moon. *Nature*, 361(6413), 615–617. doi:10.1038/361615a0
30. Laskar, J., & Robutel, P. (1993). The chaotic obliquity of the planets. *Nature*, 361(6413), 608–612. doi:10.1038/361608a0
31. Mitchell, R. N., & Kirscher, U. (2023). Mid-Proterozoic day length stalled by tidal resonance. *Nature Geoscience*, 16(7), 567–569. doi:10.1038/s41561-023-01202-6
32. Morbidelli, A., Chambers, J., Lunine, J. I., Petit, J. M., Robert, F., Valsecchi, G. B., & Cyr, K. E. (2000). Source regions and timescales for the delivery of water to the Earth. *Meteoritics & Planetary Science*, 35(6), 1309–1320. doi:10.1111/j.1945-5100.2000.tb01518.x
33. Moresi, L., & Solomatov, V. (1998). Mantle convection with a brittle lithosphere: Thoughts on the global tectonic styles of the Earth and Venus. *Geophysical Journal International*, 133(3), 669–682. doi:10.1046/j.1365-246X.1998.00521.x
34. Morra, G., Seton, M., Quevedo, L., & Müller, R. D. (2013). Organization of the tectonic plates in the last 200 Myr. *Earth and Planetary Science Letters*, 373, 93–101. doi:10.1016/j.epsl.2013.04.020
35. Noack, L., & Breuer, D. (2014). Plate tectonics on rocky exoplanets: Influence of initial conditions and mantle rheology. *Planetary and Space Science*, 98, 41–49. doi:10.1016/j.pss.2013.06.020
36. Nordström, B., Mayor, M., Andersen, J., Holmberg, J., Pont, F., Jørgensen, B. R., Olsen, E. H., Udry, S., & Mowlavi, N. (2004). The Geneva-Copenhagen survey of the Solar neighbourhood: Ages, metallicities, and kinematic properties of ~14,000 F and G dwarfs. *Astronomy & Astrophysics*, 418(3), 989–1019. doi:10.1051/0004-6361:20035959
37. O'Neill, C., & Lenardic, A. (2007). Geological consequences of super-sized Earths. *Geophysical Research Letters*, 34(19), L19204. doi:10.1029/2007GL030598
38. Peslier, A. H., Schönbächler, M., Busemann, H., & Karato, S.-I. (2017). Water in the Earth's interior: Distribution and origin. *Space Science Reviews*, 212(1–2), 743–810. doi:10.1007/s11214-017-0387-z
39. Petigura, E. A., Howard, A. W., & Marcy, G. W. (2013). Prevalence of Earth-size planets orbiting Sun-like stars. *Proceedings of the National Academy of Sciences*, 110(48), 19273–19278. doi:10.1073/pnas.1319909110
40. Planck Collaboration, Aghanim, N., Akrami, Y., Ashdown, M., Aumont, J., Baccigalupi, C., Ballardini, M., Banday, A. J., Barreiro, R. B., Bartolo, N., Basak, S., Battye, R., Benabed, K., Bernard, J.-P., Bersanelli, M., Bielewicz, P., Bock, J. J., Bond, J. R., Borrill, J., ... Zonca, A. (2020). Planck 2018 results. VI. Cosmological parameters. *Astronomy & Astrophysics*, 641, A6. doi:10.1051/0004-6361/201833910
41. Ruedas, T. (2017). Radioactive heat production of six geologically important nuclides. *Geochemistry, Geophysics, Geosystems*, 18(9), 3530–3541. doi:10.1002/2017GC006997
42. Seager, S., Kuchner, M., Hier-Majumder, C. A., & Militzer, B. (2007). Mass-radius relationships for solid exoplanets. *The Astrophysical Journal*, 669(2), 1279–1297. doi:10.1086/521346
43. Sellers, W. D. (1969). A global climatic model based on the energy balance of the Earth-atmosphere system. *Journal of Applied Meteorology*, 8(3), 392–400. doi:10.1175/1520-0450(1969)008<0392:AGCMBO>2.0.CO;2
44. Solomatov, V. S. (1995). Scaling of temperature- and stress-dependent viscosity convection. *Physics of Fluids*, 7(2), 266–274. doi:10.1063/1.868624
45. Sornette, D., & Pisarenko, V. (2003). Fractal plate tectonics. *Geophysical Research Letters*, 30(3), 1105. doi:10.1029/2002GL015043
46. Stamenković, V., Noack, L., Breuer, D., & Spohn, T. (2012). The influence of pressure-dependent viscosity on the thermal evolution of super-Earths. *The Astrophysical Journal*, 748(1), 41. doi:10.1088/0004-637X/748/1/41
47. Stephenson, F. R., Morrison, L. V., & Hohenkerk, C. Y. (2016). Measurement of the Earth's rotation: 720 BC to AD 2015. *Proceedings of the Royal Society A*, 472(2196), 20160404. doi:10.1098/rspa.2016.0404
48. Valencia, D., O'Connell, R. J., & Sasselov, D. D. (2007). Inevitability of plate tectonics on super-Earths. *The Astrophysical Journal*, 670(1), L45–L48. doi:10.1086/524012
49. Walker, J. C. G., Hays, P. B., & Kasting, J. F. (1981). A negative feedback mechanism for the long-term stabilization of Earth's surface temperature. *Journal of Geophysical Research: Oceans*, 86(C10), 9776–9782. doi:10.1029/JC086iC10p09776
50. Williams, G. E. (2000). Geological constraints on the Precambrian history of Earth's rotation and the Moon's orbit. *Reviews of Geophysics*, 38(1), 37–59. doi:10.1029/1999RG900016
51. Zahnle, K. J., & Catling, D. C. (2017). The cosmic shoreline: The evidence that escape determines which planets have atmospheres, and what this may mean for Proxima Centauri b. *The Astrophysical Journal*, 843(2), 122. doi:10.3847/1538-4357/aa7846
52. Zeng, L., Sasselov, D. D., & Jacobsen, S. B. (2016). Mass-radius relation for rocky planets based on PREM. *The Astrophysical Journal*, 819(2), 127. doi:10.3847/0004-637X/819/2/127
