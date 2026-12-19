"""チームのプルリクエストの記録（data/pr_records.csv）を集計する。

試行の前と後で、次の3つを中央値・割合で出す。
- PR のリードタイム: PR を開いてからマージまで（日）
- レビューの待ち: PR を開いてから最初のレビューまで（時間）
- 直しが要った PR の割合: マージの後に、直すための PR が出た割合
アンケート（data/survey.csv）の結果と並べて、out/report.html に1枚のグラフを書く。
"""

import csv
from datetime import datetime
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent.parent
PERIODS = ["前", "後"]


def load_prs() -> list[dict]:
    with open(ROOT / "data" / "pr_records.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def hours_between(a: str, b: str) -> float:
    return (datetime.fromisoformat(b) - datetime.fromisoformat(a)).total_seconds() / 3600


def summarize(rows: list[dict]) -> dict:
    lead_days = [hours_between(r["opened_at"], r["merged_at"]) / 24 for r in rows]
    wait_hours = [hours_between(r["opened_at"], r["first_review_at"]) for r in rows]
    fixed = [r for r in rows if r["fix_pr"] == "あり"]
    return {
        "件数": len(rows),
        "リードタイム（日）": round(median(lead_days), 1),
        "レビューの待ち（時間）": round(median(wait_hours), 1),
        "直しが要った割合（%）": round(len(fixed) / len(rows) * 100),
    }


def load_survey() -> dict:
    with open(ROOT / "data" / "survey.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    faster = [r for r in rows if r["answer"] == "速くなった"]
    return {"人数": len(rows), "速くなった（%）": round(len(faster) / len(rows) * 100)}


def bar_svg(title: str, before: float, after: float, unit: str) -> str:
    top = max(before, after) or 1
    bars = []
    for i, (label, value) in enumerate([("前", before), ("後", after)]):
        width = int(value / top * 300)
        y = 40 + i * 50
        color = "#5B7A99" if label == "前" else "#E06A2C"
        bars.append(
            f'<text x="0" y="{y + 22}" font-size="16">{label}</text>'
            f'<rect x="40" y="{y}" width="{width}" height="32" fill="{color}"/>'
            f'<text x="{48 + width}" y="{y + 22}" font-size="16">{value} {unit}</text>'
        )
    return (
        f'<svg width="460" height="150" xmlns="http://www.w3.org/2000/svg">'
        f'<text x="0" y="22" font-size="18" font-weight="bold">{title}</text>{"".join(bars)}</svg>'
    )


def main() -> None:
    rows = load_prs()
    result = {p: summarize([r for r in rows if r["period"] == p]) for p in PERIODS}
    survey = load_survey()

    print("項目                      前      後")
    for key in ["件数", "リードタイム（日）", "レビューの待ち（時間）", "直しが要った割合（%）"]:
        print(f"{key:<14}{result['前'][key]:>8}{result['後'][key]:>8}")
    print(f"アンケートで「速くなった」: {survey['速くなった（%）']}%（{survey['人数']}人）")

    charts = [
        bar_svg("PR のリードタイム（中央値）", result["前"]["リードタイム（日）"], result["後"]["リードタイム（日）"], "日"),
        bar_svg("レビューの待ち（中央値）", result["前"]["レビューの待ち（時間）"], result["後"]["レビューの待ち（時間）"], "時間"),
        bar_svg("直しが要った PR の割合", result["前"]["直しが要った割合（%）"], result["後"]["直しが要った割合（%）"], "%"),
    ]
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    html = (
        '<!DOCTYPE html><html lang="ja"><meta charset="utf-8"><title>PR の記録の集計</title>'
        '<body style="font-family: sans-serif; margin: 24px">'
        f'<h1>試行の前と後（アンケートで「速くなった」 {survey["速くなった（%）"]}%）</h1>'
        + "".join(f"<div>{c}</div>" for c in charts)
        + "</body></html>"
    )
    (out / "report.html").write_text(html, encoding="utf-8")
    print("グラフを out/report.html に書きました")


if __name__ == "__main__":
    main()
