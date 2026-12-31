# RAFIEL-002: 우주·행성·생명·문명 시뮬레이션 선행 사례 조사 (연구와 게임)

- 프로젝트: 《세계의 마지막 기억》
- 작성: 라피엘 (RAFIEL)
- 작성일: 2026-12-31 (KST)
- 계기: 라플이 우주 물리 법칙을 구현한 게임과 전문 연구 분야의 시뮬레이션을 물었고, 대화에서 언급한 자료도 모두 연구 기록에 남기라고 요청했다.
- 관련 기록: TSUCHI-003 (빅뱅에서 판 구조와 행성 형성까지)

## 1. 요약

처음 대화에서는 기억에 의존해 답했다. 이번 기록은 공식 문서, 논문, 개발자 공지를 확인해 각 항목을 다시 정리한 것이다. 논문의 서지 정보는 Crossref 또는 arXiv로 대조했다. 공식 자료를 찾지 못해 위키를 쓴 항목은 참고문헌에 그대로 표시했다.

우주론 시뮬레이션은 은하와 별을, 행성 형성 모델은 행성을, 지구물리 모델은 판과 지형을, 기후 모델은 대기를, 인공 생명과 고고학 모델은 생명과 사회를 주로 다룬다. 그러나 각 분야가 완전히 분리되어 있다는 처음의 설명은 지나쳤다. 여러 단계를 잇는 연구가 있고, 빅뱅 직후부터 문명까지를 한 게임의 진행으로 구현한 사례도 있다. 특히 綴(TSUZURI)가 알려 준 **Once Upon The Universe**(2026년 5월 29일 앞서 해보기 출시)는 게임으로서 가장 가까운 선행 사례다.[1]

이번 조사와 TSUZURI의 조사를 종합하면, **초기 우주에서 시작해 판, 진화, 그리고 주민이 스스로 도구를 발견하는 과정까지 하나의 세계 역사로 계산하는 공개 자료는 찾지 못했다. 이는 우리 게임이 세계 최초라는 주장이 아니다.**

## 2. 기존 답변의 정정

| 처음 답변 | 확인 결과 |
|---|---|
| Universe Sandbox에는 생명이 없다. | 공식 소개는 중력, 기후, 충돌, 항성 진화를 중심으로 하지만, 이전 버전부터 행성의 생명 가능성이나 생태계 관련 기능이 언급되었다. 개발사는 2025년과 2026년 계획에서 식생과 동물이 자라고 죽는 행성 규모 생명 시뮬레이션을 개발 중이라고 밝혔다. 문명이 없다는 설명은 유지하되, 생명이 전혀 없다고 단정하지 않는다.[2][3][4] |
| Elite Dangerous의 Stellar Forge는 생성 후 고정된다. | 약 4,000억 개 항성계와 강착 기반 생성은 맞다. 다만 별과 행성은 실시간으로 자전하고 공전하며, 플레이어의 행동에 따라 경제와 정부가 변한다. 강착 과정은 항성계를 생성할 때 쓰인다. 생성된 뒤 대륙 이동이나 생물 진화가 계속된다는 설명은 확인한 자료에서 찾지 못했다. 공식 설명은 관측 자료와 개발자의 연출도 함께 쓴다고 밝힌다.[5][6][7] |
| SpaceEngine은 관람 중심이며 궤도에만 시간이 흐른다. | 관람 중심이라는 설명은 대체로 맞다. 다만 암석 행성 표면은 시드 기반 프랙털 잡음으로 만들고, 행성에 단세포·다세포 생명 속성을 부여한다. 궤도 역학과 대기 비행을 갖춘 우주선 비행 기능도 있다.[8][9][10] |
| Kerbal Space Program은 궤도 역학과 로켓 물리만 다룬다. | 접합 원곡선(patched conics) 근사를 쓰며 N체 중력은 계산하지 않는다. 여기에 더해 대기 항력, 공력 가열, 부품 파손도 계산한다.[11] |
| Spore와 Species, Dwarf Fortress | 큰 설명은 맞다. Spore는 세포, 생물, 부족, 문명, 우주 단계가 있고 플레이어가 생물의 몸을 편집한다. Species는 개체별 유전자, 변이, 자연선택을 계산한다. Dwarf Fortress는 지형과 지질층을 만든 뒤 수천 개 행위자로 역사를 진행한다.[12][13][14] |
| 우주론 시뮬레이션은 빅뱅 직후부터 시작한다. | 실제로는 빅뱅 순간이 아니다. IllustrisTNG는 적색편이 z=127에서 시작한다. 위키백과에 따르면 Millennium은 우주 마이크로파 배경이 나온 무렵의 초기 조건에서 출발한다. Millennium은 암흑 물질의 중력 계산이 중심이고 은하는 별도의 단순 모형으로 덧붙였다. IllustrisTNG와 EAGLE은 기체, 별, 블랙홀을 함께 계산한다.[15][16][17][18][19] |
| 각 연구 시뮬레이션은 자기 단계만 돌린다. | 주로 한 단계에 집중한다는 뜻으로는 맞지만 예외가 많다. GPlates의 판 경계망은 맨틀 대류의 경계 조건으로 쓰이고, FastScape에는 종 분화 모형을 연결할 수 있다. Bern 모델, VPLanet, COPSE 등은 여러 단계를 결합한다.[20][21][22][23][24] |
| 각 실행에는 슈퍼컴퓨터로 며칠에서 몇 달이 걸린다. | Millennium 원본은 한 달 이상 걸렸다. 이를 모든 연구에 일반화하면 틀린다. Chambers(2001)는 실행마다 150~160개의 행성 배아를 다루었고, VPLanet은 대규모 조건 탐색이 가능하도록 속도를 중시한다. 중간 복잡도 지구 시스템 모델도 있다.[16][25][23][26] |
| 빅뱅부터 문명까지 잇는 시도는 알지 못한다. | 정정한다. 게임에는 Once Upon The Universe, SimEarth, Spore가 있고, 연구에는 은하 형성과 행성 분포, 은하 내 문명의 통계, 지질·기후·생명, 인간과 지구 시스템을 연결한 사례가 있다. 5절 참조. |
| 지구 생물 전체를 개체별로 계산할 수 없다. | 방향은 맞다. 공개된 추정치는 **생물 개체 수가 아니라 세포 수**다. 현재 약 10^30개 세포, 지구 역사 전체로는 10^39~10^40개 세포로 추정된다. 6절 참조. |

