# ☕ Cafe Sales Analysis

가상의 카페 1년치(2025년) 주문 데이터를 생성하고, **pandas**와 **matplotlib**으로 탐색적 데이터 분석(EDA)을 해보는 연습용 프로젝트입니다.

## 📁 구조

```
cafe-sales-analysis/
├── data/
│   ├── generate_data.py   # 가상 주문 데이터 생성
│   └── cafe_sales.csv     # 생성된 데이터 (약 3.6만 건)
├── src/
│   └── analysis.py        # 요약 통계 + 차트 생성
├── output/                # 결과 차트 (PNG)
├── requirements.txt
└── README.md
```

## 🚀 실행 방법

```bash
pip install -r requirements.txt
python data/generate_data.py   # 데이터 생성
python src/analysis.py         # 분석 및 차트 저장
```

## 📊 분석 결과

| 항목 | 값 |
|---|---|
| 총 주문 수 | 35,981건 |
| 총 매출 | 약 2억 3,178만 원 |
| 일 평균 매출 | 약 63만 원 |
| 매출 1위 메뉴 | Americano |

### 월별 매출
여름(6~7월)에 매출이 가장 높고 겨울에 낮아요.

![monthly](output/monthly_revenue.png)

### 메뉴별 판매량
![items](output/item_sales.png)

### 시간대별 평균 주문 수
오전 9시(출근)와 오후 1시(점심 후)에 두 번의 피크가 있어요.

![hourly](output/hourly_orders.png)

### 요일 × 시간 히트맵
주말 오후 1시가 가장 붐비는 시간대예요.

![heatmap](output/weekday_hour_heatmap.png)

## 🧠 배운 점 / 연습 포인트

- `numpy.random.default_rng`로 재현 가능한 가상 데이터 만들기 (seed 고정)
- `groupby`, `pivot_table`로 데이터 집계하기
- `dt` 접근자로 날짜/시간 파생 변수 만들기
- matplotlib으로 선 그래프, 막대 그래프, 히트맵 그리기

## 🔧 더 해볼 것

- [ ] 메뉴별 월간 트렌드 비교
- [ ] Jupyter Notebook 버전 만들기
- [ ] 다음 달 매출 예측 (선형 회귀 등)
- [ ] 실제 공공데이터로 바꿔서 분석해보기

## 📝 참고

데이터는 `generate_data.py`가 만든 **가상 데이터**이며 실제 매장과 무관합니다.
