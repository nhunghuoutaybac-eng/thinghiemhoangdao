import json
T = json.load(open('timing.json'))
def ts(i):
    s = int(T[i][1]); return f"{s//60}:{s%60:02d}"
ch = [(0, "Mở đầu"), (3, "Luật chơi"), (10, "Năm đầu: xe, nhà, nghỉ việc"), (13, "Tin trúng số lan đi: 229 lần bị hỏi vay"), (19, "Góp vốn làm ăn"),
      (23, "Hết tiền mặt, bán nhà"), (28, "Tụt dốc: từ giàu nhất đến nghèo nhất"), (33, "10 tỷ đã đi đâu?"), (37, "Kết quả 60 lần chạy"),
      (42, "Nếu giữ bí mật / trúng 1 tỷ / 50 tỷ / giữ gốc"), (46, "Tóm lại")]
chap = "\n".join(f"{ts(i)} {n}" for i, n in ch)
AI = "Lưu ý: đây là mô phỏng giả định trên máy tính với luật chơi đơn giản và các con số do kênh đặt ra, không phải số liệu thật về người trúng số, không phải lời khuyên tài chính hay đầu tư, và không khuyến khích mua vé số. Tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."
LT = "Sẽ Ra Sao Nếu Bạn TRÚNG SỐ 10 Tỷ? Giàu Nhất Thị Trấn 6 Năm, Năm Thứ 8 Nghèo Nhất"
long = dict(
 title=LT,
 description=f"""Nếu trúng số 10 tỷ, việc đầu tiên bạn làm là gì? Và 10 năm sau bạn còn bao nhiêu?

Thí Nghiệm Hoang Đảo đưa câu hỏi đó vào máy tính: một thị trấn tưởng tượng 100 người và bạn, ai cũng đi làm lương 7–20 triệu. Tháng 1 bạn trúng số 10 tỷ. Kết quả lần chạy chính: suốt 6 năm bạn giàu nhất thị trấn, tháng 96 (năm thứ 8) bạn là người nghèo nhất trong 101 người, và sau 10 năm chỉ còn 12 triệu. Người giàu nhất lúc đó là chị Lan, một người họ hàng làm công ăn lương, từng vay bạn 179 triệu.

Luật chơi (đơn vị triệu đồng, mỗi bước 1 tháng, 120 tháng):
• Chi tiêu theo thói quen: muốn tiêu 10 + 1% tài sản mỗi tháng; thói quen tăng nhanh, giảm rất chậm. Mua xe 1 tỷ, nhà 2,5 tỷ; bán gấp chỉ được 85%.
• Tin trúng số lan qua bạn bè (ban đầu 8 người thân biết); người biết chuyện có thể hỏi vay; chỉ 25% món vay được trả lại.
• Người quen rủ góp vốn: 15% vụ lãi gấp rưỡi, 25% hòa vốn, 60% mất trắng.
• Tiền mặt trên 3 tỷ thì có thể nghỉ việc; dưới 300 triệu thì đi làm lại (lương 10 triệu).

Lần chạy chính (seed 44): tháng 14 tiêu gần 105 triệu/tháng (gấp hơn 10 lần ngày trước); 229 lần bị hỏi vay, cho đi khoảng 5,7 tỷ, được trả lại khoảng 1,6 tỷ; 6 vụ làm ăn góp 2,1 tỷ, nhận về 2,3 tỷ; tiêu xài hằng tháng tổng khoảng 6,5 tỷ; bán nhà tháng 50, bán xe tháng 89.

{chap}

Kết quả 60 lần chạy (trúng 10 tỷ):
• 47/60 lần bạn còn ít hơn 80 triệu (nghèo hơn lúc chưa trúng) trước khi hết năm thứ 10; trung vị tháng 95
• 59/60 lần mất vị trí giàu nhất; 43/60 lần sau 10 năm là người nghèo nhất
• 60/60 lần nghỉ việc, 50/60 lần phải bán nhà; trung vị tiêu khoảng 6,2 tỷ, cho vay khoảng 4,4 tỷ; chỉ 12/60 lần làm ăn có lãi
• Giữ bí mật (2 người thân biết): 19/60 lần trắng tay. Trúng 1 tỷ: 60/60 lần tiêu hết, trung vị 34 tháng. Trúng 50 tỷ: 12/60 lần trắng tay
• Luật "giữ gốc" (không nghỉ việc, không mua nhà xe, chỉ tiêu thêm tiền lãi, chỉ giúp người thân, không góp vốn): 0/60 lần trắng tay, trung vị còn khoảng 8,6 tỷ sau 10 năm

{AI}

#sẽrasaonếu #trungso #thinghiemhoangdao #mophong""",
 tags=["sẽ ra sao nếu", "sẽ ra sao nếu bạn", "trúng số", "trúng số 10 tỷ", "trúng số độc đắc", "nếu trúng số", "nếu bạn trúng số",
       "bài học cuộc sống", "chi tiêu", "cho vay tiền", "thói quen chi tiêu", "phát triển bản thân", "what if", "mô phỏng",
       "thí nghiệm hoang đảo", "hoạt hình 2d", "kiến thức thú vị"],
 planned="2026-12-31T09:30:00+07:00")