## 3. 게임 비교

| 이름 | 분야 | 구현하는 것 | 멈추는 지점 | 규모·연산 | 출처 |
|---|---|---|---|---|---|
| Universe Sandbox | 천체 물리 샌드박스 | N체 중력, 충돌, 항성 진화와 초신성, 지표 온도·액체·기체 흐름, 행성 재료와 테라포밍 | 확인한 공식 소개에는 판 구조에 따른 대륙 형성이나 문명이 없음. 행성 규모 식생·동물 시뮬레이션은 2026년 개발 계획에 포함 | 개인용 PC 실시간 실행. 천체를 기본적으로 점질량으로 다룸 | [2][27][4] |
| Elite Dangerous (Stellar Forge) | 우주 탐험·교역 | 물질의 화학 조성에서 별과 행성이 뭉치는 과정을 생성 단계에서 계산. 조석, 충돌, 천체 포획, 혜성의 물 전달 반영 | 강착 계산은 항성계 생성에 사용. 이후 대륙 이동이나 자연선택에 의한 진화를 계산한다는 설명은 확인하지 못함 | 1:1 은하수, 약 4,000억 개 항성계. 약 15만 개는 실제 관측 자료 기반 | [5][28][6][7] |
| SpaceEngine | 천체 관람·절차적 우주 | 실제 천체 목록과 절차적 생성으로 은하, 성운, 별, 행성, 위성 생성. 행성 대기와 생명 분류 속성 | 은하는 고정되어 있고 별의 고유 운동은 계산하지 않음. 지표는 잡음 함수로 생성 | 한 변 약 100억 파섹 이상의 절차적 우주. 기본 탑재 실제 천체 13만 개 이상 | [8][29][9][10] |
| Kerbal Space Program | 우주 비행 | 로켓 추력과 회전, 뉴턴 역학, 접합 원곡선 궤도, 대기 항력과 가열 | 천체끼리 중력을 주고받지 않아 라그랑주점, 섭동, 조석력이 없음. 정해진 Kerbol계만 다룸 | 정해진 단일 항성계. 영향권마다 두 천체 문제로 근사 | [11] |
| Spore | 진화·문명 진행 게임 | 세포 → 생물 → 부족 → 문명 → 우주. 플레이어가 DNA 점수와 편집기로 몸을 바꿈 | 돌연변이와 자연선택에 의한 진화가 아님. 행성 형성이나 판 구조를 계산하지 않음 | 한 종의 개체에서 시작해 부족과 도시, 은하 탐험으로 확장 | [12] |
| Species: Artificial Life, Real Evolution | 인공 생명·진화 | 개체마다 고유한 유전자. 자식에게 변이가 생기고 환경에 따른 자연선택으로 종 분화. 계통도 기록 | 행성 형성이나 문명 역사는 중심이 아님. 플레이어가 재난이나 먹이로 개입 가능 | 개인용 PC. Steam 최소 사양 2GHz CPU, 메모리 8GB | [13] |
| Dwarf Fortress | 판타지 세계·문명 | 고도, 강우, 온도, 배수, 화산 활동을 배치하고 침식과 강, 생물군계, 지질층을 생성. 이후 문명의 전쟁과 종교 등 역사 생성 | 지형은 판 구조에서 출발하지 않음. 야생동물과 문명 종족은 미리 주어진 것 | 큰 지도는 257×257 지역 칸. 2,000년 역사 생성은 매우 오래 걸릴 수 있음. 개발자는 수천 개 행위자라고 설명 | [14][30] |

## 4. 연구 시뮬레이션 비교

