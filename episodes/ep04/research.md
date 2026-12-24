# Tập 4 – Nghiên cứu chủ đề (24/12/2026)

## Xem lại kết quả (vidiq_user_videos, 5 credit, lúc ~19:55 ngày 24/12)
| Video | Giờ đăng (VN) | Lượt xem | Thích | BL |
|---|---|---|---|---|
| Short tập 3 "Năm 38: làng tiết kiệm lại đói hơn…" (DRve7wGrW4U) | 24/12 07:30 | 1.150 (~12,5 giờ) | 6 | 0 |
| Video dài tập 3 "Người tiêu hoang đói trước…" (gh6m2cp6I1k) | 24/12 09:30 | 5 (~10,5 giờ) | 0 | 0 |
| Short tập 3 "Năm 83: làng tiêu hoang đông gần gấp đôi…" (Ku0YVOobDTA) | 24/12 11:30 | 747 (~8,5 giờ) | 15 | 0 |
| Short tập 3 "Năm 27: bão cuốn đi kho…" (_JAkPEkElV8) | 24/12 17:30 | 814 (~2,5 giờ) | 6 | 1 |
| Short tập 2 "Năm 35: cô dâu đầu tiên…" (jxPfcRZM9gk) | 23/12 20:30 | 868 | 3 | 0 |
| Short tập 2 "Năm 23: người tiền sử dạy…" (K9gOOaDOUNg) | 23/12 07:30 | 1.220 | 10 | 0 |
| Video dài tập 2 (3Ma5APqLc7I) | 23/12 11:30 | 2 | 0 | 0 |
| Video dài tập 1 (IqL4UuWKdvU) | 22/12 06:00 | 30 | 1 | 2 |

## Các lượt tra nghiên cứu (20 credit)
1. `vidiq_outliers` "I put 100 lazy people and 100 hardworking people on an island", long, en, threeMonths (5 cr):
   - Định dạng "mỗi nhóm một đặc điểm" bứt phá mạnh nhất: "I Gave 8 Islands One Trait Each for 1,000 Years" 91,6K view, 168x, 556 VPH https://youtu.be/hwKgOeAJqTM
   - "100 Idiots vs 1 Genius on a Deserted Island" 24,5K view, 35x, 2 ngày https://youtu.be/SnIAoHplGWU
   - "I Gave 100 Preppers, 100 Farmers and 100 Surfers an Island…" 193,7K view, 7,9x https://youtu.be/QxDp_WUDJjo
   - Cặp chính trị (Republicans/Democrats 123K, Trump/Mamdani, Open/Closed Borders) bị loại theo Nguyên tắc 2.
2. `vidiq_keyword_research` country_search VN "người lười biếng", broad (5 cr): không có dữ liệu cho chính cụm này; liên quan "phát triển bản thân" 284.114, "triết lý sống" 371.430, "kiến thức thú vị" 705.445.
3. `vidiq_trending_videos` short, vi, "người chăm chỉ và người lười biếng", vph (5 cr): chỉ 2 kết quả, 1 liên quan yếu ("Cô gái lười biếng gặp phải người mẹ siêu tiết kiệm" 406 VPH) → nhu cầu mờ.
4. `vidiq_keyword_research` country_search VN "hướng nội hướng ngoại", broad (5 cr): "hướng nội" 211.367; "giao tiếp" 681.813; "tâm lý học" 372.220; "phát triển bản thân" 284.114; "introvert" 30.520.

## Chấm điểm (thang 5)
| Ứng viên | Nhu cầu | Độ mới | An toàn | Bước ngoặt mô phỏng | Tổng |
|---|---|---|---|---|---|
| Hướng nội vs hướng ngoại | 5 ("hướng nội" 211K/tháng VN, "giao tiếp" 681K; định dạng "một đặc điểm" 168x) | 5 (cặp tính cách đầu tiên; luật mới `rules.social`: ghép đôi, thám hiểm, dịch lây, tập trung nghiên cứu) | 5 | 5 (hướng ngoại dẫn 30 năm rồi bị dịch lật ngược; 60/60 phát minh) | **20** |
| Chăm chỉ vs lười biếng | 2 (không có số liệu tìm kiếm trực tiếp) | 4 | 5 | 3 | 14 |
| Nông dân vs bác sĩ | 4 | 2 (giống tập 2) | 5 | 3 | 14 |

**Chọn: 100 người hướng nội vs 100 người hướng ngoại.**

## Yếu tố mới so với tập 1–3
- Hai nhóm giống hệt về tuổi (18–40), kỹ năng 0,55, hiểu biết 0,5, khả năng học 0,55, tiết kiệm 0,5; khác `mingle` (0,15 vs 0,9) và `coop` (0,4 vs 0,85).
- Luật mới `rules.social` trong `sim/sim.py` (mặc định tắt, đã kiểm tra tập 2 seed 10 vẫn ra 2.071 người, tập 3 seed 40 vẫn 713 vs 407):
  ghép đôi bị lỡ lượt với xác suất 1 − (0,3 + 0,7 × mingle); thám hiểm +0,03 × mingle; dịch nặng × (0,4 + 1,2 × mingle);
  điểm nghiên cứu × (0,7 + 0,6 × (1 − mingle)); log "epidemic" ghi số người mất mỗi làng trong năm có dịch.
- Nhân vật vẽ mới: `HN` (tai nghe, áo xanh trầm), `HG` (áo rực, giơ tay vẫy).

## Từ khóa SEO
hướng nội, hướng ngoại, người hướng nội, tâm lý học, giao tiếp, hoang đảo, mô phỏng 1000 năm, sẽ ra sao nếu, kiến thức thú vị, introverts vs extroverts.

## Credit
- Xem lại số liệu: 5
- Nghiên cứu: 20 (4 lượt × 5)
- Giọng đọc video dài: 112 (7.106 ký tự, 492,7 giây)
- Giọng đọc 3 câu mở đầu Short: 14
