import json
T=json.load(open('timing.json'))
def ts(i):
    s=int(T[i][1]); return f"{s//60}:{s%60:02d}"
ch=[(0,"Mở đầu"),(3,"Luật chơi: 10 thứ bạn biết làm"),(11,"3 năm không ai nghe bạn"),(17,"Cây kim khâu"),(21,"Làng bắt đầu thay đổi"),(25,"Năm mất mùa"),(29,"Chiếc máy in: 13 lần thất bại"),(33,"Sau 20 năm"),(37,"Kết quả 60 lần chạy"),(40,"Bỏ từng thứ một: thứ nào quan trọng nhất?"),(42,"Nếu làm máy in trước?"),(45,"Tóm lại")]
chap="\n".join(f"{ts(i)} {n}" for i,n in ch)
AI="Lưu ý: đây là mô phỏng giả định trên máy tính với luật chơi đơn giản và các con số do kênh đặt ra, không phải lịch sử thật của nơi nào và không phải nghiên cứu khoa học thật. Ngôi làng là tưởng tượng; tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."
LT="Sẽ Ra Sao Nếu Bạn XUYÊN KHÔNG Về Làng Cổ Với Kiến Thức Hiện Đại? Thứ Cứu Cả Làng Là Cây Kim Khâu"
long=dict(
 title=LT,
 description=f"""Nếu được xuyên không về làng cổ, bạn sẽ làm thứ gì đầu tiên để cả làng tin bạn? Kiến thức hiện đại có cứu được ai không, nếu không ai chịu nghe?

Thí Nghiệm Hoang Đảo đưa câu hỏi đó vào máy tính: một ngôi làng cổ tưởng tượng 100 người, bạn biết làm 10 thứ hiện đại (đun sôi nước, xà phòng, phân ủ, luân canh, xe cút kít, kho lương, guồng nước, la bàn từ kim khâu, pin chanh, máy in). Kết quả: gần 3 năm đầu gần như không ai làm theo bạn. Tháng 34, một cây kim khâu biết chỉ hướng làm điểm tin tưởng tăng từ khoảng 8 lên 27. Sau 20 năm, làng của bạn có 136 người, làng giống hệt nhưng không có bạn chỉ còn 73. Còn chiếc máy in: 13 lần thất bại, hơn 7 năm, không thêm một hạt lúa.

Luật chơi: mỗi thứ cần số tháng làm việc và có thể hỏng (xà phòng thành công 40% mỗi lần thử, máy in 25%); việc lớn cần người phụ (kho lương 4, guồng nước 8, máy in 3) và chỉ người đủ tin bạn mới giúp; dân làng chỉ dùng thứ bạn làm nếu tin bạn; niềm tin tăng khi thấy điều kỳ diệu hoặc lợi ích tận mắt, giảm khi bạn thất bại, và lan qua bạn bè. Mùa màng ngẫu nhiên, giống hệt ở làng không có bạn. Video kể một lần chạy và tổng kết 60 lần chạy.

{chap}

Kết quả 60 lần chạy:
• 59/60 lần, sau 20 năm làng có bạn đông người hơn; trung vị 113 người so với 83 người
• Làng không có bạn tụt dưới 100 người 55/60 lần
• Cộng 60 lần: 1.461 người chết đói ở làng không có bạn, 230 ở làng có bạn
• Trung vị phải đến năm thứ 6 mới có một nửa người lớn chịu đun sôi nước uống
• Bỏ máy in: dân số trung vị vẫn khoảng 113. Bỏ la bàn (cây kim khâu): khoảng 97, chết đói trung vị từ khoảng 3 lên 13; 52/60 lần làng nhỏ hơn
• Làm máy in trước tiên: khoảng 107 người, 7 người chết đói. La bàn trước rồi xen kẽ: khoảng 109 người, 3 người chết đói

{AI}

#sẽrasaonếu #xuyenkhong #thinghiemhoangdao #mophong""",
 tags=["sẽ ra sao nếu","sẽ ra sao nếu bạn","xuyên không","xuyên không về quá khứ","xuyên không về làng cổ","kiến thức hiện đại","what if","nếu bạn xuyên không","làng cổ","phát minh","la bàn","máy in","bài học cuộc sống","kiến thức thú vị","mô phỏng","thí nghiệm hoang đảo","hoạt hình 2d"],
 planned="2026-12-30T09:30:00+07:00")
SD=f"Bản đầy đủ (8 phút, kể cả kết quả 60 lần chạy): \"{LT}\" trên kênh Thí Nghiệm Hoang Đảo.\n\n"+AI
TG=["xuyên không","sẽ ra sao nếu","kiến thức hiện đại","mô phỏng","shorts","thí nghiệm hoang đảo","làng cổ"]
shorts=[
 dict(name="short1", title="Xuyên không về làng cổ: 3 năm không ai nghe bạn, cho tới khi bạn làm 1 cây kim khâu #shorts", planned="2026-12-30T11:30:00+07:00", tags=TG+["la bàn"],
      description="Bạn biết làm xà phòng, guồng nước, cả máy in, nhưng gần 3 năm đầu gần như không ai làm theo. Tháng 34, một cây kim khâu đặt trên chiếc lá nổi biết chỉ hướng: điểm tin tưởng của cả làng từ khoảng 8 vọt lên 27. Nếu là bạn, bạn sẽ làm gì đầu tiên?\n\n"+SD),
 dict(name="short2", title="Xuyên không làm máy in: 13 lần thất bại, hơn 7 năm, không thêm 1 hạt lúa #shorts", planned="2026-12-30T17:30:00+07:00", tags=TG+["máy in"],
      description="Bạn bắt đầu làm máy in từ tháng 52. 13 lần thất bại, niềm tin của cả làng tụt từ khoảng 58 xuống 29. Hơn 7 năm sau máy in chạy được, nhưng trong mô phỏng nó không thêm một hạt lúa nào: bỏ nó đi, làng vẫn có khoảng 134 người. Có đáng để làm không?\n\n"+SD),
 dict(name="short3", title="Xuyên không về làng cổ: năm hạn hán, làng kia 14 người chết đói, làng của bạn 0 #shorts", planned="2026-12-30T07:30:00+07:00", tags=TG+["xuyên không về quá khứ"],
      description="Hai ngôi làng giống hệt, cùng những năm mất mùa, chỉ khác là một làng có bạn mang theo kiến thức hiện đại. Năm thứ 6 trời hạn: làng kia 14 người chết đói, làng của bạn không ai. Sau 20 năm: 136 người so với 73. Nếu xuyên không, bạn sẽ mang theo kiến thức gì?\n\n"+SD),
]
for s in shorts: assert len(s['title'])<=100, (len(s['title']), s['title'])
assert len(long['title'])<=100, len(long['title'])
long['shorts']=shorts
json.dump(long,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('desc_long.txt','w').write(long['description'])
print(len(long['title']),[len(s['title']) for s in shorts]); print(chap)