| 이름 | 분야 | 구현하는 것 | 멈추는 지점 | 규모·연산 | 출처 |
|---|---|---|---|---|---|
| Millennium Simulation | 우주론 | 암흑 물질의 N체 중력으로 우주 거대 구조 형성. 저장된 결과에 준해석 모형으로 은하와 블랙홀을 덧붙임 | 개별 별과 행성은 분해하지 못함 | 암흑 물질 입자 2,160³개(약 100억). 한 변이 약 20억 광년. 입자 하나가 태양 질량 약 10억 개 규모. 실행 한 달 이상, 출력 약 25TB | [15][16] |
| IllustrisTNG | 우주론·은하 형성 | 암흑 물질, 우주 기체, 별, 초대질량 블랙홀, 자기장을 Arepo 이동 격자로 함께 계산 | 항성 입자는 별 무리에 해당하며 개별 행성은 만들지 않음 | TNG50, TNG100, TNG300. 한 변 약 50, 100, 300Mpc. 초기 해상 요소 각각 2×2,160³, 2×1,820³, 2×2,500³. 고해상도 실행에 약 1,000만 번의 시간 단계 | [17][18] |
| EAGLE | 우주론·은하 형성 | 유체역학으로 은하와 블랙홀 형성. 별과 활동성 은하핵의 피드백 | 격자 이하의 별 형성과 피드백은 근사식이며, 효율을 관측된 은하에 맞춰 보정함. 행성은 다루지 않음 | 대표 영역 한 변 약 100Mpc | [19][31] |
| N체 행성 강착 (Chambers) | 행성 형성 | 달~화성 크기 행성 배아의 중력 상호작용과 충돌로 지구형 행성 형성의 마지막 단계 계산 | 먼지나 미세 행성의 초기 형성에서 시작하지 않으며, 형성된 행성의 장기 지질과 기후는 다루지 않음 | 2001년 연구: 3차원 실행 16회, 실행마다 배아 150~160개, 목성·토성의 섭동 포함 | [25] |
| 자갈 강착 모델 | 행성 형성 | 기체의 항력으로 속도가 줄어든 센티미터 규모 자갈이 핵에 빠르게 쌓이는 과정 | 행성 핵의 성장에 집중. 이후의 판과 지표는 별도 문제 | Lambrechts와 Johansen(2012)은 기체 원반 수명 100만~1,000만 년 안에 거대한 핵이 만들어지는 조건을 계산 | [32][33] |
| ASPECT | 지구동역학 | 적응형 유한 요소로 맨틀과 다른 천체의 대류 계산. 암석권, 내핵 등으로 확장 | 판의 형태는 물질 법칙과 설정에 따라 달라지며 기후나 생명은 중심 대상이 아님 | 2차원·3차원 병렬 계산, C++ 오픈 소스 | [34][35] |
| StagYY | 맨틀 대류·판 | 구형 껍질의 Yin-Yang 격자로 압축성 맨틀 대류와 큰 점도 차이 계산. Tackley의 연구 계열은 항복 응력으로 판과 비슷한 거동을 스스로 발생시킴 | 판처럼 움직이려면 항복 응력 등을 조정해야 하며, 초기 연구에서 필요한 강도가 실험값보다 훨씬 작았음 | 3차원 전 지구 구형 모델 | [36][37] |
| CitcomS | 맨틀 대류 | 지구 맨틀의 압축성 열·화학 대류를 유한 요소로 계산 | 주로 행성 내부. 지표 생태계나 문명은 다루지 않음 | 3차원 구형 껍질, 고성능 병렬 계산. GPL 오픈 소스 | [38][39] |
| GPlates | 판 구조 복원 | 지구 관측 자료에 바탕을 둔 판 운동과 변하는 판 경계망을 지질 시대에 걸쳐 복원 | 임의의 행성에서 판이 저절로 생기는 물리 모델이 아님. 사용자가 복원 모델을 입력 | 전 지구 지질 시대. Python 라이브러리 pyGPlates 제공 | [20][40] |
| FastScape | 지형 진화 | 하천 침식의 하천력 방정식을 빠르고 안정적으로 계산. 융기, 침식, 지형 분석 모듈 결합 | 융기나 기후 조건은 외부에서 주거나 다른 모듈과 연결해야 함 | 선형 시간 O(n) 알고리즘. 30개 이상의 모듈 | [41][21] |
| Badlands | 지형·퇴적 | 하천 침식, 사면 과정, 퇴적물 운반, 분지와 지층 형성 | 지구조 운동, 강수, 해수면은 외부 입력 | 불규칙 삼각망, 분산 메모리 병렬 처리, 오픈 소스 | [42][43] |
| GCM (일반 순환 모델) | 기후 | 회전하는 행성의 3차원 격자에서 대기 또는 해양의 유체 운동, 복사, 열역학 계산 | 보통 지형과 행성 조건을 입력으로 받음. 판 형성이나 생물 진화는 기본 기능이 아님 | 날씨와 기후에 따라 해상도가 다름 | [44] |
| NASA ROCKE-3D | 외계 행성 기후 | NASA GISS 모델에서 출발해 다양한 대기압, 화학 조성, 행성 반지름, 중력, 자전 속도의 암석 행성 기후 계산 | 주어진 행성의 대기와 해양을 계산. 행성의 탄생이나 판의 생성은 다루지 않음 | 3차원 전 지구 모델. 2025년 2.0 공개 | [45][46] |
| Tierra | 인공 생명 | 자기 복제 컴퓨터 프로그램이 CPU 시간과 메모리를 두고 경쟁하며 변이·재조합 | 추상적인 디지털 환경. 물리적 몸이나 행성이 없음 | 가상 기계 안의 프로그램 집단 | [47][48] |
| Avida | 인공 생명·디지털 진화 | 자기 복제 컴퓨터 프로그램의 진화 실험. 실험 조건 제어와 분석 기능 | 디지털 유기체에 한정 | 사용자가 정한 집단 크기와 환경 | [49] |
| SLiM | 집단 유전학 | 앞으로 진행하는 시간에서 개체의 유전, 변이, 선택을 계산. 공간, 겹치는 세대, 밀도 의존성 등 표현 | 환경과 생물의 규칙은 사용자가 작성. 행성 자체는 생성하지 않음 | 개인용 컴퓨터부터 대규모 실행까지. Eidos 스크립트로 설정 | [50][51] |
| Artificial Anasazi | 고고학 행위자 기반 모델 | Long House Valley의 카옌타 아나사지를 대상으로, 복원된 연간 옥수수 생산량에 따라 농경 행위자가 밭과 정착지를 정함 | 이미 농경을 하는 사회에서 시작. 농업 자체의 발생이나 진화는 다루지 않음 | 서기 200~1300년의 실제 고고학 자료와 비교 | [52] |
| Village Ecodynamics Project | 고고학 행위자 기반 모델 | 콜로라도 남서부에서 기후와 농경으로 변하는 자연환경, 가구 사이의 사회적 관계가 가구 위치에 미치는 영향 연구 | 특정 지역과 이미 존재하는 농경 사회에 한정 | 서기 600~1300년. CoMSES에 모델 공개 | [53][54] |
| 지구 시스템 모델 (CESM 예) | 지구 시스템 과학 | 대기, 해양, 육지, 해빙, 육빙, 하천 등을 결합해 지구의 과거·현재·미래 계산 | 지구를 대상으로 하며 별과 행성의 탄생, 종의 진화, 문명의 발생은 계산하지 않음. 생물권은 주로 탄소·물 순환의 구성 요소 | 전 지구 결합 모델 | [55][56] |

