"""재계산된 진단시트에서 점수를 읽어 그래프 PNG와 요약 JSON을 만든다.
사용: python report.py 진단시트(재계산됨).xlsx 출력폴더
반드시 recalc.py로 재계산한 뒤 실행할 것(수식 값이 필요함).
"""
import sys, os, json, math
from openpyxl import load_workbook
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

for f in font_manager.findSystemFonts():
    if "NotoSansCJK" in f or "malgun" in f.lower():
        font_manager.fontManager.addfont(f)
_avail = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams["font.family"] = [n for n in ("Malgun Gothic", "Noto Sans CJK KR", "Noto Sans CJK JP", "AppleGothic", "NanumGothic") if n in _avail] or ["sans-serif"]
plt.rcParams["axes.unicode_minus"] = False
NAVY, AMBER, RED, GRAY = "#1B2A4A", "#E8A33D", "#C8473B", "#D9DEE6"

src, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
wb = load_workbook(src, data_only=True)
rs = wb["4.진단결과"]

def find(label):
    for r in range(1, rs.max_row + 1):
        if rs[f"B{r}"].value == label: return r
mods = []
r = find("모듈") + 1
while rs[f"B{r}"].value != "총점":
    mods.append((rs[f"B{r}"].value, rs[f"E{r}"].value or 0, rs[f"D{r}"].value or 0, rs[f"F{r}"].value or 0, rs[f"G{r}"].value))
    r += 1
total = rs[f"C{r+1}"].value; grade = rs[f"G{r}"].value
company = rs["C5"].value
areas = []
r = find("축") + 1
while rs[f"B{r}"].value in ("P", "S", "T"):
    v = rs[f"G{r}"].value if rs[f"G{r}"].value not in (None, "") else rs[f"F{r}"].value
    areas.append((rs[f"B{r}"].value, rs[f"C{r}"].value, v if isinstance(v, (int, float)) else 0))
    r += 1
steps = []
r = find("단계") + 1
while rs[f"B{r}"].value and rs[f"C{r}"].value:
    steps.append((rs[f"B{r}"].value, rs[f"C{r}"].value, rs[f"D{r}"].value, rs[f"E{r}"].value)); r += 1
w5 = wb["5.추천컨설팅"]
recs = [(w5[f"C{i}"].value, w5[f"G{i}"].value, w5[f"H{i}"].value) for i in range(6, w5.max_row + 1)
        if w5[f"C{i}"].value and w5[f"G{i}"].value not in (None, "-")]
order = {"1순위": 0, "추천": 1, "검토": 2}
recs.sort(key=lambda x: order.get(x[1], 9))

fig = plt.figure(figsize=(14, 6.2), dpi=150)
fig.suptitle(f"{company} 기업 진단 결과 — {total}점 / 100 · {grade}", fontsize=16, fontweight="bold", color=NAVY, x=0.02, ha="left")
ax = fig.add_axes([0.06, 0.1, 0.4, 0.72])
names = [m[0] for m in mods][::-1]; vals = [m[3] for m in mods][::-1]
cols = [NAVY if v >= 0.8 else (AMBER if v >= 0.6 else RED) for v in vals]
ax.barh(names, [1] * len(vals), color=GRAY, height=0.55)
ax.barh(names, vals, color=cols, height=0.55)
for i, (v, m) in enumerate(zip(vals, mods[::-1])):
    ax.text(min(v, 1) + 0.02, i, f"{v:.0%}  ({m[1]:g}/{m[2]:g})", va="center", fontsize=11)
ax.set_xlim(0, 1.35); ax.set_xticks([]); ax.tick_params(axis="y", labelsize=11)
for s in ax.spines.values(): s.set_visible(False)
ax.set_title("모듈별 달성률", loc="left", fontsize=13, color=NAVY)

ax2 = fig.add_axes([0.55, 0.06, 0.4, 0.78], polar=True)
ax2.set_theta_offset(math.pi / 2); ax2.set_theta_direction(-1)
labels = [f"{a[0]}·{a[1]}" for a in areas]; values = [a[2] for a in areas]
ang = [n / len(labels) * 2 * math.pi for n in range(len(labels))]
ax2.plot(ang + ang[:1], values + values[:1], color=AMBER, lw=2.5)
ax2.fill(ang + ang[:1], values + values[:1], color=AMBER, alpha=0.25)
ax2.set_xticks(ang); ax2.set_xticklabels(labels, fontsize=9.5)
ax2.set_ylim(0, 5); ax2.set_yticks([1, 2, 3, 4, 5]); ax2.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=8, color="#888")
ax2.set_title("P-S-S-T 12개 영역 (5점)", fontsize=13, color=NAVY, pad=22)
png = os.path.join(outdir, "진단결과_그래프.png")
fig.savefig(png, bbox_inches="tight"); plt.close(fig)

summary = {"company": company, "total": total, "grade": grade,
           "modules": [{"name": m[0], "earned": m[1], "applicable": m[2], "rate": round(m[3], 3), "judge": m[4]} for m in mods],
           "psst": [{"axis": a[0], "area": a[1], "score": a[2]} for a in areas],
           "market_steps": [{"step": s[0], "desc": s[1], "met": s[2], "judge": s[3]} for s in steps],
           "recommendations": [{"product": x[0], "priority": x[1], "deliverable": x[2]} for x in recs]}
json.dump(summary, open(os.path.join(outdir, "진단결과_요약.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(summary, ensure_ascii=False, indent=1))
print("chart:", png)
