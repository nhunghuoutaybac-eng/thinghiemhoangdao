import json
H = ["Tôi mô phỏng xem sẽ ra sao nếu bạn tốt với tất cả mọi người. Ngày 123, bạn đứng hạng 99 trên 101 người, gần nghèo nhất thị trấn. Nhưng đến cuối năm, bạn đứng hạng 4.",
     "Tôi mô phỏng một thị trấn 100 người, nơi người ích kỷ không bao giờ giúp ai. Ngày 90, người ích kỷ nhất giàu nhất thị trấn. Cuối năm, anh ta tụt xuống hạng 64.",
     "Người ta nói sống tốt quá thì thiệt. Tôi chạy mô phỏng 60 lần. Sống ích kỷ, tháng đầu bạn đứng hạng 14. Nhưng cuối năm, 59 trên 60 lần bạn rơi xuống nửa dưới thị trấn."]
S = H[:]
json.dump({"text": H, "spoken": S}, open("hooks_src.json", "w"), ensure_ascii=False)
print(sum(map(len, S)))