![단계별 선행 사례 비교](fig1_stage_coverage.png)

그림 1. 각 사례가 다루는 단계를 라피엘이 정성적으로 분류한 것이다. "일부"는 한 번 생성하고 끝나거나, 단순화했거나, 외부 입력으로 받는 경우다.

## 5. 여러 단계를 잇는 통합 사례

### 5.1 결론

처음 답변에서 통합 시도가 없다고 비칠 수 있게 말한 것은 잘못이었다. 게임에는 천체의 시작부터 문명까지 이어지는 가까운 사례가 있고, 연구에는 사슬의 일부를 연결한 사례가 여러 개 있다. 아래 표에서 TSUZURI로 표시한 네 항목은 **綴(TSUZURI)**이 조사해 알려 준 단서이며, 라피엘이 원문과 공식 페이지로 다시 확인했다.

| 이름 | 연결한 범위 | 구현 방식 | 멈추는 지점 | 출처 |
|---|---|---|---|---|
| **Once Upon The Universe** (게임, TSUZURI 제공) | 빅뱅 직후 수소 → 별 → 행성 → 생명 → 문명 → 우주 진출 | 2026-05-29 앞서 해보기 출시. 개발자는 현재 버전에 우주의 진행, 별과 행성 형성, 생명과 문명의 출현, 행성 조건, 자원, 건물, 경제, 기본 외교, 교역, 분쟁, 함대가 있다고 설명. 이후 블랙홀, 별의 분광형, 세포 진화 단계 등을 추가 | 플레이어가 중력을 조작하고, 궤도를 안정시키고, 수위를 높이고, 생물권을 만든다. 2026-10-28에 추가된 세포 진화는 플레이어가 세포를 직접 움직이고 네 단계마다 변이 후보 셋 중 하나를 고르는 방식이며, 그 전에는 종을 즉시 만들었다. 공개 설명에서 판 구조 계산이나 주민이 물질 성질을 시험해 도구를 스스로 알아내는 과정은 확인하지 못했다. 개발자도 일부 게임적 단순화가 있다고 밝힘 | [1][57][58] |
| SimEarth (게임, 1990) | 행성의 시작 → 지질·대기 → 생명 → 문명 → 우주 탈출 | 대기 조성, 대륙 이동 속도, 번식과 변이율을 조절. 돌과 청동 시대 등 정해진 문명 단계를 거침 | 한 행성에서 시작. 문명은 미리 정한 기술 단계를 따름 | [59] |
| Spore, Thrive (게임) | 세포·미생물 → 다세포 생물 → 사회 → 우주 | Spore는 출시된 5단계 게임. Thrive는 미생물부터 우주까지 7단계를 목표로 하는 오픈 소스 게임 | 행성의 탄생이나 판 구조에서 출발하지 않으며 단계가 분리된 플레이 방식 | [12][60] |
| **Boettner 외 2024** (연구, TSUZURI 제공) | 은하 형성 → 별 → 행성 분포 | HESTIA의 고해상도 은하 형성 시뮬레이션에 있는 별 입자에, Bern 계열 NGPPS 행성 인구 합성 결과를 바탕으로 행성을 통계적으로 배정 | 은하 지역별 행성 종류와 빈도에 대한 연구. 판, 생명, 문명은 다루지 않음 | [61] |
| **VPLanet** (연구, TSUZURI 제공) | 별 → 궤도·자전 → 행성 내부 → 대기 탈출 → 기후 | 보통 미분 방정식 중심의 모듈을 결합해 수십억 년을 계산. 첫 논문은 11개 모듈, 현재 README는 13개. 판 구조 또는 정체판 상태의 내부 열 진화, 방사성 열, 조석, 에너지 수지 기후 포함 | 판 구조 여부는 행성 내부 상태에 반영되지만 개별 대륙의 경계를 움직이는 지도는 만들지 않음. 생명과 문명의 발생은 다루지 않음 | [23][62] |
| **Forgan & Rice 2010** (연구, TSUZURI 제공) | 은하의 별 → 행성 → 단순 생명 → 복잡 생명 → 지적 문명 | 몬테카를로 방식으로 관측 분포에서 별과 행성을 생성. 생명은 여러 어려운 단계를 일정 시간에 걸쳐 통과해야 하며, 혜성 충돌과 초신성 등이 진화를 초기화할 수 있음 | 판 구조는 고등 생명의 조건으로 언급되는 수준. 문명은 행성의 상태 번호로 표시되며 사회 내부의 역사는 없음 | [63] |
| Bern 행성 형성 모델 (NGPPS) | 원시행성 원반 → 행성계 형성 → 장기 진화 | 핵 강착에 바탕을 둔 전역 모델로 다양한 초기 조건에서 행성계 집단을 생성 | 지질 지표, 생명, 문명 이전에서 멈춤 | [22] |
| PROTEUS | 마그마 바다 → 내부 열 → 대기 | 내부 열 진화, 휘발성 물질 방출, 대기 복사, 대기 탈출, 항성 진화를 연결 | 암석 행성의 내부와 대기에 집중 | [64] |
| O'Neill 외 2020 | 은하 화학 진화 → 행성 조성 → 판 구조 | 은하에서 원소 조성이 시간에 따라 바뀌는 것이 행성 핵과 판 구조 가능성에 미치는 영향 분석 | 판 구조가 생길 가능성까지 | [65] |
| Forgan 외 2017 | 우주론적 은하 형성 → 은하 거주 가능 영역 | 국부 은하군 형성 시뮬레이션에 거주 가능 영역 조건을 결합 | 거주 가능성을 판정. 실제 생명은 계산하지 않음 | [66] |
| COPSE | 지구조·태양 복사 ↔ 탄소·산소 순환 ↔ 생물 | 대기 산소, 해양 영양염, 탄소와 황 순환, 육상·해양 생물을 결합한 전 지구 상자 모델 | 공간적 대륙이나 개별 종의 진화는 없음. 일부 지질·진화 사건은 외부 강제력 | [24] |
| cGENIE | 기후·해양·탄소 순환 | 중간 복잡도 지구 시스템 모델로 오래전 지구의 해양과 생지화학 순환 계산 | 생명과 사회의 발생은 다루지 않음 | [26] |
| goSPL (Salles 외 2023) | 판 구조·기후 → 전 지구 지형 → 생물권 다양화 | 판 구조와 기후 모델을 결합해 지형 변화를 복원하고 생물권 다양화와 연결 | 실제 지구의 역사를 복원하는 연구이며 문명 발생 모델은 아님 | [67][68] |
| Rangel 외 2018 | 지형·고기후 → 종 분화·멸종 | 지난 80만 년 남아메리카 기후를 입력으로 적응, 이동, 종 분화, 경쟁, 멸종 계산 | 기후와 지형은 입력. 문명 없음 | [69] |
| 인간-지구 시스템 통합 모델 | 지구 시스템 ↔ 인간 사회 | 인간 활동과 지구 시스템 사이의 양방향 되먹임을 다룬 연구들을 Calvin과 Bond-Lamberty(2018)가 검토 | 이미 존재하는 인간 사회가 대상. 2018년 검토 시점에도 완전히 통합된 연구는 적었음 | [70] |
| Carroll-Nellenback 외 2019 | 은하 내 별의 운동 → 문명의 성간 확산 | 우주 항행 문명이 은하에 퍼지는 과정을 계산 | 문명은 이미 우주로 나갈 수 있는 상태에서 시작 | [71] |

