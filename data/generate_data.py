"""가상의 카페 1년치 주문 데이터를 생성합니다.

실행: python data/generate_data.py
결과: data/cafe_sales.csv
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
MENU = {
    "Americano": 4500,
    "Cafe Latte": 5000,
    "Vanilla Latte": 5500,
    "Cold Brew": 5000,
    "Green Tea Latte": 5500,
    "Croissant": 3800,
    "Cheesecake": 6500,
}
# 메뉴별 인기도 (확률)
POPULARITY = [0.30, 0.20, 0.12, 0.12, 0.08, 0.10, 0.08]


def generate(seed: int = SEED) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    days = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    rows = []
    for day in days:
        # 주말엔 손님이 더 많고, 여름엔 조금 더 많다고 가정
        base = 120 if day.weekday() >= 5 else 90
        season = 1 + 0.25 * np.sin((day.dayofyear - 80) / 365 * 2 * np.pi)
        n_orders = rng.poisson(base * season)
        hours = rng.choice(range(8, 22), size=n_orders,
                           p=_hour_weights())
        items = rng.choice(list(MENU), size=n_orders, p=POPULARITY)
        qty = rng.choice([1, 2, 3], size=n_orders, p=[0.75, 0.2, 0.05])
        for h, item, q in zip(hours, items, qty):
            minute = rng.integers(0, 60)
            rows.append({
                "datetime": day + pd.Timedelta(hours=int(h), minutes=int(minute)),
                "item": item,
                "quantity": int(q),
                "unit_price": MENU[item],
            })
    df = pd.DataFrame(rows).sort_values("datetime").reset_index(drop=True)
    df.insert(0, "order_id", range(1, len(df) + 1))
    return df


def _hour_weights() -> np.ndarray:
    # 08~21시: 아침 출근 시간과 점심 이후에 피크
    w = np.array([6, 9, 7, 5, 8, 10, 9, 7, 6, 5, 5, 4, 3, 2], dtype=float)
    return w / w.sum()


if __name__ == "__main__":
    out = Path(__file__).parent / "cafe_sales.csv"
    df = generate()
    df.to_csv(out, index=False)
    print(f"{len(df):,}개 주문 저장 → {out}")
