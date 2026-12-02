"""HW10 第2題：兩場電子報活動優惠碼整理。"""


def collect_codes(raw_codes, saved=None):
    """清理優惠碼、保留首次出現順序，且不修改傳入的串列。"""
    result = [] if saved is None else saved.copy()
    for code in raw_codes:
        clean_code = code.strip().upper()
        if clean_code and clean_code not in result:
            result.append(clean_code)
    return result


student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]

saved = ["BASE"]
raw_a = [" welcome" + tail + " ", "vip" + tail, "", "WELCOME" + tail, "   "]
raw_b = [" new" + tail + " ", " welcome" + tail + " "]

activity_a = collect_codes(raw_a, saved=saved)
activity_b = collect_codes(raw_b)

print(f"學號：{student_id}")
print(f"活動A：{activity_a}")
print(f"活動B：{activity_b}")
print(f"原始saved：{saved}")
print(f"原始raw_a：{raw_a}")
print(f"空資料：{collect_codes([])}")