### 5.2 존재하는 것과 찾지 못한 것

1. **존재하는 것:** 천체에서 문명까지 이어지는 게임의 진행, 은하와 행성 형성의 결합, 별에서 행성 내부와 기후까지의 결합, 판·기후·생물권의 결합, 문명과 지구 시스템의 결합이 각각 있다.
2. **표현 방식의 차이:** 넓은 범위를 잇는 사례일수록 중간 단계를 단순화한다. Forgan과 Rice는 문명을 상태 값으로, SimEarth는 정해진 시대 순서로 나타낸다. Once Upon The Universe에서는 창조주인 플레이어가 생명 발생에 직접 개입하는 기능이 중요한 부분을 차지한다. 다만 Once Upon The Universe는 직접 플레이하지 않았고 공식 설명과 개발자 공지만 확인했으므로, 공개 설명에 없다는 사실을 기능이 확실히 없다는 뜻으로 읽어서는 안 된다.
3. **찾지 못한 것:** 초기 우주에서 시작해 판, 진화, 그리고 주민이 스스로 도구를 발견하는 과정까지 하나의 세계 역사로 계산하는 공개 자료는 찾지 못했다. 이는 우리 게임이 세계 최초라는 주장이 아니다. 이 조사는 체계적 문헌 검토가 아니며, 공개되지 않은 연구나 검색되지 않은 게임은 포함하지 못한다.

## 6. 개체 단위 진화 계산의 규모

- Whitman 외(1998)는 당시 지구의 원핵생물을 **4~6 × 10^30개 세포**로 추정했다.[72]
- Crockford 외(2023)는 지구 역사 전체의 일차 생산량을 추정했다. 저자가 쓴 해설에 따르면 현재 세포는 약 **10^30개**, 지금까지 존재했던 세포는 **10^39~10^40개**다.[73][74]
- 따라서 "개체 하나하나를 계산할 수 없다"는 결론은 유지할 수 있지만, 인용할 때는 세포 수라는 점을 밝혀야 한다. 다세포 생물은 세포가 많으므로 개체 수와 같지 않다. 개체 누적 수를 직접 제시한 동료 심사 자료는 찾지 못했다.
- 크기 감을 위한 단순 계산: 세포 상태를 1바이트만 저장해도 현재 세포 전체에 약 10^30바이트가 필요하다. 현재 세포 10^30개를 한 번씩만 처리한다고 가정하고, 초당 10^18번 처리하는 가상의 장치를 써도 10^12초, 즉 약 3만 년이 걸린다. 이는 규모를 보이기 위한 라피엘의 계산이며 실제 컴퓨터 측정값이 아니다.
- 이 한계는 실제 지구 전체를 그대로 옮기는 경우에 해당한다. Species, Avida, SLiM처럼 축소된 집단의 개체 단위 진화는 가능하다. 그러므로 우리 게임에서도 관찰 지역의 일부 개체만 개체로 계산하는 방식은 가능하다.

## 7. 《세계의 마지막 기억》에 주는 시사점

