from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList

F = "맑은 고딕"
NAVY, AMBER, LIGHT, INPUT, GRAY = "1B2A4A", "E8A33D", "E9EDF3", "FFF6D6", "F4F6F9"
thin = Side(style="thin", color="A6AEBB")
B = Border(left=thin, right=thin, top=thin, bottom=thin)

def font(sz=10, bold=False, color="111111"): return Font(name=F, size=sz, bold=bold, color=color)
def fill(c): return PatternFill("solid", fgColor=c)
WRAP = Alignment(wrap_text=True, vertical="center")
CEN = Alignment(wrap_text=True, vertical="center", horizontal="center")

def hdr(ws, row, cols, values, widths=None):
    for c, v in zip(cols, values):
        cell = ws[f"{c}{row}"]; cell.value = v
        cell.font = font(10, True, "FFFFFF"); cell.fill = fill(NAVY); cell.alignment = CEN; cell.border = B

def title(ws, text, sub):
    ws["B2"] = text; ws["B2"].font = font(16, True, NAVY)
    ws["B3"] = sub; ws["B3"].font = font(10, False, "555555")
    ws.sheet_view.showGridLines = False

wb = Workbook()

# ---------------- 0. 진단안내 ----------------
ws = wb.active; ws.title = "0.진단안내"
title(ws, "파키라랩 기업 진단시트", "PACHIRALAB Startup Diagnosis Sheet · 진단 멘토 김윤경")
ws.column_dimensions["A"].width = 2; ws.column_dimensions["B"].width = 18; ws.column_dimensions["C"].width = 95
rows = [
 ("목적", "기업의 '수준'을 매기기 위한 시트가 아님. 지금 무엇이 증명됐고 무엇이 비어 있는지 함께 찾아, 멘토링 기간 동안 채워 갈 지점을 정하기 위함."),
 ("진단 관점", "① 숫자로 증명했는가(수치·출처)  ② 돈을 받아 봤는가(유료 실증)  ③ 남과 비교했는가(경쟁사 실명)  ④ 막힐 곳을 알고 있는가(인허가·리스크)"),
 ("시트 구성", "1.기업정보 — 기본 정보 (기업 작성)\n2.진단체크리스트 — 5개 모듈 38문항 예/아니오 + 근거. 멘토 판정(H열)과 대표 자가진단(P열)을 따로 받아 인식 격차를 봄\n3.KPI·기대사항 — 현재 → 목표 수치와 멘토링 기대 (기업 작성)\n4.진단결과 — 모듈별 점수·그래프, P-S-S-T 12개 영역 5점 환산·레이더 그래프, 처방 (멘토 작성, 점수는 자동 계산)\n5.추천컨설팅 — 진단 결과에 따라 필요한 컨설팅 상품이 자동 추천됨\n6.시장환경(PEST) — 진단 전 리서치: 정치·경제·사회·기술 변화와 출처, 시사점, 진단 확인 질문"),
 ("작성 방법", "노란색 칸만 입력함. '현황' 칸은 목록에서 예 / 아니오 / 해당없음 중 선택.\n'예'라면 무엇으로 증명할 수 있는지(자료명·수치), '아니오'라면 무엇이 필요한지를 근거 칸에 적음."),
 ("판정 기준", "'예'는 증빙 자료나 수치로 바로 보여줄 수 있을 때만 선택함. 말로만 가능하면 '아니오'.\n'해당없음'은 배점에서 빠지므로 점수가 불리해지지 않음(예: 융자 미필요 기업)."),
 ("점수 해석", "80점 이상: 성장 준비 단계 — 확장·투자 준비\n60~79점: 보완 단계 — 실증과 근거 채우기 중심\n60점 미만: 기초 구축 단계 — 고객·문제 정의부터 다시 점검"),
 ("작성 예시", "질문: '경쟁사·대체재 3곳 이상을 실명과 가격으로 비교할 수 있다'\n현황: 예  /  근거: ○○키즈아트(월 28만 원), △△영어유치원 방과후(월 35만 원) 등 4곳 비교표 보유  /  증빙: 경쟁사 비교표.xlsx"),
 ("연계 기준", "모두의창업 평가 지표(독창성·구체성·시장성·도전의지), 시장성 7단계 점검표, 주관기관 P-S-S-T 12개 세부영역과 연결해 설계함."),
]
for i, (k, v) in enumerate(rows, start=5):
    ws[f"B{i}"] = k; ws[f"B{i}"].font = font(10, True, "FFFFFF"); ws[f"B{i}"].fill = fill(NAVY); ws[f"B{i}"].alignment = CEN; ws[f"B{i}"].border = B
    ws[f"C{i}"] = v; ws[f"C{i}"].font = font(10); ws[f"C{i}"].alignment = WRAP; ws[f"C{i}"].border = B
    ws.row_dimensions[i].height = 18 * (v.count("\n") + 1) + 14
ws["B14"] = "범례"; ws["B14"].font = font(10, True)
ws["C14"] = "노란 칸 = 입력 칸"; ws["C14"].fill = fill(INPUT); ws["C14"].font = font(10); ws["C14"].border = B

