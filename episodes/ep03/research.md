# Tập 3 – Nghiên cứu chủ đề (23/12/2026)

## Xem lại kết quả tập 1–2 (vidiq_user_videos, 5 credit, lúc ~19:55 ngày 23/12)
| Video | Giờ đăng (VN) | Lượt xem | Thích | BL |
|---|---|---|---|---|
| Short "Năm 23: người tiền sử dạy người hiện đại sinh tồn" (K9gOOaDOUNg) | 23/12 07:30 | 1.193 | 10 | 0 |
| Short "Năm 1.000: đảo về tay người tiền sử (53/60 lần)" (EB-vWwo98lU) | 23/12 17:30 | 684 (sau ~2,5 giờ) | 4 | 0 |
| Video dài tập 2 "Người hiện đại phát minh tất cả, người tiền sử vẫn thắng…" (3Ma5APqLc7I) | 23/12 11:30 | 1 (sau ~8,5 giờ) | 0 | 0 |
| Short "Năm 35: cô dâu đầu tiên…" (jxPfcRZM9gk) | 23/12 20:30 | chưa công khai | | |
| Short "Năm 400, cả đảo đều mang dòng máu 8x" (C8QEXIlvQlw) | 22/12 11:30 | 1.210 | 13 | 0 |
| Video dài tập 1 (IqL4UuWKdvU) | 22/12 06:00 | 12 | 1 | 2 |

## Các lượt tra nghiên cứu (20 credit)
1. `vidiq_outliers` "I gave 100 people an island for 1000 years", long, en, thisMonth, ≤300K sub (5 cr):
   - Định dạng "100 người + 1 đảo + 1.000 năm" vẫn bứt phá mạnh: "I Gave 100 Bikers, Mormons, Hippies and Preppers One Island…" 83,5K view, 761 VPH https://youtu.be/jl6oNbgD6uw ;
     "I Gave 100 Preppers, 100 Farmers and 100 Surfers an Island…" 190,7K view, 7,8x https://youtu.be/QxDp_WUDJjo
   - Cặp "giàu/nghèo – kiểu sống" đang lên: "1 Billionaire, 10 Millionaires, 100 Workers, 1,000 Poor (5K Yrs)" (17 giờ, 3,8K view) https://youtu.be/pjJU1d_FcFs ;
     "I Gave One Genius Nothing, But One Idiot Everything: Who Wins?" 65,8K view, 20x https://youtu.be/s-2aXndsAxk
   - Cặp chính trị (Socialists/Conservatives 166K, Trump/Bernie 54K, Open/Closed Borders) bị loại theo Nguyên tắc 2.
2. `vidiq_keyword_research` country_search VN "nông dân", broad (5 cr): "nông dân" 367.682; "bác sĩ" 1.117.205; "kỹ năng" 572.838; "đầu bếp" 381.480.
3. `vidiq_keyword_research` country_search VN "tiết kiệm tiền", broad (5 cr): "tiết kiệm" 422.359; "giàu có" 357.818; "tài chính cá nhân" 217.397;
   "tiết kiệm tiền" 99.458; "cách tiết kiệm tiền" 45.423; "kiếm tiền" 3.095.990.
4. `vidiq_trending_videos` short, vi, "người tiết kiệm và người tiêu hoang", vph (5 cr): Short VN về tiết kiệm đang chạy –
   "Khi tôi vừa tiết kiệm được chút tiền" 4.913 VPH https://youtu.be/rjF1t4oIuxQ ;
   "Khi Tiết Kiệm Lại Khiến Bạn Tốn Nhiều Tiền Hơn" 1.269 VPH, tương tác 6,9% https://youtu.be/beQk-GDw9_o (đúng kiểu cú lật "tiết kiệm mà vẫn thua").

## Chấm điểm (thang 5)
| Ứng viên | Nhu cầu | Độ mới | An toàn | Bước ngoặt mô phỏng | Tổng |
|---|---|---|---|---|---|
| Người tiết kiệm vs người tiêu hoang | 5 ("tiết kiệm" 422K/tháng VN; Short VN về tiết kiệm 1.269–4.913 VPH) | 5 (cặp đầu tiên khác nhau chỉ ở cách dùng của dư; luật mới "ăn tiêu") | 5 | 4 (tiêu hoang đói trước nhưng đông hơn 40/60 lần) | **19** |
| Nông dân vs bác sĩ | 4 (367K / 1,1M) | 2 (lại là kỹ năng vs kiến thức như tập 2) | 5 | 3 | 14 |
| Hướng nội vs hướng ngoại | 2 (tập 2 tra: không có dữ liệu VN) | 4 | 5 | 3 | 14 |

**Chọn: 100 người tiết kiệm vs 100 người tiêu hoang.**

## Yếu tố mới so với tập 1–2
- Hai nhóm giống hệt nhau về tuổi (18–40), kỹ năng (0,55), hiểu biết (0,45), khả năng học (0,55); chỉ khác `saving` (0,95 vs 0,05) và `coop` (0,45 vs 0,80).
- Luật mới `rules.feast` trong `sim/sim.py` (mặc định tắt, tập cũ chạy lại y hệt – đã kiểm tra seed 10 tập 2 vẫn ra 2.071 người):
  phần dư không cất được ăn ngay, tăng tỉ lệ sinh tối đa +40%.
- Thử trước không có luật feast: kết quả 50/50 nhạt (trung vị 48%), nên thêm luật để "tiêu hoang" có cái lợi thật.

## Từ khóa SEO
tiết kiệm, tiêu hoang, tiết kiệm tiền, tài chính cá nhân, hoang đảo, mô phỏng 1000 năm, sẽ ra sao nếu, kiến thức thú vị.

## Credit
- Xem lại số liệu: 5
- Nghiên cứu: 20 (4 lượt × 5)
- Giọng đọc video dài: 98 (6.991 ký tự)
- Giọng đọc 3 câu mở đầu Short: 14
- Tổng tới lúc dựng: 137
