import json
T=json.load(open('timing.json'))
def ts(i):
    s=int(T[i][1]); return f"{s//60}:{s%60:02d}"
ch=[(0,"Mở đầu"),(3,"Luật chơi"),(10,"Tháng đầu: bạn thua nhiều hơn thắng"),(16,"Bạn leo lên: ngày 163 gấp đôi"),(20,"Sụp đổ"),(24,"Vì sao thắng nhiều hơn thua vẫn nghèo đi"),(30,"Cuối năm: ai giàu nhất?"),(36,"Kết quả 60 lần chạy"),(41,"Nếu may mắn 50% / 55% / 60% / 10 năm"),(45,"Tóm lại")]
chap="\n".join(f"{ts(i)} {n}" for i,n in ch)
AI="Lưu ý: đây là mô phỏng giả định trên máy tính với luật chơi đơn giản, không phải nghiên cứu khoa học thật và không phải lời khuyên tài chính hay đầu tư. Tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."
LT="Sẽ Ra Sao Nếu Bạn MAY MẮN Hơn Mọi Người 1%? Thắng Nhiều Hơn Thua, 100 Đồng Còn 26"
long=dict(
 title=LT,
 description=f"""Bạn nghĩ thành công đến từ may mắn hay từ nỗ lực? Nếu được may mắn hơn mọi người 1%, bạn có giàu nhất không?

Thí Nghiệm Hoang Đảo đưa câu hỏi đó vào máy tính: một thị trấn 101 người, ai cũng bắt đầu với 100 đồng xu và chơi tung đồng xu hoàn toàn công bằng, riêng bạn thắng 51%. Kết quả: ngày 163 bạn có 203 đồng, gấp đôi lúc đầu. Nhưng cuối năm bạn thắng 183 ván, thua 180 ván, mà 100 đồng chỉ còn 26 đồng. Và 73/101 người nghèo hơn lúc bắt đầu.

Luật chơi: mỗi ngày mọi người được ghép đôi ngẫu nhiên và tung 1 đồng xu; tiền cược = 10% số xu của người nghèo hơn trong cặp; ai thắng lấy tiền cược. Mọi người thắng 50%, bạn thắng 51%. Tổng số xu không đổi (10.100 đồng). Video kể một lần chạy và tổng kết 60 lần chạy.

{chap}

Kết quả 60 lần chạy (bạn thắng 51%):
• 35/60 lần cuối năm bạn còn ít hơn 100 đồng ban đầu; trung vị khoảng 65 đồng
• 15/60 lần bạn thắng nhiều ván hơn thua mà vẫn nghèo hơn lúc đầu
• Chỉ 2/60 lần bạn giàu nhất thị trấn, 9/60 lần lọt top 10; trung vị khoảng hạng 41/101
• Trung vị 69/101 người nghèo đi; 10 người giàu nhất giữ 43% số xu, 50 người nghèo nhất giữ chưa tới 7%
• Nếu bạn chỉ thắng 50%: trung vị hạng 57, 46/60 lần nghèo đi. Thắng 55%: trung vị hạng 7, 4/60 lần nghèo đi. Thắng 60%: 39/60 lần giàu nhất
• Chơi 10 năm (51%): trung vị bạn còn khoảng 16 đồng; 10 người giàu nhất giữ hơn 92% số xu; 78/101 người còn chưa tới 10 đồng

{AI}

#sẽrasaonếu #mayman #thinghiemhoangdao #mophong""",
 tags=["sẽ ra sao nếu","sẽ ra sao nếu bạn","may mắn","may mắn hay tài năng","người giàu càng giàu","tại sao người giàu càng giàu","người nghèo","tư duy làm giàu","bài học cuộc sống","bài học thành công","xác suất","tung đồng xu","what if","mô phỏng","thí nghiệm hoang đảo","hoạt hình 2d","kiến thức thú vị"],
 planned="2026-12-29T09:30:00+07:00")
SD=f"Bản đầy đủ (9 phút, kể cả kết quả 60 lần chạy): \"{LT}\" trên kênh Thí Nghiệm Hoang Đảo.\n\n"+AI
shorts=[
 dict(name="short1", title="May mắn hơn 1%: ngày 163 gấp đôi tiền, cuối năm 100 đồng còn 26 #shorts #mophong", planned="2026-12-29T11:30:00+07:00",
      description="Bạn thắng 51% mỗi ván, mọi người chỉ 50%. Ngày 163 bạn có 203 đồng, gấp đôi lúc đầu. Cuối năm bạn thắng 183 ván, thua 180 ván, mà chỉ còn 26 đồng. Bạn có tin không?\n\n"+SD),
 dict(name="short2", title="Ai cũng bắt đầu 100 đồng, chơi công bằng: 1 năm sau 73/101 người nghèo đi #shorts", planned="2026-12-29T17:30:00+07:00",
      description="Thắng 1 ván rồi thua 1 ván, 100 đồng thành 110 rồi còn 99. Tiền cược tính theo người nghèo hơn, nên người nghèo liều 10% gia tài mỗi ván, người giàu chỉ liều chút xíu. Trò chơi như vậy có công bằng không?\n\n"+SD),
 dict(name="short3", title="May mắn hơn mọi người 1%? 35/60 lần cuối năm bạn nghèo hơn lúc đầu #shorts", planned="2026-12-29T07:30:00+07:00",
      description="Mô phỏng 60 lần một thị trấn 101 người chơi tung đồng xu, bạn thắng 51%. 35/60 lần bạn kết thúc năm với ít hơn 100 đồng ban đầu; 15/60 lần thắng nhiều hơn thua mà vẫn nghèo đi. Thắng 55% thì trung vị hạng 7. Bạn nghĩ thành công là nhờ may mắn hay nỗ lực?\n\n"+SD),
]
for s in shorts: assert len(s['title'])<=100, (len(s['title']), s['title'])
assert len(long['title'])<=100
long['shorts']=shorts
json.dump(long,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('desc_long.txt','w').write(long['description'])
print(len(long['title']),[len(s['title']) for s in shorts]); print(chap)
