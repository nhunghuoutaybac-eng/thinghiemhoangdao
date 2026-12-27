import json
T=json.load(open('timing.json'))
def ts(i):
    s=int(T[i][1]); return f"{s//60}:{s%60:02d}"
ch=[(0,"Mở đầu"),(3,"Luật chơi"),(12,"Tháng đầu: người ích kỷ dẫn trước"),(17,"Làn sóng ích kỷ"),(22,"Ngày 123: hạng 99/101"),(23,"Bước ngoặt"),(29,"Bạn leo lên"),(31,"Vì sao vượt cả người sòng phẳng"),(35,"Cuối năm"),(40,"Kết quả 60 lần chạy"),(43,"Nếu bạn ích kỷ / sòng phẳng"),(46,"Tóm lại")]
chap="\n".join(f"{ts(i)} {n}" for i,n in ch)
AI="Lưu ý: đây là mô phỏng giả định trên máy tính với luật chơi đơn giản, không phải nghiên cứu khoa học thật. Tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."
long=dict(
 title="Sẽ Ra Sao Nếu Bạn TỐT VỚI TẤT CẢ Mọi Người? Ngày 123 Gần Nghèo Nhất, Cuối Năm Hạng 4",
 description=f"""Ngoài đời bạn là người tốt bụng, sòng phẳng hay ích kỷ? Và bạn có tin "sống tốt quá thì thiệt" không?

Người ta hay nói sống tốt quá thì thiệt. Thí Nghiệm Hoang Đảo đưa câu nói đó vào máy tính: một thị trấn 100 người với người tốt bụng, người sòng phẳng và người ích kỷ, còn bạn thì tốt với tất cả mọi người. Kết quả: ngày 90 người ích kỷ nhất giàu nhất thị trấn, ngày 123 bạn đứng hạng 99/101. Nhưng cuối năm, bạn đứng hạng 4, còn người ích kỷ kia tụt xuống hạng 64.

Luật chơi: mỗi ngày mỗi người gặp ngẫu nhiên 3 người; giúp thì mất 1 đồng xu, người được giúp nhận 3 đồng. Tốt bụng luôn giúp; sòng phẳng giúp trừ khi lần trước người kia không giúp mình; ích kỷ không bao giờ giúp. 5% lần định giúp nhưng quên/bận. Cuối mỗi tháng, mỗi người có thể bắt chước cách sống của người kiếm nhiều hơn mình. Bạn luôn tốt bụng, không bao giờ đổi. Video kể một lần chạy và tổng kết 60 lần chạy.

{chap}

Kết quả 60 lần chạy:
• 55/60 lần bạn tốt bụng có lúc rơi vào nhóm 10 người nghèo nhất; 25/60 lần từng nghèo nhất thị trấn
• Nhưng cuối năm 56/60 lần bạn ở nửa trên, trung vị khoảng hạng 22; 0/60 lần đứng nhất
• Nếu bạn sống ích kỷ: tháng đầu trung vị hạng 14 (25 lần top 10), cuối năm trung vị hạng 74, 59/60 lần ở nửa dưới; 53/60 lần kiếm ít hơn bạn tốt bụng
• Nếu bạn sống sòng phẳng: giữa năm trung vị khoảng hạng 18 (tốt bụng: 89), cuối năm khoảng hạng 28 (tốt bụng: khoảng 22); 39/60 lần bạn tốt bụng xếp trên

{AI}

#sẽrasaonếu #baihoccuocsong #thinghiemhoangdao #mophong""",
 tags=["sẽ ra sao nếu","sẽ ra sao nếu bạn","sống tốt","người tốt","lòng tốt","sống tốt có thiệt không","người ích kỷ","sòng phẳng","bài học cuộc sống","cách sống khôn ngoan","lý thuyết trò chơi","game theory","what if","mô phỏng","thí nghiệm hoang đảo","hoạt hình 2d","kiến thức thú vị"],
 planned="2026-12-28T09:30:00+07:00")
SD="Bản đầy đủ (8 phút, kể cả kết quả 60 lần chạy): \"Sẽ Ra Sao Nếu Bạn TỐT VỚI TẤT CẢ Mọi Người?\" trên kênh Thí Nghiệm Hoang Đảo.\n\n"+AI
shorts=[
 dict(name="short1", title="Tốt với tất cả mọi người: ngày 123 hạng 99/101, cuối năm hạng 4 #shorts #mophong", planned="2026-12-28T11:30:00+07:00",
      description="Bạn giúp tất cả mọi người, kể cả người không bao giờ giúp lại. Ngày 123 bạn đứng hạng 99/101, gần nghèo nhất thị trấn. Cuối năm, hạng 4. Bạn có làm được không?\n\n"+SD),
 dict(name="short2", title="Ngày 90 người ích kỷ giàu nhất thị trấn, cuối năm tụt xuống hạng 64 #shorts", planned="2026-12-28T17:30:00+07:00",
      description="Người ích kỷ không bao giờ giúp ai và giàu nhất thị trấn ngày 90. Nhưng người sòng phẳng có trí nhớ, và đến tháng thứ tư, sống ích kỷ không còn lời nữa. Bạn tin không?\n\n"+SD),
 dict(name="short3", title="Sống ích kỷ: tháng đầu hạng 14, cuối năm 59/60 lần rơi xuống nửa dưới #shorts", planned="2026-12-28T07:30:00+07:00",
      description="Mô phỏng 60 lần một thị trấn 100 người. Sống ích kỷ, tháng đầu bạn đứng hạng 14; cuối năm 59/60 lần ở nửa dưới. Sống tốt với tất cả: 55/60 lần có lúc rơi vào 10 người nghèo nhất, nhưng cuối năm 56/60 lần ở nửa trên. Bạn chọn kiểu nào?\n\n"+SD),
]
for s in shorts: assert len(s['title'])<=100, (len(s['title']), s['title'])
assert len(long['title'])<=100
long['shorts']=shorts
json.dump(long,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('desc_long.txt','w').write(long['description'])
print(len(long['title']),[len(s['title']) for s in shorts]); print(chap)