# ---------------- 1. 기업정보 ----------------
ws = wb.create_sheet("1.기업정보")
title(ws, "1. 기업 정보", "기본 정보를 작성해 주세요. 노란 칸에 입력.")
ws.column_dimensions["A"].width = 2; ws.column_dimensions["B"].width = 24; ws.column_dimensions["C"].width = 40; ws.column_dimensions["D"].width = 24; ws.column_dimensions["E"].width = 40
info = [
 ("기업명(브랜드명)", "", "대표자 성명", ""),
 ("사업자 단계", "", "개업일·법인설립일", ""),
 ("주업태 / 주업종", "", "사업자등록번호", ""),
 ("본점 소재지", "", "사업장(공간) 소재지", ""),
 ("대표 연락처", "", "대표 이메일", ""),
 ("인력 — 정규직(명)", "", "인력 — 계약직·외부 파트너(명)", ""),
 ("매출액 — 전년도(원)", "", "매출액 — 올해 누적(원)", ""),
 ("자본금(원)", "", "인증·지정 (벤처, 여성기업 등)", ""),
 ("정부지원사업 수혜 이력", "", "지원금 총액(원)", ""),
 ("투자 유치 이력", "", "융자(정책자금) 이력", ""),
 ("향후 1년 희망 자금 규모", "", "희망 조달 방식", ""),
 ("홈페이지·SNS", "", "주요 IP (상표·특허·디자인)", ""),
]
for i, (a, b, c, d) in enumerate(info, start=5):
    for col, val, is_label in (("B", a, True), ("C", b, False), ("D", c, True), ("E", d, False)):
        cell = ws[f"{col}{i}"]; cell.value = val if is_label else None; cell.border = B; cell.alignment = WRAP
        if is_label: cell.font = font(10, True); cell.fill = fill(LIGHT)
        else: cell.font = font(10); cell.fill = fill(INPUT)
    ws.row_dimensions[i].height = 26
dv_stage = DataValidation(type="list", formula1='"예비창업자,개인사업자,법인사업자"', allow_blank=True)
ws.add_data_validation(dv_stage); dv_stage.add("C6")
ws["B18"] = "투자 이력 작성 예: 시드 / 2025.06 / 3억(포스트 30억) / ○○벤처스"; ws["B18"].font = font(9, False, "666666")

# ---------------- 2. 진단체크리스트 ----------------
ws = wb.create_sheet("2.진단체크리스트")
title(ws, "2. 진단 체크리스트", "'예'는 증빙·수치로 바로 보여줄 수 있을 때만 선택. 해당없음은 배점에서 제외됨.")
cols = "BCDEFGHIJKLMN"
widths = [12, 6, 12, 16, 46, 34, 10, 34, 18, 7, 7, 7, 26]
for c, w in zip(cols, widths): ws.column_dimensions[c].width = w
ws.column_dimensions["A"].width = 2
heads = ["모듈", "No", "P-S-S-T 영역", "항목", "진단 문항", "멘토 질문 (현장용)", "현황", "근거·상세\n(예: 무엇으로 증명 / 아니오: 무엇이 필요)", "증빙 자료", "배점", "적용배점", "점수", "파키라랩 지원 방향"]
hdr(ws, 5, cols, heads); ws.row_dimensions[5].height = 34

