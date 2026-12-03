# 作業編號：HW11
# 姓名：松野泰知
# 學號：D1468880

# 共用學號輸入設定
student_id = input("請輸入學號：").strip()
last_three = int(student_id[-3:])
S = last_three

# 第一題原始資料與門檻設定
CPA_LIMIT = 960
ads = [
    {"id": f"{student_id}-A", "impressions": 0, "clicks": 0, "spend": 500, "orders": 0},
    {"id": f"{student_id}-B", "impressions": 98000, "clicks": 1960, "spend": 1200, "orders": 0},
    {"id": f"{student_id}-C", "impressions": 40000 + S * 10, "clicks": 800 + S, "spend": 1920, "orders": 2},
    {"id": f"{student_id}-D", "impressions": 30000, "clicks": 300, "spend": 2400, "orders": 5},
    {"id": f"{student_id}-E", "impressions": 50000, "clicks": 1500, "spend": 2880, "orders": 3},
]

# 測試一
CTR_MIN = 0.02
print("學號", student_id, "測試一", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)

for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = ad["clicks"] / ad["impressions"]
        if ad["orders"] > 0:
            cpa = ad["spend"] / ad["orders"]
        else:
            cpa = None

        if ctr >= CTR_MIN and ad["orders"] > 0 and cpa <= CPA_LIMIT:
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"

    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)

# 測試二
CTR_MIN = 0.025
print("學號", student_id, "測試二", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)

for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = ad["clicks"] / ad["impressions"]
        if ad["orders"] > 0:
            cpa = ad["spend"] / ad["orders"]
        else:
            cpa = None

        if ctr >= CTR_MIN and ad["orders"] > 0 and cpa <= CPA_LIMIT:
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"

    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)