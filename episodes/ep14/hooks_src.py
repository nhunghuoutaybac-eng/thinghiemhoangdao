import json, re
H = ["Tôi mô phỏng xem sẽ ra sao nếu bạn bất tử, sống mãi ở tuổi 25 trong một thị trấn 100 người. Năm thứ 67, bạn giàu nhất thị trấn. Chỉ 23 năm sau, bạn đứng thứ 100 trên 101 người.",
     "Tôi mô phỏng 500 năm của một người không bao giờ già. Chỉ trong 46 năm đầu, bạn đã tiễn 9 người bạn thân, và độ mở lòng của bạn rơi từ 100% xuống 17%.",
     "Tôi cho một người bất tử sống 500 năm, rồi chạy lại 60 lần. Trung vị, bạn trắng tay 5 lần. Nhưng chỉ cần chia tài sản ra ba nơi, con số đó còn 2."]
S = []
for h in H:
    h = re.sub(r"(\d+)%", r"\1 phần trăm", h)
    assert not re.search(r"\d[.,]\d", h); S.append(h)
json.dump({"text": H, "spoken": S}, open("hooks_src.json", "w"), ensure_ascii=False)
print(sum(map(len, S))); print(json.dumps(S, ensure_ascii=False))
