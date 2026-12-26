# 班級：行銷三乙
# 姓名：宋聿修
# 學號：D1575612

def calc_metrics(impressions, clicks, cost, orders):
    if impressions == 0:
        ctr = None
    else:
        ctr = clicks / impressions
    if orders == 0:
        cpa = None
    else:
        cpa = cost / orders
    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    if impressions == 0:
        return "尚無曝光"
    elif ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    elif ctr >= ctr_min:
        return "觀察轉換"
    else:
        return "換素材"


ads = [
    {"campaign": " A_Search ", "impressions": 1000, "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000, "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0, "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500, "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000, "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000, "clicks": 0, "cost": 0, "orders": 0},
]
CTR_MIN = 0.03
CPA_LIMIT = 100

# 四組測試使用相同流程，保留原始 ads。
tests = [
    ("測試一", ads, CTR_MIN, CPA_LIMIT),
    ("測試二", ads, 0.04, CPA_LIMIT),
    ("測試三", [ads[2]], CTR_MIN, CPA_LIMIT),
    ("測試四", [], CTR_MIN, CPA_LIMIT),
]

for test_name, current_ads, ctr_min, cpa_limit in tests:
    boost_names = []
    counts = {"尚無曝光": 0, "加碼": 0, "觀察轉換": 0, "換素材": 0}
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0
    print(f"{test_name}  CTR門檻={ctr_min:.2%}  CPA上限={cpa_limit}")

    for ad in current_ads:
        name = ad["campaign"].strip().lower()
        ctr, cpa = calc_metrics(ad["impressions"], ad["clicks"], ad["cost"], ad["orders"])
        decision = decide(ad["impressions"], ctr, cpa, ctr_min, cpa_limit)
        counts[decision] += 1
        if decision == "加碼":
            boost_names.append(name)
        total_impressions += ad["impressions"]
        total_clicks += ad["clicks"]
        total_cost += ad["cost"]
        total_orders += ad["orders"]
        ctr_text = "NA" if ctr is None else f"{ctr:.2%}"
        cpa_text = "NA" if cpa is None else f"{cpa:.2f}"
        print(f"{name}  CTR={ctr_text}  CPA={cpa_text}  建議={decision}")

    overall_ctr, overall_cpa = calc_metrics(total_impressions, total_clicks, total_cost, total_orders)
    overall_ctr_text = "NA" if overall_ctr is None else f"{overall_ctr:.2%}"
    overall_cpa_text = "NA" if overall_cpa is None else f"{overall_cpa:.2f}"
    print(f"廣告數：{len(current_ads)}")
    print(f"分類筆數：{counts}")
    print(f"分類合計：{counts['尚無曝光'] + counts['加碼'] + counts['觀察轉換'] + counts['換素材']}")
    print(f"加碼名單：{boost_names}")
    print(f"總曝光：{total_impressions}  總點擊：{total_clicks}  總花費：{total_cost}  總訂單：{total_orders}")
    print(f"整體CTR={overall_ctr_text}  整體CPA={overall_cpa_text}")
    print()