M = [
 ("P. 문제·고객·시장", "문제와 고객을 숫자로 설명하고, 시장 규모와 경쟁 상황을 근거로 보여줄 수 있는지 점검", [
  ("아이템 정의", "문제 정의", "우리가 해결하려는 문제를 한 문장으로 설명할 수 있다", "고객이 지금 겪는 불편을 한 문장으로 말씀해 주시겠어요?", 3, "①"),
  ("아이템 정의", "문제 심각성", "문제의 크기·심각성을 통계·기사 등 객관적 근거로 설명할 수 있다", "그 문제가 크다는 걸 보여주는 숫자나 기사가 있나요?", 3, "②"),
  ("고객분석", "핵심 고객", "핵심 고객 1순위를 지역·연령·소득·상황까지 구체적으로 정의했다", "가장 먼저 돈을 낼 고객은 정확히 누구인가요? (어디 사는 누구)", 3, ""),
  ("고객분석", "고객 인터뷰", "잠재 고객 10명 이상을 직접 인터뷰하거나 설문(표본 수·시기 명시)했다", "고객을 몇 명 만나 보셨어요? 기록이 남아 있나요?", 3, "①"),
  ("시장분석", "왜 지금", "지금 이 사업이 필요한 시장 변화(인구·규제·소비 트렌드)를 수치로 제시할 수 있다", "왜 3년 전도 3년 후도 아닌 지금인가요?", 3, "②"),
  ("시장분석", "시장 규모", "목표 시장을 단계별(TAM-SAM-SOM 또는 타깃 수 × 단가)로 출처와 함께 추정했다", "목표 고객 수와 그 출처는 무엇인가요?", 3, "③"),
  ("시장분석", "경쟁사 비교", "경쟁사·대체재 3곳 이상을 실명과 가격으로 비교할 수 있다", "고객이 우리 대신 지금 돈을 쓰는 곳 3곳은 어디인가요?", 4, "④"),
  ("시장분석", "차별 포지션", "가격·품질·기능·입지 등 축별로 경쟁 대비 우리 위치를 설명할 수 있다", "경쟁사 대비 무엇이 얼마나 다른가요? 고객도 그렇게 느끼나요?", 3, "⑤"),
 ]),
 ("S1. 솔루션·실증", "제품·서비스가 실제로 만들어졌고, 고객에게 돈을 받고 검증했는지 점검", [
  ("BM·수익모델", "구체성", "제품·서비스의 구성·제공 방식을 사진·시연으로 보여줄 수 있다", "지금 바로 보여줄 수 있는 실물이나 화면이 있나요?", 3, ""),
  ("생산", "MVP", "시제품·베타·시범 수업 등 최소 기능 버전(MVP)을 보유하고 있다", "MVP는 어디까지 만들어졌나요?", 3, ""),
  ("판매", "유료 실증", "실제 고객에게 돈을 받고 판매·체험을 진행한 실적이 있다(PoC)", "지금까지 돈을 받고 판 적이 있나요? 몇 명에게, 얼마에?", 4, "PoC"),
  ("판매", "고객 피드백", "실사용 고객의 만족도·재구매 의향 등 피드백을 수치로 보유하고 있다", "고객 반응을 숫자로 말씀해 주실 수 있나요? (만족도, 재구매 의향)", 3, "PoC"),
  ("BM·수익모델", "진입장벽", "경쟁사가 쉽게 따라 하지 못하는 이유(IP·네트워크·노하우)를 설명할 수 있다", "대기업이 내일 똑같이 시작하면 무엇으로 이기나요?", 3, "⑤"),
  ("BM·수익모델", "IP 확보", "상표·특허·디자인·저작권을 출원 또는 등록했다(번호 확인 가능)", "출원번호가 있나요? 언제 출원하셨나요?", 2, ""),
  ("혁신전략", "남은 과제", "아직 검증되지 않은 가설과 검증 일정을 스스로 정리하고 있다", "아직 확인 못 한 것 중 가장 불안한 것은 무엇인가요?", 2, ""),
 ]),
 ("S2. 사업화·판매", "누구에게 어떤 채널로 얼마에 팔고, 남는 구조인지 점검", [
  ("BM·수익모델", "BM 흐름", "고객 → 우리 → 수익까지 돈과 제품의 흐름을 그림으로 설명할 수 있다", "돈이 어디서 들어와서 어디로 나가는지 그려 주시겠어요?", 3, "⑥"),
  ("생산", "단가·원가", "판매가·원가·마진을 견적서 등 근거와 함께 제시할 수 있다", "원가는 견적서로 확인된 숫자인가요?", 3, "⑦"),
  ("판매", "판매 채널", "고객을 만나는 채널(자사몰·플랫폼·오프라인·제휴)을 실제로 열었다", "지금 당장 주문을 받을 수 있는 채널이 있나요?", 2, ""),
  ("판매", "온라인 채널", "홈페이지와 블로그(또는 SNS)를 운영하며 문의·예약을 받고 있다", "고객이 검색하면 무엇이 나오나요? 홈페이지와 블로그가 있나요?", 2, ""),
  ("판매", "B2B 협력", "B2B·제휴 대상과 협력의향서(LOI)·MOU·발주 등 문서 증빙이 있다", "말로 오간 것 말고 문서로 남은 협력이 있나요?", 3, ""),
  ("판매", "마케팅·퍼널", "고객 획득 전략과 유입·전환·재구매 지표를 측정하고 있다", "문의 100건이 오면 몇 건이 결제로 이어지나요?", 2, ""),
  ("자금조달", "손익·BEP", "3개년 추정 손익과 손익분기점(BEP)을 계산했고 합계가 맞는다", "몇 명(몇 개)을 팔면 손익분기점을 넘나요?", 3, "⑦"),
  ("BM·수익모델", "숫자 일관성", "최신 사업계획서 안에서 핵심 숫자(단가·일정·합계)가 서로 맞고, 이전 버전과의 차이를 설명할 수 있다", "최신본은 어느 것이고, 이전 버전에서 무엇을 왜 바꾸셨나요?", 2, ""),
 ]),
 ("S3. 성장·자금조달", "다음 단계로 갈 돈과 일정, 확장 경로를 준비하고 있는지 점검", [
  ("자금조달", "지원금 확보", "현재 정부·민간 지원금을 확보했거나 수혜 이력이 있다", "지금까지 받은 지원사업은 무엇인가요?", 2, ""),
  ("자금조달", "지원사업 계획", "향후 2~3년 참여할 지원사업을 공고 일정과 함께 정리했다", "내년에 지원할 사업과 접수 시기를 알고 계신가요?", 3, ""),
  ("자금조달", "정책자금", "활용 가능한 정책자금·보증·융자 상품과 자격 요건을 파악하고 있다", "보증기관이나 정책자금 상담을 받아 보셨나요?", 2, ""),
  ("자금조달", "투자 준비", "IR 자료를 3개월 이내로 업데이트했고, 투자 이력 또는 투자자 접촉 기록이 있다", "투자자를 만나 보셨나요? IR 자료는 최신인가요?", 2, ""),
  ("혁신전략", "마일스톤·런웨이", "월별 마일스톤과 남은 운영자금 기간(런웨이)을 관리하고 있다", "지금 자금으로 몇 개월 운영할 수 있나요?", 3, ""),
  ("글로벌 진출", "확장 계획", "지역·전국·해외 확장 순서와 목표 수치(시기·매출)를 제시할 수 있다", "다음 지역(또는 국가)은 어디고, 왜 그곳인가요?", 3, ""),
 ]),
 ("T. 팀·리스크", "대표와 팀이 실행할 수 있는지, 막힐 곳을 미리 알고 있는지 점검", [
  ("내부역량", "대표 역량", "사업에서 해야 할 일과 대표가 이미 해 본 일을 짝지어 설명할 수 있다", "이 사업을 대표님이 가장 잘할 수 있는 이유는 무엇인가요?", 3, ""),
  ("내부역량", "핵심 인력", "핵심 역할(제작·운영·판매) 담당자가 내부에 있고 계약으로 확정됐다", "핵심 인력과의 관계는 계약서로 정리돼 있나요?", 3, ""),
  ("내부역량", "채용 계획", "성장 단계별 채용·파트너 영입 계획과 인건비 예산이 있다", "내년에 누구를 언제 뽑을 계획인가요?", 2, ""),
  ("외부 인프라", "외부 협력", "제휴·위탁·자문 등 외부 협력 기관과 실제로 협업하고 있다", "함께 일하고 있는 외부 파트너는 어디인가요?", 2, ""),
  ("미션·비전", "미션·로드맵", "미션과 3년 로드맵을 문서로 정리해 팀과 공유하고 있다", "3년 뒤 회사는 어떤 모습인가요?", 1, ""),
  ("혁신전략", "인허가·규제", "사업에 필요한 등록·허가·안전 인증·비자·원료 반입·반출 요건을 확인하고 일정을 잡았다", "이 사업을 하려면 어디에 등록하거나 허가를 받아야 하나요? 원료에 제한은 없나요?", 3, ""),
  ("혁신전략", "법률·노무·IP", "계약서·근로계약·개인정보(아동은 법정대리인 동의)·저작권 등 리스크 관리 체계가 있다", "계약서와 고객 개인정보 동의서는 누가 검토하나요?", 2, ""),
  ("미션·비전", "인증 계획", "벤처·여성기업·기업부설연구소 등 필요한 인증과 취득 목표 시점이 있다", "받으려는 인증과 목표 시점이 있나요?", 2, ""),
  ("내부역량", "운영 집중도", "대표가 동시에 추진하는 고객군·채널을 2개 이하로 좁히고, 우선순위와 보조 인력 계획이 있다", "지금 동시에 하고 있는 일(고객군·채널)은 몇 가지인가요? 무엇부터 하나요?", 2, ""),
 ]),
]

