import json, re
H = ["Tôi mô phỏng xem sẽ ra sao nếu bạn trúng số 10 tỷ, trong một thị trấn 100 người. Suốt 6 năm, bạn là người giàu nhất. Đến năm thứ 8, bạn là người nghèo nhất.",
     "Sẽ ra sao nếu bạn trúng số 10 tỷ và cả thị trấn đều biết? Bạn bị hỏi vay 229 lần, cho đi khoảng 5,7 tỷ, và chỉ được trả lại khoảng 1,6 tỷ.",
     "Tôi cho bạn trúng số 10 tỷ, rồi chạy mô phỏng 60 lần, mỗi lần 10 năm. 47 trên 60 lần, bạn trắng tay, nghèo hơn cả lúc chưa trúng số."]
REP = {"5,7 tỷ": "năm phẩy bảy tỷ", "1,6 tỷ": "một phẩy sáu tỷ"}
S = []
for h in H:
    for a, b in REP.items(): h = h.replace(a, b)
    assert not re.search(r"\d[.,]\d", h); S.append(h)
json.dump({"text": H, "spoken": S}, open("hooks_src.json", "w"), ensure_ascii=False)
print(sum(map(len, S))); print(json.dumps(S, ensure_ascii=False))
