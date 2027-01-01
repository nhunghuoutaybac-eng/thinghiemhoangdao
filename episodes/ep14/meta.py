import json
T = json.load(open('timing.json'))
def ts(i):
    s = int(T[i][1]); return f"{s//60}:{s%60:02d}"
ch = [(0, "Mở đầu"), (3, "Luật chơi"), (10, "46 năm đầu: tiễn 9 người bạn thân"), (15, "Năm 67: giàu nhất thị trấn"), (19, "Cú lật: năm 90 hạng 100/101"),
      (24, "Chút của Lan và 35 năm cô đơn"), (27, "Trở lại đỉnh: năm 252 → năm 500"), (32, "Cái giá: 149 năm không bạn thân"), (35, "Kết quả 60 lần chạy"),
      (39, "Nếu như: chia 3 nơi, cất tiền trong nhà, để dành 30%, luôn mở lòng"), (43, "Tóm lại")]
chap = "\n".join(f"{ts(i)} {n}" for i, n in ch)
AI = "Lưu ý: đây là mô phỏng giả định trên máy tính với luật chơi đơn giản và các con số do kênh đặt ra, không phải dự đoán về người thật và không phải lời khuyên tài chính. Tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."
LT = "Sẽ Ra Sao Nếu Bạn BẤT TỬ? Năm 67 Giàu Nhất Thị Trấn, Năm 90 Gần Nghèo Nhất"
long = dict(
 title=LT,
 description=f"""Nếu được bất tử, sống mãi ở tuổi 25, bạn có nhận không?

Thí Nghiệm Hoang Đảo đưa câu hỏi "sẽ ra sao nếu bạn bất tử" vào máy tính: một thị trấn tưởng tượng 100 người bình thường và một người bất tử là bạn, trong 500 năm. Kết quả lần chạy chính: năm 67 bạn giàu nhất thị trấn; năm 90 bạn đứng thứ 100/101; năm 500 bạn có 2.740 đồng vàng (gấp khoảng 223 lần người ở mức giữa) – nhưng đã tiễn 36 người bạn thân và có 149 năm không còn người bạn thân nào.

Luật chơi (mỗi bước 1 năm, 500 năm; 1 đồng vàng = lương 1 năm của người bình thường):
• Người bình thường đi làm 20–65 tuổi, để dành 5–25%; tuổi thọ trung bình khoảng 75; khi qua đời, một người con ở lại nhận một nửa tài sản.
• Tiền để dành được đem đi làm ăn: lãi trung bình 4%/năm (lên xuống thất thường); mỗi năm 2% khả năng khủng hoảng (cả thị trấn mất một nửa); mỗi người mỗi năm 1% khả năng rủi ro riêng (mất 80%).
• Bạn: lương như người bình thường, để dành 15%, cùng rủi ro; chỉ khác là làm việc mãi và không chia tài sản cho con.
• Bạn thân: tối đa 6 người cùng lúc; mỗi lần một người bạn thân qua đời, độ mở lòng còn 80% và hồi lại rất chậm.

Lần chạy chính (seed 1): năm 1 kết bạn với Lan; 8 năm đầu có 6 bạn thân; đến năm 46 tiễn 9 người (Lan mất năm 44, sau 43 năm làm bạn), độ mở lòng 100% → 17%; năm 63 khủng hoảng vẫn hạng 3; năm 67 giàu nhất; năm 88 và 90 hai lần rủi ro (7,5 → 1,4 → 0,4 đồng vàng), hạng 100/101; 6 lần rủi ro riêng từ năm 88 đến 154; năm 142 kết bạn với chút của Lan; năm 107–141 35 năm liền không bạn thân; năm 252 giàu nhất lại; năm 284 126 → 25 đồng vàng; từ năm 358 luôn đứng đầu; năm 500 có 2.740 đồng vàng, cả dòng họ Lan khoảng 34. Bạn thân: 37 người, tiễn 36; trung bình 2,6 người trong 100 năm đầu, 0,45 trong 100 năm cuối.

{chap}

Kết quả 60 lần chạy:
• 58/60 lần có lúc giàu nhất thị trấn (trung vị năm 117); đứng đầu năm 500: 34/60
• Trung vị trắng tay 5 lần (ít nhất 1, nhiều nhất 9); 26/60 lần từng giàu nhất rồi rơi xuống nửa nghèo
• Trung vị tiễn 44 người bạn thân; 58/60 lần có ít nhất 50 năm không bạn thân (trung vị khoảng 100 năm)
• Chia tài sản ra 3 nơi: trắng tay 2 lần, đứng đầu năm 500 54/60, không lần nào rơi xuống nửa nghèo
• Cất tiền trong nhà (không làm ăn): đứng đầu 4/60, trung vị hạng 19
• Để dành 30%: giàu nhất từ năm 51 (trung vị), trắng tay vẫn 5 lần
• Không bao giờ khép lòng: khoảng 130 bạn thân, tiễn khoảng 125, trung vị 0 năm ở một mình (lâu nhất 7 năm)

{AI}

#sẽrasaonếu #battu #thinghiemhoangdao #mophong""",
 tags=["sẽ ra sao nếu", "sẽ ra sao nếu bạn", "bất tử", "người bất tử", "nếu bạn bất tử", "sống mãi", "điều gì xảy ra nếu", "what if", "kiến thức thú vị",
       "bài học cuộc sống", "tình bạn", "cô đơn", "làm giàu", "mô phỏng", "thí nghiệm hoang đảo", "hoạt hình 2d"],
 planned="2027-01-02T09:30:00+07:00")
