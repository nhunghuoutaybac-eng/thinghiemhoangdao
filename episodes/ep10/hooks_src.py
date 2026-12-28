import json, re
H = ["Tôi mô phỏng xem sẽ ra sao nếu bạn may mắn hơn mọi người 1%. Ngày 163, bạn có 203 đồng, gấp đôi lúc đầu. Nhưng cuối năm, bạn chỉ còn 26 đồng.",
     "Tôi cho một thị trấn 101 người, ai cũng bắt đầu với đúng 100 đồng xu, rồi chơi tung đồng xu hoàn toàn công bằng. Một năm sau, 73 trên 101 người nghèo hơn lúc bắt đầu.",
     "Sẽ ra sao nếu bạn may mắn hơn mọi người 1%? Tôi chạy mô phỏng 60 lần. 35 trên 60 lần, cuối năm bạn còn ít tiền hơn lúc bắt đầu."]
S = [re.sub(r"(\d+)%", r"\1 phần trăm", h) for h in H]
json.dump({"text": H, "spoken": S}, open("hooks_src.json", "w"), ensure_ascii=False)
print(sum(map(len, S))); print(json.dumps(S, ensure_ascii=False))