dv = DataValidation(type="list", formula1='"예,아니오,해당없음"', allow_blank=True)
ws.add_data_validation(dv)
r = 6; no = 0; mod_rows = []; rowmap = {}  # (module name, first item row, last item row, overview row)
for mname, overview, items in M:
    ws.merge_cells(f"B{r}:B{r+len(items)}")
    ws[f"B{r}"] = mname; ws[f"B{r}"].font = font(10, True, "FFFFFF"); ws[f"B{r}"].fill = fill(NAVY); ws[f"B{r}"].alignment = CEN
    ws.merge_cells(f"C{r}:N{r}")
    ws[f"C{r}"] = "◆ 개요 — " + overview; ws[f"C{r}"].font = font(10, True, NAVY); ws[f"C{r}"].fill = fill(LIGHT); ws[f"C{r}"].alignment = WRAP
    for c in cols: ws[f"{c}{r}"].border = B
    ws.row_dimensions[r].height = 22
    first = r + 1
    for i, (area, item, q, mq, pts, tag) in enumerate(items):
        rr = r + 1 + i; no += 1; rowmap[no] = rr
        vals = {"C": no, "D": area, "E": item, "F": q, "G": mq, "H": None, "I": None, "J": None, "K": pts,
                "L": f'=IF(H{rr}="해당없음",0,K{rr})', "M": f'=IF(H{rr}="예",K{rr},0)', "N": None}
        for c in cols[1:]:
            cell = ws[f"{c}{rr}"]; cell.value = vals[c]; cell.border = B; cell.font = font(10); cell.alignment = WRAP
        for c in "CDKLM": ws[f"{c}{rr}"].alignment = CEN
        for c in "HIJN": ws[f"{c}{rr}"].fill = fill(INPUT)
        ws[f"G{rr}"].font = font(9, False, "4A5568")
        ws[f"H{rr}"].alignment = CEN
        dv.add(f"H{rr}")
        ws.row_dimensions[rr].height = 44
    last = r + len(items)
    mod_rows.append((mname, first, last))
    r = last + 1
# total row
ws[f"B{r}"] = "합계"; ws.merge_cells(f"B{r}:J{r}")
ws[f"B{r}"].font = font(11, True, "FFFFFF"); ws[f"B{r}"].fill = fill(NAVY); ws[f"B{r}"].alignment = CEN
for c, f_ in (("K", f"=SUM(K6:K{r-1})"), ("L", f"=SUM(L6:L{r-1})"), ("M", f"=SUM(M6:M{r-1})")):
    ws[f"{c}{r}"] = f_; ws[f"{c}{r}"].font = font(11, True); ws[f"{c}{r}"].alignment = CEN; ws[f"{c}{r}"].fill = fill(AMBER)
ws[f"N{r}"] = f'=IF(L{r}=0,"",ROUND(M{r}/L{r}*100,1)&"점 / 100")'; ws[f"N{r}"].font = font(11, True, NAVY); ws[f"N{r}"].alignment = CEN
for c in cols: ws[f"{c}{r}"].border = B
total_row = r
last_item = r - 1
ws[f"B{r+1}"] = "※ 점수 = '예'인 문항의 배점 합 / 적용배점(해당없음 제외) × 100.  배점 K열은 멘토가 조정할 수 있음."
ws[f"B{r+1}"].font = font(9, False, "666666")
ws.freeze_panes = "H6"
ws.auto_filter.ref = f"B5:N{last_item}"

# ---------------- 3. KPI·기대사항 ----------------
ws = wb.create_sheet("3.KPI·기대사항")
title(ws, "3. KPI 및 기대사항", "멘토링 기간 동안 달성할 수치 목표와 기대를 적어 주세요.")
ws.column_dimensions["A"].width = 2
for c, w in zip("BCDEF", [22, 22, 22, 22, 40]): ws.column_dimensions[c].width = w
hdr(ws, 5, "BCDEF", ["KPI", "현재 (진단 시점)", "목표 (멘토링 종료)", "측정 방법", "달성 계획 (how-to)"])
kpis = ["매출(원)", "유료 고객 수(명)", "고객 만족도·재구매 의향", "B2B 협력 (LOI·MOU·발주 건수)", "고용 (4대보험 기준, 명)", "지원사업·투자 유치", "기타 핵심 KPI (자율)"]
for i, k in enumerate(kpis, start=6):
    ws[f"B{i}"] = k; ws[f"B{i}"].font = font(10, True); ws[f"B{i}"].fill = fill(LIGHT)
    for c in "BCDEF":
        ws[f"{c}{i}"].border = B; ws[f"{c}{i}"].alignment = WRAP
        if c != "B": ws[f"{c}{i}"].fill = fill(INPUT); ws[f"{c}{i}"].font = font(10)
    ws.row_dimensions[i].height = 30
