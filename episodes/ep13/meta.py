import json
T = json.load(open('timing.json'))
def ts(i):
    s = int(T[i][1]); return f"{s//60}:{s%60:02d}"
ch = [(0, "Mở đầu"), (3, "Luật chơi"), (10, "10 ngày đầu: còn 5/10"), (16, "Tháng 1–3: những thói quen đầu tiên"), (21, "Hai người hàng xóm: 1 và 3 mục tiêu"),
      (24, "Cú lật: 2 thói quen mất vì vài ngày tệ"), (28, "Ngày 31/12: còn lại gì?"), (32, "Kết quả 60 lần chạy"), (36, "Cả thị trấn: 1 đến 10 mục tiêu"),
      (40, "Muốn tập thể dục thì sao? / Thêm dần mỗi tháng"), (43, "Tóm lại")]
chap = "\n".join(f"{ts(i)} {n}" for i, n in ch)
AI = "Lưu ý: đây là mô phỏng giả định trên máy tính với luật chơi đơn giản và các con số do kênh đặt ra, không phải số liệu khảo sát thật về con người và không phải lời khuyên y tế hay tâm lý. Tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."
LT = "Sẽ Ra Sao Nếu Bạn Đặt 10 MỤC TIÊU NĂM MỚI? Ngày 10 Bỏ Một Nửa, Tập Thể Dục 0 Buổi"
long = dict(
 title=LT,
 description=f"""Năm nay bạn đặt mấy mục tiêu năm mới? Và cuối năm bạn còn giữ được mấy cái?

Thí Nghiệm Hoang Đảo đưa câu hỏi đó vào máy tính: một thị trấn tưởng tượng 1.000 người, ai cũng đặt mục tiêu năm mới (từ 1 đến 10 mục tiêu), còn bạn đặt cả 10: tập thể dục, đọc sách, dậy 6 giờ, học tiếng Anh, bỏ trà sữa, tiết kiệm 50 nghìn, ngủ trước 23 giờ, uống đủ nước, viết nhật ký, bớt lướt điện thoại. Kết quả lần chạy chính: ngày 10 bạn đã bỏ 5 mục tiêu; tập thể dục cả năm 0 buổi; cuối năm còn 3 mục tiêu, đều là việc dễ. Anh Khoa, người hàng xóm chỉ đặt 1 mục tiêu là tập thể dục, tập 364 buổi.

Luật chơi (mỗi bước 1 ngày, 365 ngày):
• Mỗi mục tiêu tốn "sức tự giác" mỗi ngày; việc khó (tập thể dục, bớt lướt điện thoại) tốn gấp 3 việc dễ (uống nước, tiết kiệm).
• Sức tự giác mỗi ngày có hạn; ngày 1/1 hăng hái gấp rưỡi, rồi giảm dần; khoảng 10% số ngày là ngày tệ (ốm, bận, mệt).
• Làm lặp lại thì thành thói quen, càng quen càng ít tốn sức; bỏ một ngày thì độ quen giảm.
• Mỗi ngày làm việc dễ trước đến khi hết sức; bỏ k ngày liền thì xác suất bỏ hẳn là 6% × k; mỗi lần bỏ hẳn một mục tiêu, động lực giảm cho mọi mục tiêu còn lại.

Lần chạy chính (seed 53): ngày 1 làm được 7/10 việc; ngày 2 bỏ trà sữa, ngày 3 bỏ tập thể dục, ngày 5 bỏ bớt lướt điện thoại và ngủ sớm, ngày 10 bỏ dậy 6 giờ; ngày 40–71 năm thói quen hình thành; ngày 271 bỏ viết nhật ký (sau 256 lần), ngày 292 bỏ học tiếng Anh (sau 258 buổi) vì một ngày tệ; cuối năm còn đọc sách, tiết kiệm, uống nước (tổng 1.607 lượt làm trong năm). Chị Mai (3 mục tiêu) giữ đủ cả 3, tập 344 buổi.

{chap}

Kết quả 60 lần chạy (bạn đặt 10 mục tiêu):
• Không lần nào giữ được quá 4 mục tiêu; trung vị 3; trung vị ngày 10 đã bỏ một nửa danh sách
• Tập thể dục, dậy 6 giờ, ngủ trước 23 giờ, bớt lướt điện thoại: 0/60 lần giữ được; 54/60 lần cả năm không tập buổi nào
• Tiết kiệm 50 nghìn 60/60, uống đủ nước 55/60, đọc sách 45/60
• Cả thị trấn (60 thị trấn, 6.000 người mỗi mức): đặt 1 mục tiêu 96% giữ được; 2 mục tiêu 61% giữ cả hai; 3 mục tiêu khoảng 1/5 giữ cả ba; 5 mục tiêu khoảng 2/1.000; từ 6 trở lên 0. Trung bình giữ được: 10 mục tiêu ≈ 3,2; 3 mục tiêu ≈ 2
• Tập thể dục giữ được: chỉ 1 mục tiêu 49/60; thêm học tiếng Anh 16/60; thêm dậy 6 giờ 5/60
• Thêm dần mỗi tháng 1 mục tiêu: trung vị giữ 4–5 mục tiêu, học tiếng Anh 26/60 (thay vì 4/60), tập thể dục vẫn 3/60

{AI}

#sẽrasaonếu #muctieunammoi #thinghiemhoangdao #mophong""",
 tags=["sẽ ra sao nếu", "sẽ ra sao nếu bạn", "mục tiêu năm mới", "mục tiêu", "năm mới", "kế hoạch năm mới", "thói quen", "động lực",
       "phát triển bản thân", "thay đổi bản thân", "kỷ luật bản thân", "tập thể dục", "what if", "mô phỏng", "thí nghiệm hoang đảo",
       "hoạt hình 2d", "kiến thức thú vị"],
 planned="2027-01-01T09:30:00+07:00")