SD = f"Bản đầy đủ (8 phút, kể cả kết quả 60 lần chạy): \"{LT}\" trên kênh Thí Nghiệm Hoang Đảo.\n\n" + AI
shorts = [
 dict(name="short1", title="Bất tử ở tuổi 25: năm 67 giàu nhất thị trấn, năm 90 đứng thứ 100/101 #shorts", planned="2027-01-02T11:30:00+07:00",
      tags=["bất tử", "người bất tử", "sẽ ra sao nếu", "mô phỏng", "làm giàu", "shorts", "thí nghiệm hoang đảo"],
      description="Mô phỏng: bạn bất tử trong một thị trấn 100 người. Năm 67 giàu nhất thị trấn; năm 88 rủi ro, 7,5 → 1,4 đồng vàng; năm 90 lại thêm một lần, còn chưa tới nửa đồng vàng, đứng thứ 100/101. Nếu được bất tử, bạn có nhận không?\n\n" + SD),
 dict(name="short2", title="Tiễn 9 người bạn thân trong 46 năm: cái giá của việc không bao giờ già #shorts", planned="2027-01-02T17:30:00+07:00",
      tags=["bất tử", "tình bạn", "sẽ ra sao nếu", "mô phỏng", "bài học cuộc sống", "shorts", "thí nghiệm hoang đảo"],
      description="Mô phỏng 500 năm của một người không bao giờ già: năm 44 người bạn đầu tiên qua đời sau 43 năm làm bạn; đến năm 46 đã tiễn 9 người bạn thân, độ mở lòng rơi từ 100% xuống 17%. Bạn nghĩ bất tử có đáng không?\n\n" + SD),
 dict(name="short3", title="Sống 500 năm, chạy 60 lần: trung vị trắng tay 5 lần, chia tài sản ra 3 nơi còn 2 #shorts", planned="2027-01-02T07:30:00+07:00",
      tags=["bất tử", "sẽ ra sao nếu", "mô phỏng", "quản lý tài chính", "rủi ro", "shorts", "thí nghiệm hoang đảo"],
      description="Mô phỏng 60 lần, mỗi lần một người bất tử sống 500 năm: trung vị trắng tay 5 lần (ít nhất 1, nhiều nhất 9), 26/60 lần từng giàu nhất rồi rơi xuống nửa nghèo. Chia tài sản ra 3 nơi: trắng tay 2 lần, đứng đầu năm 500 trong 54/60 lần. Chỉ minh họa, không phải lời khuyên tài chính. Bạn sẽ giữ tiền thế nào?\n\n" + SD),
]
for s in shorts: assert len(s['title']) <= 100, (len(s['title']), s['title'])
assert len(long['title']) <= 100
long['shorts'] = shorts
json.dump(long, open('youtube.json', 'w'), ensure_ascii=False, indent=1)
open('desc_long.txt', 'w').write(long['description'])
for s in shorts: open(f"desc_{s['name']}.txt", 'w').write(s['description'])
print(len(long['title']), [len(s['title']) for s in shorts], len(long['description'])); print(chap)
