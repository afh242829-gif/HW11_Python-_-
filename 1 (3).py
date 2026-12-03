# ==============================================================================
# 作業編號：HW11 Python 語法觀念：數位行銷隨堂實作
# 題目名稱：第一題｜廣告素材真的值得加碼嗎？
# 姓名：方士杰 | 學號：D1243690
# 檔案名稱：q1_ad_decision.py
# ==============================================================================

# 1. 共用學號輸入設定
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)
print("-" * 50)

# 2. 建立第一題原始資料
N = 100 + S
CPA_LIMIT = 80 + S
CTR_MIN = 0.02

ads = [
    {"id": f"{student_id}-A", "impressions": 0,     "clicks": 0,           "spend": 0,                        "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100*N, "clicks": 2*N,         "spend": CPA_LIMIT,                "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100*N, "clicks": 2*N,         "spend": 2*CPA_LIMIT,              "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100*N, "clicks": N*(1+S%2),   "spend": CPA_LIMIT,                "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100*N, "clicks": 3*N,         "spend": 2*CPA_LIMIT + 2*(S%3-1), "orders": 2},
]

# ------------------------------------------------------------------------------
# 測試一：CTR_MIN = 0.02
# ------------------------------------------------------------------------------
print("學號", student_id, "測試一", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)

for ad in ads:
    # 優先順序 1：檢查曝光是否為 0（不可用 try/except 代替前置判斷）
    if ad["impressions"] == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = ad["clicks"] / ad["impressions"]
        # 沒有訂單時 CPA 為 None
        if ad["orders"] == 0:
            cpa = None
        else:
            cpa = ad["spend"] / ad["orders"]

        # 優先順序 2：CTR 達標且有訂單、CPA 不高於上限（使用短路的 and）
        if ctr >= CTR_MIN and (ad["orders"] > 0 and ad["spend"] / ad["orders"] <= CPA_LIMIT):
            decision = "加碼"
        # 優先順序 3：其餘 CTR 達門檻者
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        # 優先順序 4：其餘
        else:
            decision = "換素材"

    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)

print("-" * 50)

# ------------------------------------------------------------------------------
# 測試二：CTR_MIN = 0.025（僅調整 CTR 門檻，重新計算）
# ------------------------------------------------------------------------------
CTR_MIN = 0.025
print("學號", student_id, "測試二", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)

for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = ad["clicks"] / ad["impressions"]
        if ad["orders"] == 0:
            cpa = None
        else:
            cpa = ad["spend"] / ad["orders"]

        if ctr >= CTR_MIN and (ad["orders"] > 0 and ad["spend"] / ad["orders"] <= CPA_LIMIT):
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"

    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)