hdr(ws, 15, "BCDEF", ["마일스톤", "1개월 내", "3개월 내", "1년 내", "3년 장기 목표"])
for i, k in enumerate(["제품·서비스", "고객·판매", "자금·조직"], start=16):
    ws[f"B{i}"] = k; ws[f"B{i}"].font = font(10, True); ws[f"B{i}"].fill = fill(LIGHT)
    for c in "BCDEF":
        ws[f"{c}{i}"].border = B; ws[f"{c}{i}"].alignment = WRAP
        if c != "B": ws[f"{c}{i}"].fill = fill(INPUT); ws[f"{c}{i}"].font = font(10)
    ws.row_dimensions[i].height = 40
hdr(ws, 21, "BCDEF", ["기대사항", "올해 가장 이루고 싶은 성과", "가장 걱정되는 점", "그동안 받은 피드백", "멘토링에서 해결하고 싶은 고민"])
ws["B22"] = "작성"; ws["B22"].font = font(10, True); ws["B22"].fill = fill(LIGHT)
for c in "BCDEF":
    ws[f"{c}22"].border = B; ws[f"{c}22"].alignment = WRAP
    if c != "B": ws[f"{c}22"].fill = fill(INPUT); ws[f"{c}22"].font = font(10)
ws.row_dimensions[22].height = 90

# ---------------- 4. 진단결과 ----------------
ws = wb.create_sheet("4.진단결과")
title(ws, "4. 진단 결과 (멘토용)", "점수는 2번 시트에서 자동 계산됨. 아래 노란 칸에 멘토 의견을 작성.")
ws.column_dimensions["A"].width = 2
for c, w in zip("BCDEFGH", [22, 12, 12, 12, 14, 30, 30]): ws.column_dimensions[c].width = w
CK = "'2.진단체크리스트'"
ws["B5"] = "기업명"; ws["C5"] = "='1.기업정보'!C5"; ws["E5"] = "진단일"; ws["F5"] = None
ws["B6"] = "진단 멘토"; ws["C6"] = "김윤경"; ws["E6"] = "사업자 단계"; ws["F6"] = "='1.기업정보'!C6"
for a in ("B5", "B6", "E5", "E6"): ws[a].font = font(10, True); ws[a].fill = fill(LIGHT); ws[a].border = B
for a in ("C5", "C6", "F5", "F6"): ws[a].font = font(10); ws[a].border = B
ws["F5"].fill = fill(INPUT); ws["F5"].number_format = "yyyy-mm-dd"
ws.merge_cells("C5:D5"); ws.merge_cells("C6:D6")

hdr(ws, 8, "BCDEFG", ["모듈", "배점", "적용배점", "획득점수", "달성률", "판정"])
for i, (mname, first, last) in enumerate(mod_rows, start=9):
    ws[f"B{i}"] = mname
    ws[f"C{i}"] = f"=SUM({CK}!K{first}:K{last})"
    ws[f"D{i}"] = f"=SUM({CK}!L{first}:L{last})"
    ws[f"E{i}"] = f"=SUM({CK}!M{first}:M{last})"
    ws[f"F{i}"] = f"=IF(D{i}=0,0,E{i}/D{i})"; ws[f"F{i}"].number_format = "0%"
    ws[f"G{i}"] = f'=IF(D{i}=0,"-",IF(F{i}>=0.8,"강점",IF(F{i}>=0.6,"보완","집중 지원")))'
    for c in "BCDEFG": ws[f"{c}{i}"].border = B; ws[f"{c}{i}"].font = font(10); ws[f"{c}{i}"].alignment = CEN
    ws[f"B{i}"].alignment = WRAP; ws[f"B{i}"].font = font(10, True)
tr = 9 + len(mod_rows)
ws[f"B{tr}"] = "총점"
for c in "CDE": ws[f"{c}{tr}"] = f"=SUM({c}9:{c}{tr-1})"
ws[f"F{tr}"] = f"=IF(D{tr}=0,0,E{tr}/D{tr})"; ws[f"F{tr}"].number_format = "0%"
ws[f"G{tr}"] = f'=IF(D{tr}=0,"-",IF(F{tr}>=0.8,"성장 준비 단계",IF(F{tr}>=0.6,"보완 단계","기초 구축 단계")))'
for c in "BCDEFG":
    ws[f"{c}{tr}"].border = B; ws[f"{c}{tr}"].font = font(11, True); ws[f"{c}{tr}"].fill = fill(AMBER); ws[f"{c}{tr}"].alignment = CEN
ws[f"B{tr+1}"] = "100점 환산"; ws[f"C{tr+1}"] = f"=ROUND(F{tr}*100,1)"
ws[f"B{tr+1}"].font = font(11, True); ws[f"C{tr+1}"].font = font(14, True, NAVY)

# P-S-S-T 12
ps = tr + 4
ws[f"B{ps-1}"] = "■ 주관기관 P-S-S-T 12개 세부영역 5점 환산 (멘토링 보고서 평가란에 활용)"; ws[f"B{ps-1}"].font = font(11, True, NAVY)
hdr(ws, ps, "BCDEFG", ["축", "세부 영역", "적용배점", "획득점수", "5점 환산", "멘토 보정 점수"])
areas = [("P", "아이템 정의"), ("P", "고객분석"), ("P", "시장분석"), ("S", "BM·수익모델"), ("S", "생산"), ("S", "판매"),
         ("S", "혁신전략"), ("S", "글로벌 진출"), ("S", "자금조달"), ("T", "내부역량"), ("T", "외부 인프라"), ("T", "미션·비전")]