SD = f"Bản đầy đủ (8 phút, kể cả kết quả 60 lần chạy): \"{LT}\" trên kênh Thí Nghiệm Hoang Đảo.\n\n" + AI
shorts = [
 dict(name="short1", title="Giàu nhất thị trấn 6 năm nhờ trúng số 10 tỷ, năm thứ 8 thành người nghèo nhất #shorts", planned="2026-12-31T11:30:00+07:00",
      tags=["trúng số", "trúng số 10 tỷ", "sẽ ra sao nếu", "mô phỏng", "bài học cuộc sống", "shorts", "thí nghiệm hoang đảo"],
      description="Bạn trúng số 10 tỷ trong một thị trấn 100 người. Suốt 6 năm bạn giàu nhất, tháng 86 tụt xuống hạng 55, tháng 96 là người nghèo nhất. Người giàu nhất lúc đó: một người họ hàng làm công ăn lương, chỉ đi làm và để dành. Nếu là bạn, bạn sẽ làm gì?\n\n" + SD),
 dict(name="short2", title="229 lần bị hỏi vay sau khi trúng số: cho đi 5,7 tỷ, nhận lại 1,6 tỷ #shorts", planned="2026-12-31T17:30:00+07:00",
      tags=["trúng số", "cho vay tiền", "người thân vay tiền", "sẽ ra sao nếu", "mô phỏng", "shorts", "thí nghiệm hoang đảo"],
      description="Mô phỏng: bạn trúng số 10 tỷ và tin lan khắp thị trấn. Năm đầu bị hỏi vay 30 lần, một người họ hàng vay 4 lần tổng 477 triệu; 8 người họ hàng nhận gần 1,8 tỷ. Sau 10 năm: 229 lần bị hỏi vay, cho đi khoảng 5,7 tỷ, chỉ được trả lại khoảng 1,6 tỷ. Bạn có cho người thân vay không?\n\n" + SD),
 dict(name="short3", title="Trúng số 10 tỷ? 47/60 lần bạn trắng tay trước năm thứ 10 #shorts", planned="2026-12-31T07:30:00+07:00",
      tags=["trúng số", "trúng số độc đắc", "sẽ ra sao nếu", "mô phỏng", "bài học cuộc sống", "shorts", "thí nghiệm hoang đảo"],
      description="Mô phỏng 60 lần: bạn trúng số 10 tỷ trong một thị trấn 100 người. 47/60 lần bạn còn ít hơn số tiền trước khi trúng, trước khi hết năm thứ 10; 59/60 lần mất vị trí giàu nhất. Nhưng với luật giữ gốc (chỉ tiêu tiền lãi, không góp vốn): 0/60 lần trắng tay, trung vị còn khoảng 8,6 tỷ. Bạn có giữ được không?\n\n" + SD),
]
for s in shorts: assert len(s['title']) <= 100, (len(s['title']), s['title'])
assert len(long['title']) <= 100
long['shorts'] = shorts
json.dump(long, open('youtube.json', 'w'), ensure_ascii=False, indent=1)
open('desc_long.txt', 'w').write(long['description'])
for s in shorts: open(f"desc_{s['name']}.txt", 'w').write(s['description'])
print(len(long['title']), [len(s['title']) for s in shorts], len(long['description'])); print(chap)
