import json
H = ["Tôi mô phỏng xem sẽ ra sao nếu mỗi ngày bạn giỏi hơn 1%. Ngày 68, bạn đứng nhất cả thị trấn 1.000 người. Nhưng đến ngày 351, bạn quay về đúng vạch xuất phát.",
     "Hai người bạn cùng bắt đầu thử thách giỏi hơn 1% mỗi ngày, cùng 100 điểm. Một năm sau, một người giỏi gấp gần 23 lần, người kia quay về đúng 100 điểm.",
     "Người ta nói mỗi ngày giỏi hơn 1%, một năm sẽ giỏi gấp 37,8 lần. Tôi chạy mô phỏng 60 lần, và ở 33 lần, bạn quay về đúng vạch xuất phát."]
S = [h.replace("1.000", "một nghìn").replace("37,8", "ba mươi bảy phẩy tám").replace("1%", "1 phần trăm") for h in H]
json.dump({"text": H, "spoken": S}, open("hooks_src.json", "w"), ensure_ascii=False)
print(json.dumps(S, ensure_ascii=False)); print(sum(map(len, S)))