SD = f"Bản đầy đủ (8 phút, kể cả kết quả 60 lần chạy): \"{LT}\" trên kênh Thí Nghiệm Hoang Đảo.\n\n" + AI
shorts = [
 dict(name="short1", title="Đặt 10 mục tiêu năm mới: ngày 10 đã bỏ 5, tập thể dục cả năm 0 buổi #shorts", planned="2027-01-01T11:30:00+07:00",
      tags=["mục tiêu năm mới", "năm mới", "thói quen", "sẽ ra sao nếu", "mô phỏng", "shorts", "thí nghiệm hoang đảo"],
      description="Mô phỏng: bạn đặt 10 mục tiêu năm mới. Ngày 2 bỏ trà sữa, ngày 3 gạch tập thể dục khi chưa tập buổi nào, ngày 5 bỏ thêm 2, ngày 10 danh sách chỉ còn 5. Năm nay bạn đặt mấy mục tiêu?\n\n" + SD),
 dict(name="short2", title="Học tiếng Anh 258 buổi, thành thói quen, rồi bỏ luôn vì 1 ngày tệ #shorts", planned="2027-01-01T17:30:00+07:00",
      tags=["học tiếng anh", "thói quen", "mục tiêu năm mới", "sẽ ra sao nếu", "mô phỏng", "shorts", "thí nghiệm hoang đảo"],
      description="Mô phỏng một năm giữ 10 mục tiêu năm mới: học tiếng Anh thành thói quen từ tháng 3, được 258 buổi, nhưng ngày 19/10 một ngày tệ khiến bạn bỏ luôn. Viết nhật ký cũng bị gạch sau 256 lần vì hai ngày tệ liên tiếp. Bạn từng bỏ một thói quen như vậy chưa?\n\n" + SD),
 dict(name="short3", title="Đặt 1 mục tiêu năm mới: 96% giữ được. Đặt 10: 0/6.000 người giữ đủ #shorts", planned="2027-01-01T07:30:00+07:00",
      tags=["mục tiêu năm mới", "năm mới", "động lực", "sẽ ra sao nếu", "mô phỏng", "shorts", "thí nghiệm hoang đảo"],
      description="Mô phỏng 60 thị trấn, 6.000 người mỗi mức: đặt 1 mục tiêu năm mới thì 96% giữ được đến cuối năm; 5 mục tiêu khoảng 2/1.000 giữ đủ; từ 6 mục tiêu trở lên không ai giữ được hết. Người đặt 10 mục tiêu trung bình giữ khoảng 3,2, chỉ hơn người đặt 3 mục tiêu khoảng 1. Bạn chọn 1 hay 10?\n\n" + SD),
]
for s in shorts: assert len(s['title']) <= 100, (len(s['title']), s['title'])
assert len(long['title']) <= 100
long['shorts'] = shorts
json.dump(long, open('youtube.json', 'w'), ensure_ascii=False, indent=1)
open('desc_long.txt', 'w').write(long['description'])
for s in shorts: open(f"desc_{s['name']}.txt", 'w').write(s['description'])
print(len(long['title']), [len(s['title']) for s in shorts], len(long['description'])); print(chap)
