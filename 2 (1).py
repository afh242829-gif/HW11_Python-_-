# ==============================================================================
# 作業編號：HW11 Python 語法觀念：數位行銷隨堂實作
# 題目名稱：第二題｜再行銷邀請名單：預算不夠時，還要繼續看嗎？
# 姓名：方士杰 | 學號：D1243690
# 檔案名稱：q2_remarketing_list.py
# ==============================================================================

# 1. 共用學號輸入設定
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)
print("-" * 50)

# 2. 建立第二題原始資料
BUDGET = 100 + S
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                    "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                    "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                    "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                    "unsubscribed": False},
]

# ------------------------------------------------------------------------------
# 測試一：MAX_SENDS = 3
# ------------------------------------------------------------------------------
print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)

remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    # 規則 1：成功發送人數達 MAX_SENDS，立即 break，後面的名單不再檢查
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    # 在可能 continue 前先更新索引與檢查筆數
    i += 1
    checked += 1

    # 規則 2：若這個 ID 已在成功發送名單：記錄 重複，continue
    if person["id"] in sent_ids:
        status = "重複"
        print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    # 規則 3：若 unsubscribed 為 True：記錄 已退訂，continue
    if person["unsubscribed"]:
        status = "已退訂"
        print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    # 規則 4：若成本大於剩餘預算：記錄 預算不足，continue
    if person["cost"] > remaining:
        status = "預算不足"
        print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    # 規則 5：其餘記錄 已發送、扣成本、把 ID 加入成功名單
    status = "已發送"
    remaining -= person["cost"]
    sent_ids.append(person["id"])
    print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("成功ID清單：", sent_ids)
print("總花費：", total_spent, "剩餘預算：", remaining, "實際檢查筆數：", checked, "未檢查筆數：", unchecked)
print("-" * 50)

# ------------------------------------------------------------------------------
# 測試二：MAX_SENDS = 4（重設所有變數，重新執行）
# ------------------------------------------------------------------------------
MAX_SENDS = 4
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)

remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    i += 1
    checked += 1

    if person["id"] in sent_ids:
        status = "重複"
        print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    if person["unsubscribed"]:
        status = "已退訂"
        print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    if person["cost"] > remaining:
        status = "預算不足"
        print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    status = "已發送"
    remaining -= person["cost"]
    sent_ids.append(person["id"])
    print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("成功ID清單：", sent_ids)
print("總花費：", total_spent, "剩餘預算：", remaining, "實際檢查筆數：", checked, "未檢查筆數：", unchecked)