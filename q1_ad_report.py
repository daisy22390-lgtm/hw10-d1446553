"""HW10 第1題：廣告成效報表。"""


def ad_report(impressions, clicks, target=3.0):
    """回傳 CTR 百分比與是否達到門檻；沒有曝光時無法計算 CTR。"""
    if impressions == 0:
        return None, False
    ctr = clicks / impressions * 100
    return ctr, ctr >= target


student_id = input("請輸入完整學號：").strip().upper()
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])

ads = [
    ("搜尋廣告", 1000 + 100 * a, 30 + 5 * b),
    ("社群廣告", 1200 + 100 * b, 24 + 4 * c),
    ("影音廣告", 0, 0),
]
target = 2.5 + 0.1 * c

print(f"學號：{student_id}")
print(f"CTR門檻：{target:.2f}%")
passed_count = 0
for name, impressions, clicks in ads:
    ctr, passed = ad_report(impressions, clicks, target=target)
    ctr_text = "無曝光資料" if ctr is None else f"{ctr:.2f}%"
    print(f"{name}：曝光={impressions}，點擊={clicks}，CTR={ctr_text}，達標={passed}")
    if passed:
        passed_count += 1

print(f"達標廣告數：{passed_count}")
print(f"預設門檻測試：{ad_report(1000, 30)}")
print(f"零點擊測試：{ad_report(1000, 0)}")