for i, (ax, a) in enumerate(areas, start=ps + 1):
    ws[f"B{i}"] = ax; ws[f"C{i}"] = a
    ws[f"D{i}"] = f'=SUMIFS({CK}!$L$6:$L${last_item},{CK}!$D$6:$D${last_item},C{i})'
    ws[f"E{i}"] = f'=SUMIFS({CK}!$M$6:$M${last_item},{CK}!$D$6:$D${last_item},C{i})'
    ws[f"F{i}"] = f'=IF(D{i}=0,"-",MAX(1,ROUND(E{i}/D{i}*5,0)))'
    ws[f"G{i}"] = None; ws[f"G{i}"].fill = fill(INPUT)
    for c in "BCDEFG": ws[f"{c}{i}"].border = B; ws[f"{c}{i}"].font = font(10); ws[f"{c}{i}"].alignment = CEN
ps_end = ps + len(areas)
ws[f"B{ps_end+1}"] = "※ 5점 환산 = 영역별 획득/적용배점 × 5 (최소 1점). 증빙을 확인해 멘토 보정 점수에 최종 점수를 적음."
ws[f"B{ps_end+1}"].font = font(9, False, "666666")

# 시장성 7단계 + PoC
ms = ps_end + 3
ws[f"B{ms}"] = "■ 시장성 7단계 점검 (진단 문항 연동)"; ws[f"B{ms}"].font = font(11, True, NAVY)
hdr(ws, ms + 1, "BCDE", ["단계", "점검 내용", "충족 문항", "판정"])
steps = [("①", "시장조사 충분성"), ("②", "수치 제시"), ("③", "단계별 시장 추정(고점)"), ("④", "경쟁사 실명"),
         ("⑤", "경쟁 우위 논리(고점)"), ("⑥", "비즈니스 모델"), ("⑦", "수익 예상치(고점)"), ("PoC", "유료 실증")]
# tag column: need tags in checklist -> store in column O (hidden helper)
for i, (s, d) in enumerate(steps, start=ms + 2):
    ws[f"B{i}"] = s; ws[f"C{i}"] = d
    ws[f"D{i}"] = f'=COUNTIFS({CK}!$O$6:$O${last_item},B{i},{CK}!$H$6:$H${last_item},"예")&" / "&COUNTIF({CK}!$O$6:$O${last_item},B{i})'
    ws[f"E{i}"] = f'=IF(COUNTIFS({CK}!$O$6:$O${last_item},B{i},{CK}!$H$6:$H${last_item},"예")=COUNTIF({CK}!$O$6:$O${last_item},B{i}),"○",IF(COUNTIFS({CK}!$O$6:$O${last_item},B{i},{CK}!$H$6:$H${last_item},"예")>0,"△","✕"))'
    for c in "BCDE": ws[f"{c}{i}"].border = B; ws[f"{c}{i}"].font = font(10); ws[f"{c}{i}"].alignment = CEN
ms_end = ms + 1 + len(steps)

# mentor opinion
op = ms_end + 2
ws[f"B{op}"] = "■ 멘토 진단 의견"; ws[f"B{op}"].font = font(11, True, NAVY)
labels = ["기업 상황 요약", "강점", "개선 필요사항 ①", "개선 필요사항 ②", "개선 필요사항 ③", "처방 1순위", "처방 2순위", "마일스톤 (1개월 / 3개월 / 장기)"]
for i, lb in enumerate(labels, start=op + 1):
    ws[f"B{i}"] = lb; ws[f"B{i}"].font = font(10, True); ws[f"B{i}"].fill = fill(LIGHT); ws[f"B{i}"].border = B; ws[f"B{i}"].alignment = WRAP
    ws.merge_cells(f"C{i}:H{i}")
    ws[f"C{i}"].fill = fill(INPUT); ws[f"C{i}"].border = B; ws[f"C{i}"].alignment = WRAP; ws[f"C{i}"].font = font(10)
    ws.row_dimensions[i].height = 46

# chart
ch = BarChart(); ch.type = "bar"; ch.style = 10
ch.title = "모듈별 달성률"; ch.y_axis.title = None
data = Reference(ws, min_col=6, min_row=8, max_row=8 + len(mod_rows))
cats = Reference(ws, min_col=2, min_row=9, max_row=8 + len(mod_rows))
ch.add_data(data, titles_from_data=True); ch.set_categories(cats)
ch.y_axis.scaling.min = 0; ch.y_axis.scaling.max = 1; ch.y_axis.number_format = "0%"
ch.y_axis.majorGridlines = None
ch.legend = None; ch.roundedCorners = False
ch.x_axis.delete = False; ch.y_axis.delete = False
ch.title.overlay = False
ch.series[0].graphicalProperties.solidFill = NAVY
ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True
ch.height = 7.5; ch.width = 13
ws.add_chart(ch, "I8")

# helper tag column O in checklist (step tags)
ck = wb["2.진단체크리스트"]
ck["O5"] = "7단계"; ck["O5"].font = font(9, True, "FFFFFF"); ck["O5"].fill = fill(NAVY); ck["O5"].alignment = CEN; ck["O5"].border = B
ck.column_dimensions["O"].width = 7
for c, t, w in (("P", "대표\n자가진단", 9), ("Q", "인식 격차", 10)):
    ck[f"{c}5"] = t; ck[f"{c}5"].font = font(9, True, "FFFFFF"); ck[f"{c}5"].fill = fill(AMBER); ck[f"{c}5"].alignment = CEN; ck[f"{c}5"].border = B
    ck.column_dimensions[c].width = w
