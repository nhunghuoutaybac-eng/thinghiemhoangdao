import json, re
H = ["Tôi mô phỏng xem sẽ ra sao nếu bạn đặt 10 mục tiêu năm mới. Đến ngày thứ 10, bạn đã bỏ 5 cái. Và tập thể dục, mục tiêu đầu tiên trong danh sách, cả năm không được buổi nào.",
     "Tôi mô phỏng một năm bạn giữ 10 mục tiêu năm mới. Học tiếng Anh, bạn học 258 buổi, thành thói quen từ tháng 3. Vậy mà ngày 19 tháng 10, chỉ vì một ngày tệ, bạn bỏ luôn.",
     "Tôi mô phỏng 60 thị trấn, ai cũng đặt mục tiêu năm mới. Người đặt 1 mục tiêu: 96% giữ được đến cuối năm. Người đặt 10 mục tiêu: trong 6.000 người, không ai giữ được hết."]
REP = {"6.000": "sáu nghìn"}
S = []
for h in H:
    for a, b in REP.items(): h = h.replace(a, b)
    h = re.sub(r"(\d+)%", r"\1 phần trăm", h)
    assert not re.search(r"\d[.,]\d", h); S.append(h)
json.dump({"text": H, "spoken": S}, open("hooks_src.json", "w"), ensure_ascii=False)
print(sum(map(len, S))); print(json.dumps(S, ensure_ascii=False))