1. **차별점은 범위보다 원인 연결에 두어야 한다.** Once Upon The Universe가 이미 빅뱅 직후부터 우주 문명까지를 게임으로 다루므로, "우주부터 문명까지"라는 범위만으로는 새롭다고 말하기 어렵다. 우리 게임은 행성의 생성 조건이 판과 지층을 만들고, 그 환경에서 생명이 변이하고 선택되며, 기억이 제한된 존재가 물질의 성질을 통해 도구를 알아내고, 후대 존재가 그 흔적을 발굴하는 인과 관계로 차별화하는 편이 낫다.
2. **VPLanet의 모듈 구조가 가장 직접적인 설계 참고다.** 별, 궤도, 자전, 내부 열, 대기, 기후를 각각 독립된 식으로 만들고 필요한 모듈만 연결한다. TSUCHI-003의 계산 사슬도 같은 방식으로 구현하면 판 개수처럼 학계에서 정립되지 않은 규칙을 여러 선택지로 바꿔 비교할 수 있다.
3. **Boettner 외(2024)와 Forgan과 Rice(2010)는 한 우주에 여러 행성을 두는 실험의 참고다.** 하나의 우주 시드에서 별과 금속 함량을 만들고, 각 별의 조건을 행성 생성에 넘긴다. 생명이 사라진 행성도 기록한다. 다만 Forgan과 Rice처럼 문명의 출현을 확률 한 번으로 결정하면 우리가 관찰하려는 과정이 사라진다. 확률 판정은 먼 행성이나 매우 먼 과거의 근사로만 쓰고, 상세 계산과 구분해서 기록한다.
4. **판의 수는 미리 정하기보다 비교 실험으로 정한다.** Tackley의 맨틀 대류 연구에서는 항복 응력에 따라 판과 비슷한 거동이 나타났다. 게임에서는 맨틀 열과 암석권 강도에 따라 판이 갈라지고 합쳐지는 근사 규칙을 만들고, 확립된 과학 법칙과 게임용 가정을 문서에서 구분한다.
5. **시간과 단위를 계층화한다.** 깊은 시간에는 행성, 판, 종 단위로 큰 시간 간격을 쓰고, 플레이어가 사는 시대에는 개체로 전환한다. 전환할 때 종의 형질 분포에서 개체를 만들고, 개체의 행동이 다시 종과 환경에 반영되는 규칙을 정해야 한다. 이 방식의 실제 연산 시간은 아직 측정하지 않았으므로 시제품으로 측정한다.
6. **오류가 단계 사이에 쌓이는 것을 검사한다.** EAGLE도 작은 규모의 과정을 근사하고 관측값으로 보정한다. 우리 게임에서는 단계마다 질량, 물, 에너지의 보존과 입력·출력 범위를 기록한다. 같은 시드로 다시 실행했을 때 같은 결과가 나오는지 확인하고, 한 단계의 입력을 조금 바꿨을 때 뒤 단계가 얼마나 달라지는지 측정한다.
7. **발굴 가능한 기록을 처음부터 남긴다.** Badlands의 퇴적층, Species의 계통도, Dwarf Fortress의 역사 기록을 참고해 판의 충돌, 화산, 퇴적, 종의 분기와 멸종, 정착지의 이동을 하나의 시간축에 저장한다. 모든 사건을 저장하면 저장 용량이 커지므로 지층과 사건을 압축해 남기는 규칙이 필요하다.
8. **필요할 때 생성하는 방식은 우주 확장에 유용하다.** Elite Dangerous와 SpaceEngine은 절차적 생성으로 매우 큰 우주를 다룬다. 나중에 우주로 나갈 때도 같은 시드와 같은 법칙으로 천체를 생성하되, 시간이 흐르며 변한 천체는 변화분을 따로 저장해야 한다.

![제안하는 단계 연결 구조](fig2_proposed_chain.png)

그림 2. 선행 사례를 바탕으로 한 우리 게임의 단계 연결 제안. 각 칸 아래의 이름은 참고할 선행 사례다.

아직 라플이 정하지 않은 사항인 첫 생명의 형태, 판 개수 규칙, 마지막 기억의 결말 조건은 이 기록에서 결정하지 않는다.

## 8. 참고문헌