rr = 6
for mname, overview, items in M:
    rr += 1
    for it in items:
        tag = it[5]
        ck[f"O{rr}"] = tag if tag else None
        ck[f"O{rr}"].font = font(9, False, "666666"); ck[f"O{rr}"].alignment = CEN; ck[f"O{rr}"].border = B
        ck[f"P{rr}"].fill = fill(INPUT); ck[f"P{rr}"].border = B; ck[f"P{rr}"].alignment = CEN; ck[f"P{rr}"].font = font(10)
        dv.add(f"P{rr}")
        ck[f"Q{rr}"] = f'=IF(OR(H{rr}="",P{rr}=""),"",IF(H{rr}=P{rr},"일치",IF(AND(P{rr}="예",H{rr}="아니오"),"과대 인식",IF(AND(P{rr}="아니오",H{rr}="예"),"과소 인식","차이"))))'
        ck[f"Q{rr}"].border = B; ck[f"Q{rr}"].alignment = CEN; ck[f"Q{rr}"].font = font(9, True, "B3261E")
        rr += 1



# 인식 격차 요약 (4.진단결과 하단)
gp = op + len(labels) + 2
ws[f"B{gp}"] = "■ 대표 자가진단 vs 멘토 판정 인식 격차 (P열 자가진단 입력 시 계산)"; ws[f"B{gp}"].font = font(11, True, NAVY)
hdr(ws, gp + 1, "BCDE", ["구분", "문항 수", "의미", ""])
for i, (k, m) in enumerate([("일치", "대표와 멘토 판단이 같음"), ("과대 인식", "대표는 '예', 멘토는 '아니오' — 우선 보완 대상"), ("과소 인식", "대표는 '아니오', 멘토는 '예' — 강점으로 살릴 것")], start=gp + 2):
    ws[f"B{i}"] = k; ws[f"C{i}"] = f'=COUNTIF({CK}!$Q$6:$Q${last_item},B{i})'; ws[f"D{i}"] = m
    ws.merge_cells(f"D{i}:E{i}")
    for c in "BCDE": ws[f"{c}{i}"].border = B; ws[f"{c}{i}"].font = font(10); ws[f"{c}{i}"].alignment = WRAP
    ws[f"B{i}"].alignment = CEN; ws[f"C{i}"].alignment = CEN

# ---------------- 6. 시장환경(PEST) ----------------
ws6 = wb.create_sheet("6.시장환경(PEST)")
title(ws6, "6. 시장환경 리서치 (PEST)", "진단 전에 기업 아이템과 관련된 외부 변화를 수치·출처와 함께 정리하고, 진단 때 확인할 질문으로 연결함.")
ws6.column_dimensions["A"].width = 2
for c, w in zip("BCDEF", [16, 46, 28, 40, 40]): ws6.column_dimensions[c].width = w
hdr(ws6, 5, "BCDEF", ["구분", "핵심 변화 (수치 포함)", "출처 (매체·기관, 날짜)", "우리 사업 시사점 (기회 / 위협)", "진단 확인 질문"])
for i, (k, hint) in enumerate([("P 정치·규제", "법 개정, 인허가, 지역 규제"), ("E 경제", "지출 규모, 가격 수준, 경쟁사 가격"), ("S 사회", "인구·수요 변화, 고객 생활 패턴"), ("T 기술", "대체 서비스, 데이터·개인정보")], start=6):
    ws6[f"B{i}"] = k + "\n(" + hint + ")"; ws6[f"B{i}"].font = font(10, True); ws6[f"B{i}"].fill = fill(LIGHT)
    for c in "BCDEF":
        ws6[f"{c}{i}"].border = B; ws6[f"{c}{i}"].alignment = WRAP
        if c != "B": ws6[f"{c}{i}"].fill = fill(INPUT); ws6[f"{c}{i}"].font = font(10)
    ws6.row_dimensions[i].height = 120
ws6["B11"] = "한 문장 결론"; ws6["B11"].font = font(10, True, "FFFFFF"); ws6["B11"].fill = fill(NAVY); ws6["B11"].alignment = CEN
ws6.merge_cells("C11:F11"); ws6["C11"].fill = fill(INPUT); ws6["C11"].alignment = WRAP; ws6["C11"].font = font(10)
for c in "BCDEF": ws6[f"{c}11"].border = B
ws6.row_dimensions[11].height = 40
ws6["B13"] = "※ 출처는 기사·공공 통계·법령 등 확인 가능한 자료만. 같은 항목에 근거가 여러 개면 한 칸에 줄바꿈으로 적음."
ws6["B13"].font = font(9, False, "666666")

# radar chart for P-S-S-T 12
from openpyxl.chart import RadarChart
rc = RadarChart(); rc.type = "marker"; rc.style = 26
rc.title = "P-S-S-T 12개 영역 (5점)"
rdata = Reference(ws, min_col=6, min_row=ps, max_row=ps_end)
rcats = Reference(ws, min_col=3, min_row=ps + 1, max_row=ps_end)
rc.add_data(rdata, titles_from_data=True); rc.set_categories(rcats)
rc.y_axis.scaling.min = 0; rc.y_axis.scaling.max = 5; rc.y_axis.majorUnit = 1
rc.y_axis.delete = False; rc.x_axis.delete = False
rc.legend = None; rc.roundedCorners = False; rc.title.overlay = False
rc.series[0].graphicalProperties.line.solidFill = AMBER
rc.height = 9; rc.width = 13
ws.add_chart(rc, f"I{ps-1}")

