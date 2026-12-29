import json, re
H = ["Tôi mô phỏng xem sẽ ra sao nếu bạn xuyên không về một làng cổ với kiến thức hiện đại. Ba năm liền không ai nghe bạn, cho tới khi bạn làm ra một thứ vô dụng từ cây kim khâu.",
     "Sẽ ra sao nếu bạn xuyên không về một làng cổ và quyết làm ra chiếc máy in? Bạn thất bại 13 lần, mất hơn 7 năm, và nó không giữ thêm được ai.",
     "Tôi cho bạn xuyên không về một làng cổ, rồi so với một làng giống hệt nhưng không có bạn. Năm thứ 6 trời hạn: làng kia 14 người chết đói, làng của bạn không một ai."]
S = [re.sub(r"(\d+)%", r"\1 phần trăm", h) for h in H]
json.dump({"text": H, "spoken": S}, open("hooks_src.json", "w"), ensure_ascii=False)
print(sum(map(len, S)))