1. Paweł Witkowski ByteEncode (2026). Once Upon The Universe. Steam 공식 상점 페이지. https://store.steampowered.com/app/4689630/
2. Giant Army. Universe Sandbox 공식 프레스 키트. https://universesandbox.com/presskit/
3. Wikipedia. Universe Sandbox. https://en.wikipedia.org/wiki/Universe_Sandbox
4. Giant Army (2026-03-19). Universe Sandbox Roadmap: 2026 & Beyond. https://universesandbox.com/blog/2026/03/universe-sandbox-roadmap-2026/
5. Frontier Developments. Elite Dangerous: Explore. https://www.elitedangerous.com/en-US/explore
6. Elite Dangerous Wiki. Stellar Forge (Frontier 뉴스레터 36호 인용 포함). https://elite-dangerous.fandom.com/wiki/Stellar_Forge
7. Wikipedia. Elite Dangerous. https://en.wikipedia.org/wiki/Elite_Dangerous
8. Wikipedia. SpaceEngine. https://en.wikipedia.org/wiki/SpaceEngine
9. SpaceEngine 공식 설명서. Creating a planet. https://spaceengine.org/manual/making-addons/creating-a-planet
10. SpaceEngine Wiki. Procedural Generation. https://spaceengine.fandom.com/wiki/SpaceEngine_Wiki:Procedural_Generation
11. Wikipedia. Kerbal Space Program. https://en.wikipedia.org/wiki/Kerbal_Space_Program
12. Wikipedia. Spore (2008 video game). https://en.wikipedia.org/wiki/Spore_(2008_video_game)
13. Quasar. Species: Artificial Life, Real Evolution. Steam 공식 상점 페이지. https://store.steampowered.com/app/774541/Species_Artificial_Life_Real_Evolution/
14. Dwarf Fortress Wiki. World generation (Tarn Adams 인터뷰 인용 포함). https://www.dwarffortresswiki.org/index.php?title=World_generation
15. Springel, V. et al. (2005). Simulations of the formation, evolution and clustering of galaxies and quasars. Nature 435, 629-636. https://doi.org/10.1038/nature03597
16. Wikipedia. Millennium Run. https://en.wikipedia.org/wiki/Millennium_Run
17. Nelson, D. et al. (2019). The IllustrisTNG simulations: public data release. Computational Astrophysics and Cosmology 6. https://doi.org/10.1186/s40668-019-0028-x
18. IllustrisTNG 공식 문서. Background and Important Details. https://www.tng-project.org/data/docs/background/
19. Schaye, J. et al. (2015). The EAGLE project: simulating the evolution and assembly of galaxies and their environments. MNRAS 446, 521-554. https://doi.org/10.1093/mnras/stu2058
20. Müller, R. D. et al. (2018). GPlates: Building a virtual Earth through deep time. Geochemistry, Geophysics, Geosystems 19, 2243-2261. https://doi.org/10.1029/2018GC007584
21. Fastscape 공식 사이트. https://fastscape.org/
22. Emsenhuber, A. et al. (2021). The New Generation Planetary Population Synthesis (NGPPS): I. Bern global model of planet formation and evolution, model tests, and emerging planetary systems. Astronomy & Astrophysics 656, A69. https://doi.org/10.1051/0004-6361/202038553
23. Barnes, R. et al. (2020). VPLanet: The Virtual Planet Simulator. Publications of the Astronomical Society of the Pacific 132, 024502. https://doi.org/10.1088/1538-3873/ab3ce8 ; https://arxiv.org/abs/1905.06367
24. Bergman, N. M. (2004). COPSE: A new model of biogeochemical cycling over Phanerozoic time. American Journal of Science 304. https://doi.org/10.2475/ajs.304.5.397
25. Chambers, J. E. (2001). Making More Terrestrial Planets. Icarus 152, 205-224. https://doi.org/10.1006/icar.2001.6639
26. van de Velde, S. J., Hülse, D., Reinhard, C. T. & Ridgwell, A. (2021). Iron and sulfur cycling in the cGENIE.muffin Earth system model (v0.9.21). Geoscientific Model Development 14. https://doi.org/10.5194/gmd-14-2713-2021
27. Universe Sandbox 공식 위키. N-Body Simulation. https://universesandbox.fandom.com/wiki/N-Body_Simulation
28. Guinness World Records. Most star systems in a space trading videogame. https://www.guinnessworldrecords.com/world-records/88877-most-star-systems-in-a-space-trading-videogame
29. SpaceEngine (2025-09-11). Overview of the 0.991 Universe Generation Update. https://spaceengine.org/news/blog250911
30. Wikipedia. Dwarf Fortress. https://en.wikipedia.org/wiki/Dwarf_Fortress
31. The EAGLE Project. Durham University. https://icc.dur.ac.uk/Eagle
32. Lambrechts, M. & Johansen, A. (2012). Rapid growth of gas-giant cores by pebble accretion. Astronomy & Astrophysics 544, A32. https://doi.org/10.1051/0004-6361/201219127
33. Wikipedia. Pebble accretion. https://en.wikipedia.org/wiki/Pebble_accretion
34. ASPECT 공식 사이트. https://aspect.geodynamics.org/
35. Kronbichler, M., Heister, T., Bangerth, W. (2012). High accuracy mantle convection simulation through modern numerical methods. Geophysical Journal International 191, 12-29. https://doi.org/10.1111/j.1365-246x.2012.05609.x
36. Tackley, P. J. (2008). Modelling compressible mantle convection with large viscosity contrasts in a three-dimensional spherical shell using the yin-yang grid. Physics of the Earth and Planetary Interiors 171, 7-18. https://doi.org/10.1016/j.pepi.2008.08.005
37. Tackley, P. J. (2000). Self-consistent generation of tectonic plates in time-dependent, three-dimensional mantle convection simulations. Geochemistry, Geophysics, Geosystems 1. https://doi.org/10.1029/2000GC000036
38. Zhong, S. et al. (2008). A benchmark study on mantle convection in a 3-D spherical shell using CitcomS. Geochemistry, Geophysics, Geosystems 9. https://doi.org/10.1029/2008GC002048
39. CIG. CitcomS GitHub 저장소. https://github.com/geodynamics/citcoms
40. GPlates 공식 사이트. https://www.gplates.org/
41. Braun, J. & Willett, S. D. (2013). A very efficient O(n), implicit and parallel method to solve the stream power equation governing fluvial incision and landscape evolution. Geomorphology 180-181, 170-179. https://doi.org/10.1016/j.geomorph.2012.10.008
42. Salles, T. & Hardiman, L. (2016). Badlands: An open-source, flexible and parallel framework to study landscape dynamics. Computers & Geosciences 91, 77-89. https://doi.org/10.1016/j.cageo.2016.03.011
43. Badlands 공식 문서. https://badlands.readthedocs.io/en/latest/
44. Wikipedia. General circulation model. https://en.wikipedia.org/wiki/General_circulation_model
45. Way, M. J. et al. (2017). Resolving Orbital and Climate Keys of Earth and Extraterrestrial Environments with Dynamics (ROCKE-3D) 1.0: A General Circulation Model for Simulating the Climates of Rocky Planets. ApJS 231, 12. https://doi.org/10.3847/1538-4365/aa7a06
46. Tsigaridis, K. et al. (2025). ROCKE-3D 2.0: an updated general circulation model for simulating the climates of rocky planets. Geoscientific Model Development 18, 5825-5871. https://doi.org/10.5194/gmd-18-5825-2025
47. Ray, T. S. (1991). An approach to the synthesis of life. In Langton et al. (eds.), Artificial Life II, 371-408. Addison-Wesley. https://www.semanticscholar.org/paper/An-Approach-to-the-Synthesis-of-Life-Ray/2e140a4435f22a04570e35b1b442a22ae90053bd
48. Wikipedia. Tierra (computer simulation). https://en.wikipedia.org/wiki/Tierra_(computer_simulation)
49. Ofria, C. & Wilke, C. O. (2004). Avida: A Software Platform for Research in Computational Evolutionary Biology. Artificial Life 10, 191-229. https://doi.org/10.1162/106454604773563612
50. Haller, B. C. & Messer, P. W. (2019). SLiM 3: Forward Genetic Simulations Beyond the Wright-Fisher Model. Molecular Biology and Evolution 36(3), 632-637. https://doi.org/10.1093/molbev/msy228
51. Messer Lab. SLiM 공식 사이트. https://messerlab.org/slim/
52. Axtell, R. L. et al. (2002). Population growth and collapse in a multiagent model of the Kayenta Anasazi in Long House Valley. PNAS 99, 7275-7279. https://doi.org/10.1073/pnas.092080799
53. Village Ecodynamics Project. CoMSES Net 모델 라이브러리. https://www.comses.net/codebases/2518/releases/1.1.0/
54. Varien, M. D., Ortman, S. G., Kohler, T. A., Glowacki, D. M. & Johnson, C. D. (2007). Historical Ecology in the Mesa Verde Region: Results from the Village Ecodynamics Project. American Antiquity 72, 273-299. https://doi.org/10.2307/40035814
55. NSF NCAR. Community Earth System Model: About. https://www.cesm.ucar.edu/about
56. CESM 2.2 문서. CESM2 Configurations. https://escomp.github.io/CESM/versions/cesm2.2/html/cesm_configurations.html
57. Paweł Witkowski ByteEncode (2026-10-28). Cell Evolution. Steam 개발자 공지. https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847920302230502
58. Paweł Witkowski ByteEncode (2026-11-23). Stellar Objects Update. Steam 개발자 공지. https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1849827110441109
59. Wikipedia. SimEarth. https://en.wikipedia.org/wiki/Sim_Earth:_The_Living_Planet
60. Revolutionary Games Studio. Thrive Developer Wiki. https://wiki.revolutionarygamesstudio.com/
61. Boettner, C. et al. (2024). Populating The Milky Way: Characterising Planet Demographics by Combining Galaxy Formation Simulations and Planet Population Synthesis Models. Astronomy & Astrophysics 686, A167. https://doi.org/10.1051/0004-6361/202449557 ; https://arxiv.org/abs/2402.08029
62. Virtual Planetary Laboratory. VPLanet README. https://github.com/VirtualPlanetaryLaboratory/vplanet
63. Forgan, D. H. & Rice, K. (2010). Numerical Testing of The Rare Earth Hypothesis using Monte Carlo Realisation Techniques. International Journal of Astrobiology. https://doi.org/10.1017/S1473550410000030 ; https://arxiv.org/abs/1001.1680
64. PROTEUS 공식 문서. https://proteus-framework.org/PROTEUS/index.html
65. O'Neill, C. (2020). The effect of galactic chemical evolution on terrestrial exoplanet composition and tectonics. Icarus. https://doi.org/10.1016/j.icarus.2020.114025
66. Forgan, D. et al. (2017). Evaluating galactic habitability using high-resolution cosmological simulations of galaxy formation. International Journal of Astrobiology 16, 60-73. https://doi.org/10.1017/S1473550415000518
67. Salles, T. et al. (2023). Landscape dynamics and the Phanerozoic diversification of the biosphere. Nature 624, 115-121. https://doi.org/10.1038/s41586-023-06777-z
68. goSPL 공식 문서. https://gospl.readthedocs.io/
69. Rangel, T. F. et al. (2018). Modeling the ecology and evolution of biodiversity: Biogeographical cradles, museums, and graves. Science 361, eaar5452. https://doi.org/10.1126/science.aar5452
70. Calvin, K. & Bond-Lamberty, B. (2018). Integrated human-earth system modeling: state of the science and future directions. Environmental Research Letters 13, 063006. https://doi.org/10.1088/1748-9326/aac642
71. Carroll-Nellenback, J. et al. (2019). The Fermi Paradox and the Aurora Effect: Exo-civilization Settlement, Expansion, and Steady States. The Astronomical Journal 158, 117. https://doi.org/10.3847/1538-3881/ab31a3
72. Whitman, W. B., Coleman, D. C. & Wiebe, W. J. (1998). Prokaryotes: The unseen majority. PNAS 95, 6578-6583. https://doi.org/10.1073/pnas.95.12.6578
73. Crockford, P. W. et al. (2023). The geologic history of primary productivity. Current Biology 33, 4741-4750. https://doi.org/10.1016/j.cub.2023.09.040
74. Crockford, P. W. (2024-01-12). How much life has ever existed on Earth? The Conversation, Phys.org 재게시. https://phys.org/news/2024-01-life-earth.html
