import json
T=json.load(open('timing.json'))
def ts(i):
    s=int(T[i][1]); return f"{s//60}:{s%60:02d}"
ch=[(0,"Mở đầu"),(3,"Luật chơi"),(11,"Những ngày đầu"),(15,"Đứng nhất thị trấn"),(17,"Linh vượt lên"),(21,"Ngày 171"),(27,"Bỏ cuộc rồi sụp đổ"),(30,"Còn Linh thì sao?"),(33,"Kết quả 60 lần chạy"),(38,"Vì sao không ai đạt 37,8 lần"),(41,"Luật không nghỉ 2 ngày liền"),(44,"Tóm lại")]
chap="\n".join(f"{ts(i)} {n}" for i,n in ch)
AI="Lưu ý: đây là mô phỏng giả định trên máy tính với luật chơi đơn giản, không phải nghiên cứu khoa học thật. Tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."
long=dict(
 title="Sẽ Ra Sao Nếu Mỗi Ngày Bạn GIỎI HƠN 1%? Ngày 68 Đứng Nhất, Ngày 351 Về Lại Vạch Xuất Phát",
 description=f"""Nếu bắt đầu thử thách giỏi hơn 1% mỗi ngày từ ngày mai, bạn sẽ luyện kỹ năng gì, và bạn nghĩ mình trụ được bao lâu?

Người ta nói mỗi ngày tiến bộ 1%, sau một năm bạn giỏi gấp 37,8 lần. Thí Nghiệm Hoang Đảo đưa câu nói đó vào máy tính, có thêm động lực, những ngày lười, ốm và bận. Kết quả: ngày 68 bạn đứng nhất thị trấn 1.000 người, ngày 206 bạn bỏ cuộc, và ngày 351 bạn quay về đúng 100 điểm. Còn Linh, người bắt đầu giống hệt bạn, cuối năm giỏi gấp gần 23 lần.

Luật chơi: ngày tập +1%, ngày nghỉ −1% (không tụt dưới mức ban đầu). Ngày đầu 95% khả năng bạn tập; tập đủ 7 ngày liền và mỗi lần tiến bộ thêm 10% thì động lực tăng; nghỉ vì lười, nhất là nghỉ 2 ngày liền, thì động lực giảm; mỗi ngày 1/40 khả năng ốm/bận phải nghỉ 1–4 ngày; động lực dưới 20% là bỏ cuộc. Video kể một lần chạy và tổng kết 60 lần chạy.

{chap}

Kết quả 60 lần chạy:
• 45/60 lần bạn bỏ cuộc (trung vị ngày 130)
• 39/60 lần từng đứng nhất thị trấn (trung vị ngày 80), nhưng chỉ 21/60 lần còn đứng nhất cuối năm
• 33/60 lần sau một năm quay về đúng 100 điểm – trung vị: không giỏi hơn chút nào
• 15 lần không bỏ cuộc: gấp 13,9 đến 27,4 lần; không lần nào đạt 37,8 lần
• Thêm một luật "không bao giờ nghỉ 2 ngày liền": bỏ cuộc 45 → 18 lần, đứng nhất cuối năm 21 → 46 lần, trung vị gấp hơn 17 lần

{AI}

#sẽrasaonếu #phattrienbanthan #thinghiemhoangdao #mophong""",
 tags=["sẽ ra sao nếu","sẽ ra sao nếu bạn","mỗi ngày tiến bộ 1%","giỏi hơn 1% mỗi ngày","phát triển bản thân","thay đổi bản thân","thói quen","kỷ luật","động lực","bài học cuộc sống","1% better every day","what if","mô phỏng","thí nghiệm hoang đảo","hoạt hình 2d","kiến thức thú vị"],
 planned="2026-12-27T09:30:00+07:00")
SD="Bản đầy đủ (8 phút, kể cả kết quả 60 lần chạy) trên kênh Thí Nghiệm Hoang Đảo.\n\n"+AI
shorts=[
 dict(name="short1", title="Ngày 68 đứng nhất thị trấn 1.000 người, ngày 351 về lại vạch xuất phát #shorts #mophong", planned="2026-12-27T11:30:00+07:00",
      description="Mỗi ngày giỏi hơn 1%, ngày 68 bạn đứng nhất cả thị trấn. Rồi ngày 206 bạn bỏ cuộc, và ngày 351 trình độ quay về đúng 100 điểm. Bạn nghĩ mình trụ được bao lâu?\n\n"+SD),
 dict(name="short2", title="Cùng giỏi hơn 1% mỗi ngày: 1 năm sau, người gấp gần 23 lần, người về lại 100 điểm #shorts", planned="2026-12-27T17:30:00+07:00",
      description="Hai người bạn cùng bắt đầu với 100 điểm. Một người tập 340 ngày, người kia 176 ngày rồi bỏ cuộc. Kết quả chênh nhau gần 23 lần. Bạn giống ai hơn?\n\n"+SD),
 dict(name="short3", title="Giỏi hơn 1% mỗi ngày? 33/60 lần bạn về lại đúng vạch xuất phát #shorts #phattrienbanthan", planned="2026-12-27T07:30:00+07:00",
      description="Lý thuyết nói 1% mỗi ngày = gấp 37,8 lần sau một năm. Mô phỏng 60 lần có động lực, ngày lười, ngày ốm: 33 lần bạn quay về đúng 100 điểm. Nhưng chỉ một luật – không nghỉ 2 ngày liền – giảm số lần bỏ cuộc từ 45 xuống 18. Bạn sẽ luyện kỹ năng gì?\n\n"+SD),
]
for s in shorts: assert len(s['title'])<=100, (len(s['title']), s['title'])
assert len(long['title'])<=100
long['shorts']=shorts
json.dump(long,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('desc_long.txt','w').write(long['description'])
print(len(long['title'])); print(chap)
