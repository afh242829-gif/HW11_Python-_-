# ==============================================================================
# 作業編號：HW11 Python 語法觀念：數位行銷隨堂實作
# 題目名稱：第三題｜折扣碼轉換報表：零、缺漏、錯誤可以混在一起嗎？
# 姓名：方士杰 | 學號：D1243690
# 檔案名稱：q3_coupon_report.py
# ==============================================================================

# 1. 共用學號輸入設定
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)
print("-" * 50)

# 2. 建立第三題原始資料（依據題目固定公式產生 9 筆批次紀錄）
records = [
    {"id": f"{student_id}-R1", "visits": S + 40, "raw_orders": "4"},
    {"id": f"{student_id}-R2", "visits": S + 20, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": S + 30, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": S + 10, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": S + 10, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,      "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,      "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": S + 10, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": S + 10, "raw_orders": "2"},
]

# ------------------------------------------------------------------------------
# 測試一：R6 的 visits = 2, raw_orders = "3"
# ------------------------------------------------------------------------------
print("學號", student_id, "測試一", "R6設定", records[5])

valid_count = 0
missing_count = 0
format_err_count = 0
range_err_count = 0

total_valid_visits = 0
total_valid_orders = 0

for rec in records:
    raw = rec["raw_orders"]
    visits = rec["visits"]

    # 規則 1：raw_orders is None -> 缺漏
    if raw is None:
        status = "缺漏"
        missing_count += 1
        print(rec["id"], "狀態:", status)
    else:
        # 規則 2：用 int() 轉型，引發 ValueError 時 -> 格式錯誤
        try:
            orders = int(raw)
        except ValueError:
            status = "格式錯誤"
            format_err_count += 1
            print(rec["id"], "狀態:", status)
        else:
            # 規則 3：不符合 0 <= orders <= visits -> 範圍錯誤
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                range_err_count += 1
                print(rec["id"], "狀態:", status)
            # 規則 4：其餘 -> 有效
            else:
                status = "有效"
                valid_count += 1
                total_valid_visits += visits
                total_valid_orders += orders
                if visits == 0:
                    cvr = None
                else:
                    cvr = orders / visits
                print(rec["id"], "狀態:", status, "兌換次數:", orders, "單筆轉換率:", cvr)

if total_valid_visits == 0:
    overall_cvr = None
else:
    overall_cvr = total_valid_orders / total_valid_visits

print("統計筆數 -> 有效:", valid_count, "缺漏:", missing_count, "格式錯誤:", format_err_count, "範圍錯誤:", range_err_count)
print("有效總到站人次:", total_valid_visits, "有效總兌換次數:", total_valid_orders, "加總轉換率:", overall_cvr)
print("-" * 50)

# ------------------------------------------------------------------------------
# 測試二：將 records[5]["visits"] 改成 3，重設所有統計變數重新計算
# ------------------------------------------------------------------------------
records[5]["visits"] = 3
print("學號", student_id, "測試二", "R6設定", records[5])

valid_count = 0
missing_count = 0
format_err_count = 0
range_err_count = 0

total_valid_visits = 0
total_valid_orders = 0

for rec in records:
    raw = rec["raw_orders"]
    visits = rec["visits"]

    if raw is None:
        status = "缺漏"
        missing_count += 1
        print(rec["id"], "狀態:", status)
    else:
        try:
            orders = int(raw)
        except ValueError:
            status = "格式錯誤"
            format_err_count += 1
            print(rec["id"], "狀態:", status)
        else:
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                range_err_count += 1
                print(rec["id"], "狀態:", status)
            else:
                status = "有效"
                valid_count += 1
                total_valid_visits += visits
                total_valid_orders += orders
                if visits == 0:
                    cvr = None
                else:
                    cvr = orders / visits
                print(rec["id"], "狀態:", status, "兌換次數:", orders, "單筆轉換率:", cvr)

if total_valid_visits == 0:
    overall_cvr = None
else:
    overall_cvr = total_valid_orders / total_valid_visits

print("統計筆數 -> 有效:", valid_count, "缺漏:", missing_count, "格式錯誤:", format_err_count, "範圍錯誤:", range_err_count)
print("有效總到站人次:", total_valid_visits, "有效總兌換次數:", total_valid_orders, "加總轉換率:", overall_cvr)