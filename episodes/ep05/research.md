# Tập 5 – Nghiên cứu chủ đề (25/12/2026)

## Xem lại kết quả (vidiq_user_videos, 5 credit, lúc ~19:55 ngày 25/12)
| Video | Giờ đăng (VN) | Lượt xem | Thích | BL |
|---|---|---|---|---|
| Short tập 4 "Năm 13: người hướng nội đã có 3 phát minh…" (X82QGIYXKFk) | 25/12 07:30 | 1.051 (~12,5 giờ) | 3 | 0 |
| Video dài tập 4 "Hướng ngoại dẫn trước 30 năm…" (MgubIsv5bLs) | 25/12 09:30 | 0 (~10,5 giờ) | 0 | 0 |
| Short tập 4 "Năm 32: một trận dịch xóa sạch…" (5PRxZkYI3X4) | 25/12 11:30 | 79 (~8,5 giờ) | 1 | 0 |
| Short tập 4 "Năm 45: đói, dịch, xung đột…" (OyjJD5lK1SY) | 25/12 17:30 | 604 (~2,5 giờ) | 4 | 0 |
| Short tập 3 "Năm 38…" (DRve7wGrW4U) | 24/12 07:30 | 1.415 | 7 | 0 |
| Short tập 3 "Năm 83…" (Ku0YVOobDTA) | 24/12 11:30 | 1.176 | 19 | 0 |
| Short tập 3 "Năm 27…" (_JAkPEkElV8) | 24/12 17:30 | 1.188 | 5 | 1 |
| Video dài tập 3 (gh6m2cp6I1k) | 24/12 09:30 | 11 | 0 | 0 |

## Các lượt tra nghiên cứu (20 credit)
1. `vidiq_outliers` "I put 100 people on an island for 1000 years, each group one trait", long, en, thisMonth (5 cr):
   - "I Gave 8 Islands One Trait Each for 1,000 Years" 95,3K view, 176x https://youtu.be/hwKgOeAJqTM
   - "I Gave 100 Preppers, 100 Farmers and 100 Surfers an Island…" 196,1K view, 8x https://youtu.be/QxDp_WUDJjo (nông dân là nhóm quen thuộc của định dạng)
   - "I Gave One Genius Nothing, But One Idiot Everything" 92,4K, 27x, 500 VPH https://youtu.be/s-2aXndsAxk (đề tài kiến thức vs kỹ năng/điều kiện)
   - "100 Smart vs 100 Strong on 1 Island" 13,9K, 1,6x https://youtu.be/RZh4NlFR8qs
   - Cặp chính trị/tôn giáo (Republicans/Democrats 663K, Muslim/Christian…, Mormons) bị loại theo Nguyên tắc 2.
2. `vidiq_keyword_research` country_search VN "dân văn phòng", broad (5 cr): "dân văn phòng" 88.385; "ai văn phòng" 130.197; "cách dùng ai" 526.127.
3. `vidiq_keyword_research` country_search VN "gen alpha", broad (5 cr): "gen alpha" 50.802; "gen alpha vs gen z" 9.427 (giống tập 1 → độ mới thấp).
4. `vidiq_trending_videos` short, vi, "sẽ ra sao nếu sống trên hoang đảo", recentVph (5 cr): "Hai Đứa Trẻ Mắc Kẹt Trên Đảo Hoang..." 2.548 VPH; "Vì Sao Con Người Sống Ở Hòn Đảo Cô Độc Nhất" 404 VPH (kênh 136 sub); "Hòn đảo Việt Nam chỉ sống được vài tháng" 841 VPH → chủ đề hoang đảo vẫn được người Việt xem nhiều ở Shorts.

## Chấm điểm (thang 5)
| Ứng viên | Nhu cầu | Độ mới | An toàn | Bước ngoặt mô phỏng | Tổng |
|---|---|---|---|---|---|
| Nông dân vs dân văn phòng | 4 ("dân văn phòng" 88K/tháng VN; nhóm farmers trong video 196K) | 4 (luật mới `rules.know`: mang theo kiến thức nghề; kiểu vẽ ND/VP) | 5 | 5 (văn phòng tụt 152→96 rồi vượt 202 vs 130; 60/60 phát minh nhiều hơn) | **18** |
| Gen Z vs Gen Alpha | 3 (50K) | 2 (gần tập 1) | 5 | 3 | 13 |
| Người khỏe vs người thông minh | 3 (outlier 1,6x) | 2 (giống tập 2) | 5 | 3 | 13 |

**Chọn: 100 nông dân vs 100 dân văn phòng.**

## Yếu tố mới so với tập 1–4
- Luật mới `rules.know` trong `sim/sim.py` (mặc định tắt): `start_inv` trong config nhóm → các phát minh có sẵn từ năm 0 (nếu đủ kỹ năng thực hành tối thiểu); log `knowhow`.
  Nông dân: bẫy cá, phơi khô, trồng khoai (practical 0,8, theory 0,35, learn 0,45). Văn phòng: chữ viết, lịch (practical 0,35 < 0,4 nên chưa trồng trọt được, theory 0,7, learn 0,7).
- Nhân vật vẽ mới: `ND` (nón lá, áo nâu, khăn quàng), `VP` (sơ mi, cà vạt, kính).
- `track.py` ghi từng năm (1–62) dân số, mức đủ ăn, tay nghề trung bình, số phụ nữ 16–45 mỗi làng → track.json.

## Từ khóa SEO
nông dân, dân văn phòng, nhân viên văn phòng, hoang đảo, mô phỏng 1000 năm, sẽ ra sao nếu, kỹ năng sống, phát triển bản thân, kiến thức thú vị, farmers vs office workers.

## Credit
- Xem lại số liệu: 5
- Nghiên cứu: 20 (4 lượt × 5)
- Giọng đọc video dài: 112 (7.195 ký tự, 506,6 giây)
- Giọng đọc 3 câu mở đầu Short: 14