# ---------------- 5. 추천컨설팅 ----------------
ws5 = wb.create_sheet("5.추천컨설팅")
title(ws5, "5. 추천 컨설팅 상품", "진단 문항 중 '아니오'가 많은 영역일수록 우선 추천됨. 판정은 자동, 최종 제안은 멘토가 확정.")
ws5.column_dimensions["A"].width = 2
for c, w in zip("BCDEFGHI", [6, 26, 36, 14, 10, 12, 38, 30]): ws5.column_dimensions[c].width = w
hdr(ws5, 5, "BCDEFGHI", ["No", "컨설팅 상품", "해결하는 문제", "연계 문항 No", "미충족", "추천 판정", "파키라랩 산출물", "연계 가능 지원사업(예시)"])
products = [
 ("시장조사·경쟁분석", "시장 규모와 경쟁 근거가 약해 시장성 점수가 낮음", [2, 5, 6, 7, 8], "시장 규모 추정표, 경쟁사 실명·가격 비교표, 왜 지금 근거 자료", "비즈니스지원단 현장클리닉"),
 ("고객 검증·PoC 설계", "핵심 고객이 불분명하고 유료 실증이 없음", [3, 4, 10, 11, 12], "고객 인터뷰 가이드, 유료 파일럿 설계서, 결과 분석표", "비즈니스지원단 현장클리닉"),
 ("사업계획서·정부지원사업", "지원사업 계획이 없거나 문서 숫자가 맞지 않음", [15, 23, 24, 25], "사업계획서 수정안, 3개년 지원사업 일정표", "K-Startup 원스탑 심화상담"),
 ("BM·가격·원가 설계", "단가·원가·손익분기점 근거가 약함", [16, 17, 22], "단가·원가 시트, 3개년 손익·BEP 모델", "비즈니스지원단 현장클리닉"),
 ("홈페이지·블로그 구축", "검색했을 때 보이는 자사 채널이 없음", [19], "원페이지 홈페이지, 블로그 개설·초기 글 5편, 문의 창구 연결", "파키라랩 직접 제작"),
 ("마케팅·퍼널 운영", "고객 유입·전환 지표를 측정하지 않음", [18, 21], "채널별 퍼널 지표판, SNS·블로그 운영 계획", "비즈니스지원단 현장클리닉"),
 ("B2B 판로·제휴 개척", "협력의향서·발주 같은 문서 증빙이 없음", [20, 33], "B2B 후보 리스트, 제안서, LOI 양식", "비즈니스지원단 현장클리닉"),
 ("자금조달 로드맵", "정책자금·런웨이 관리가 안 됨", [26, 28], "정책자금·보증 매칭표, 월별 자금 계획", "중진공·보증기관 연계"),
 ("IR·투자유치", "IR 자료와 확장 계획 수치가 없음", [27, 29], "IR 덱 진단·수정, 투자자 리스트", "K-Startup 원스탑 심화상담"),
 ("인허가·인증 취득", "등록·허가·인증 요건을 확인하지 않음", [14, 35, 37], "인허가 체크리스트, 인증 취득 일정표", "비즈니스지원단 현장클리닉"),
 ("조직·인사·노무 체계", "1인 운영 과부하, 핵심 인력 계약·채용·노무 관리가 미비함", [31, 32, 36, 38], "역할 분담표, 계약·채용 체크리스트", "비즈니스지원단 현장클리닉"),
]
for i, (name, prob, nos, out, link) in enumerate(products, start=6):
    cells = [f"'2.진단체크리스트'!H{rowmap[n]}" for n in nos]
    nneg = "+".join(f'({c}="아니오")' for c in cells)
    napp = "+".join(f'({c}<>"해당없음")' for c in cells)
    ws5[f"B{i}"] = i - 5; ws5[f"C{i}"] = name; ws5[f"D{i}"] = prob
    ws5[f"E{i}"] = ", ".join(str(n) for n in nos)
    ws5[f"F{i}"] = f"={nneg}"
    ws5[f"G{i}"] = f'=IF(F{i}=0,"-",IF(F{i}>=({napp}),"1순위",IF(F{i}/({napp})>=0.5,"추천","검토")))'
    ws5[f"H{i}"] = out; ws5[f"I{i}"] = link
    for c in "BCDEFGHI":
        ws5[f"{c}{i}"].border = B; ws5[f"{c}{i}"].font = font(10); ws5[f"{c}{i}"].alignment = WRAP
    for c in "BEFG": ws5[f"{c}{i}"].alignment = CEN
    ws5[f"C{i}"].font = font(10, True); ws5[f"G{i}"].font = font(10, True, NAVY)
    ws5.row_dimensions[i].height = 36
end5 = 5 + len(products)
ws5[f"B{end5+2}"] = "※ 1순위 = 연계 문항이 모두 '아니오' · 추천 = 절반 이상 '아니오' · 검토 = 일부 '아니오'. 연계 지원사업은 예시이며 공고와 자격 요건을 확인해야 함."
ws5[f"B{end5+2}"].font = font(9, False, "666666")
ws5[f"B{end5+3}"] = "※ 홈페이지·블로그 구축이 1순위로 나오면 파키라랩이 원페이지 홈페이지와 블로그 초기 세팅을 직접 제작해 MVP 검증 채널로 씀."
ws5[f"B{end5+3}"].font = font(9, False, "666666")
ws5.freeze_panes = "D6"

# print setup
for s in wb.worksheets:
    s.page_setup.orientation = "landscape"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0
    s.sheet_properties.pageSetUpPr.fitToPage = True

import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "파키라랩_기업진단시트.xlsx"
wb.save(OUT)
print("rows", last_item, "total", total_row, "items", no)
