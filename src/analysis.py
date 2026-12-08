"""카페 매출 데이터 탐색적 분석(EDA) 스크립트.

실행: python src/analysis.py
결과: output/ 폴더에 차트 4장 + 콘솔에 요약 통계
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "cafe_sales.csv"
OUT = ROOT / "output"
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def load() -> pd.DataFrame:
    df = pd.read_csv(DATA, parse_dates=["datetime"])
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["date"] = df["datetime"].dt.date
    df["month"] = df["datetime"].dt.month
    df["weekday"] = df["datetime"].dt.weekday
    df["hour"] = df["datetime"].dt.hour
    return df


def summarize(df: pd.DataFrame) -> None:
    print("=== 요약 ===")
    print(f"총 주문 수   : {len(df):,}")
    print(f"총 매출      : {df['revenue'].sum():,} 원")
    print(f"평균 주문 금액: {df['revenue'].mean():,.0f} 원")
    daily = df.groupby("date")["revenue"].sum()
    print(f"일 평균 매출 : {daily.mean():,.0f} 원")
    print(f"최고 매출일  : {daily.idxmax()} ({daily.max():,} 원)")
    print("\n=== 메뉴별 매출 TOP 3 ===")
    print(df.groupby("item")["revenue"].sum().nlargest(3).to_string())


def plot_monthly(df):
    m = df.groupby("month")["revenue"].sum() / 1e6
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(m.index, m.values, marker="o", color="#8B5E3C")
    ax.set(title="Monthly Revenue", xlabel="Month", ylabel="Revenue (M KRW)",
           xticks=range(1, 13))
    ax.grid(alpha=0.3)
    _save(fig, "monthly_revenue.png")


def plot_items(df):
    s = df.groupby("item")["quantity"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.barh(s.index, s.values, color="#C69C6D")
    ax.set(title="Units Sold by Item", xlabel="Units")
    _save(fig, "item_sales.png")


def plot_hourly(df):
    h = df.groupby("hour").size() / df["date"].nunique()
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(h.index, h.values, color="#6F4E37")
    ax.set(title="Average Orders per Hour", xlabel="Hour", ylabel="Orders",
           xticks=range(8, 22))
    _save(fig, "hourly_orders.png")


def plot_heatmap(df):
    pivot = df.pivot_table(index="weekday", columns="hour",
                           values="order_id", aggfunc="count")
    pivot = pivot / (df["date"].nunique() / 7)  # 요일당 평균
    fig, ax = plt.subplots(figsize=(10, 4))
    im = ax.imshow(pivot.values, cmap="YlOrBr", aspect="auto")
    ax.set_yticks(range(7), WEEKDAYS)
    ax.set_xticks(range(len(pivot.columns)), pivot.columns)
    ax.set(title="Orders Heatmap (Weekday x Hour)", xlabel="Hour")
    fig.colorbar(im, ax=ax, label="Avg orders")
    _save(fig, "weekday_hour_heatmap.png")


def _save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=120)
    plt.close(fig)
    print(f"저장: output/{name}")


if __name__ == "__main__":
    if not DATA.exists():
        raise SystemExit("데이터가 없어요. 먼저 python data/generate_data.py 를 실행하세요.")
    df = load()
    summarize(df)
    print()
    for f in (plot_monthly, plot_items, plot_hourly, plot_heatmap):
        f(df)
