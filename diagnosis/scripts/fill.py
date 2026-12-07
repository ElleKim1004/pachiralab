"""진단시트에 기업 정보·문항 답변·멘토 의견을 채운다.
사용: python fill.py 템플릿.xlsx 입력.json 출력.xlsx
입력 JSON:
{
  "date": "2026-12-07",
  "info": {"기업명(브랜드명)": "...", "대표자 성명": "...", ...},   # 1.기업정보의 라벨 그대로
  "answers": {"1": ["예", "근거", "증빙", "지원 방향"], ...},        # 문항 No → [현황, 근거, 증빙, 지원방향]
  "kpi": {"매출(원)": ["현재", "목표", "측정", "계획"], ...},
  "opinion": {"기업 상황 요약": "...", "강점": "...", ...},        # 4.진단결과 멘토 의견 라벨
  "psst_adjust": {"아이템 정의": 4, ...}                          # 멘토 보정 5점 (선택)
}
"""
import sys, json, datetime
from openpyxl import load_workbook

tpl, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open(src, encoding="utf-8"))
wb = load_workbook(tpl)

ws = wb["1.기업정보"]
labels = {}
for row in ws.iter_rows(min_row=5, max_row=20):
    for c in row:
        if isinstance(c.value, str): labels[c.value.strip()] = c
for k, v in d.get("info", {}).items():
    if k in labels:
        ws.cell(row=labels[k].row, column=labels[k].column + 1, value=v)
    else:
        print("기업정보 라벨 없음:", k)

ck = wb["2.진단체크리스트"]
rows = {ck[f"C{r}"].value: r for r in range(6, ck.max_row + 1) if isinstance(ck[f"C{r}"].value, int)}
for no, vals in d.get("answers", {}).items():
    r = rows[int(no)]
    for col, v in zip("HIJN", vals):
        if v: ck[f"{col}{r}"] = v

kp = wb["3.KPI·기대사항"]
krows = {kp[f"B{r}"].value: r for r in range(6, 30) if kp[f"B{r}"].value}
for k, vals in d.get("kpi", {}).items():
    if k in krows:
        for col, v in zip("CDEF", vals):
            if v: kp[f"{col}{krows[k]}"] = v

rs = wb["4.진단결과"]
if d.get("date"):
    rs["F5"] = datetime.datetime.strptime(d["date"], "%Y-%m-%d")
orows = {rs[f"B{r}"].value: r for r in range(5, rs.max_row + 1) if isinstance(rs[f"B{r}"].value, str)}
for k, v in d.get("opinion", {}).items():
    if k in orows: rs[f"C{orows[k]}"] = v
    else: print("의견 라벨 없음:", k)

for k, v in d.get("psst_adjust", {}).items():
    for r in range(5, rs.max_row + 1):
        if rs[f"C{r}"].value == k and rs[f"B{r}"].value in ("P", "S", "T"):
            rs[f"G{r}"] = v

if "pest" in d and "6.시장환경(PEST)" in wb.sheetnames:
    w6 = wb["6.시장환경(PEST)"]
    prow = {str(w6[f"B{r}"].value).split("\n")[0]: r for r in range(6, 10)}
    for k, vals in d["pest"].items():
        if k in prow:
            for col, v in zip("CDEF", vals): w6[f"{col}{prow[k]}"] = v
if "self" in d:
    for no, v in d["self"].items(): ck[f"P{rows[int(no)]}"] = v

wb.save(out)
print("saved", out)
