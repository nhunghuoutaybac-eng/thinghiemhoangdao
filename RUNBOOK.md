# Thí Nghiệm Hoang Đảo – Sổ tay sản xuất hằng ngày

Kênh YouTube: **Thí Nghiệm Hoang Đảo** (@thinghiemhoangdao), channelId `UCkQ9S0CZgZ-SSf5cBpBp01Q`.
Ngôn ngữ: tiếng Việt. Định dạng **từ tập 15 (chủ kênh chốt 02/01/2027): CHỈ làm 3 Shorts 9:16 mỗi ngày, KHÔNG làm video dài** (xem mục "Chỉ làm Shorts" ngay dưới; các mục cũ về video dài chỉ còn để tham khảo công cụ).

## Chỉ làm Shorts (chủ kênh chốt 02/01/2027, áp dụng từ tập 15, ưu tiên hơn mọi mục bên dưới)
Lý do (số liệu 22/12–01/01): 34 Shorts 32.281 lượt (trung vị ~1.035); 12 video dài tổng 469 lượt (trung vị 36), 0 người đăng ký;
giọng đọc video dài = 112/~150 credit mỗi tập (~75% chi phí) cho ~1,4% lượt xem.
- Mỗi tối làm 3 Shorts 30–45 giây từ CÙNG một mô phỏng (vẫn 1 lần chạy chính + 60 lần chạy + biến thể, số liệu lấy từ log).
- Lịch (giờ VN): **07:30** Short thứ ba, **11:30** Short thứ hai, **17:30** Short MẠNH NHẤT (17:30 nhanh nhất 5 ngày liền 27/12–01/01).
  Không đăng sau 19:00. Không dùng khung 09:30/12:30 nữa.
- Kịch bản: `narration.txt`/`spoken.json` chỉ gồm 3 đoạn Short nối nhau (mỗi đoạn 7–10 câu, ~500–650 ký tự; tổng ≤ 2.000 ký tự).
  Câu đầu mỗi đoạn = bối cảnh + cú lật có số (tự đứng được, thay cho hooks.mp3). Ưu tiên cú lật của MỘT người có năm/ngày cụ thể
  (ví dụ "Ngày 68 đứng nhất… ngày 351 về lại vạch xuất phát" 2.240 lượt), không mở bằng số liệu tổng hợp hai vế.
- Giọng đọc: MỘT lần `vidiq_voiceover_generate` `scriptLines` cho cả 3 đoạn (Ninh Đôn), tối đa **40 credit**; không cần hooks.mp3/hooks.json
  (bỏ "hook" trong shorts.json). `timing.json` như cũ.
- Dựng: `shots.py` chỉ cho các câu đó → `render.py` ra `silent.mp4` + ghép `voice.mp3` thành `source.mp4` (chỉ dùng nội bộ, KHÔNG đăng);
  `shorts.json` trỏ `lines` vào từng đoạn; chạy `SHORT_FOOTER="Theo dõi kênh để xem thí nghiệm mới" EP_DIR=../episodes/epNN python3 shorts.py`.
- Không làm thumbnail (Shorts không dùng thumbnail tùy chỉnh). Mô tả Short KHÔNG nhắc "bản đầy đủ 8 phút"; kết bằng câu hỏi + "Theo dõi kênh để xem thí nghiệm mỗi ngày";
  vẫn có "mô phỏng giả định" và "giọng đọc và hình minh họa có dùng AI".
- Ngân sách mỗi tập: ~5 xem lại + ≤ 20 nghiên cứu + ≤ 40 giọng đọc ≈ **≤ 65 credit**.
- **Mốc đánh giá 16/01/2027:** lần chạy tối 16/01 tính trung vị lượt xem các Short đăng 03/01–14/01 (đã ≥ 48 giờ) và số người đăng ký.
  Nếu trung vị < 500 VÀ < 60 người đăng ký → vẫn làm tập như thường nhưng câu đầu tin báo đề nghị chủ kênh dừng kênh; ngược lại báo kết quả và đề xuất giữ nhịp.
  Không tự dừng kênh.
Phong cách hình: hoạt hình 2D phẳng, nhân vật đầu tròn viền đậm, nhãn dán màu, thẻ lịch "NĂM X",
phụ đề chữ to; mọi hình vẽ bằng code trong `render/` (không dùng ảnh AI, không lấy hình của kênh khác).

## Lịch mỗi ngày
- Tác vụ chạy buổi tối (khoảng 20:00 giờ VN) và chuẩn bị tập cho **ngày hôm sau**.
- Lịch (giờ Asia/Bangkok, +07:00), chốt ngày 23/12: **07:30** Short thứ ba, **09:30** video dài, **11:30** Short mạnh nhất,
  **17:30** Short thứ hai. Không đăng Short sau 19:00.
  Số liệu 22–23/12 (Shorts): 07:00 → 40, 07:30 → 1.193, 11:30 → 1.210, 15:00 → 3, 17:30 → 692 sau 2,5 giờ,
  19:00 → 0, 21:00 → 1 sau 23 giờ. Mốc chuẩn vidIQ cho kênh tiếng Việt: Shorts mạnh nhất 07:00–11:00, yếu sau 19:00;
  video dài mạnh nhất buổi sáng 06:00–13:00. Video dài (1 và 12 lượt) chưa đủ dữ liệu theo giờ: vấn đề chính là thumbnail/tiêu đề.
  Xem lại mỗi tuần; chủ đề và câu mở đầu ảnh hưởng nhiều hơn giờ đăng.
- **Tự đăng hoàn toàn (chủ kênh chốt 23/12, kể cả khi chủ kênh không vào được):** không chờ "ok".
- **Đến giờ mới đăng, KHÔNG lên lịch trước trên YouTube (chủ kênh chốt 25/12):** lần chạy tối chỉ tạo bản nháp vidIQ
  (privacyStatus public, KHÔNG publishAt) và ghi vào `episodes/pending.json` ({id, postId, publicationId, planned, title, status:"draft"}).
  Tác vụ "Đăng video đúng giờ – Thí Nghiệm Hoang Đảo" chạy 07:30, 09:30, 11:30, 12:30, 17:30 (giờ VN), đăng các mục đến giờ,
  cập nhật status "published" + url, ghi LOG. Muốn thêm khung giờ mới thì phải sửa giờ chạy của tác vụ đó.
  Video nào không qua kiểm tra mà không sửa được thì giữ ở dạng nháp và nói rõ ở câu đầu tin báo.

## Định dạng mới từ 26/12: "Sẽ ra sao nếu bạn…" (chủ kênh chốt 25/12)
- Mỗi tập định dạng mới vẫn phải có 3 Short theo lịch (tập 7 không có Short: video dài 0 lượt sau 7,5 giờ).
- Bỏ khung "thả 100 A và 100 B lên đảo"; chủ đề RỘNG, đời thường, ngôi thứ hai "bạn": bản thân/thói quen, may mắn/xác suất,
  lan truyền/mạng lưới, tiền và lựa chọn (chỉ minh họa, không khuyên đầu tư), giả tưởng có số liệu. Tên kênh giữ nguyên:
  "Thí Nghiệm" là thương hiệu, "Hoang Đảo" là phòng thí nghiệm ("Hôm nay, hòn đảo của chúng ta là một ngôi trường…").
- Mỗi tập = một mô hình mô phỏng đơn giản, luật chơi nói rõ trong video, 1 lần chạy chính + 60 lần chạy + vài biến thể (đổi 1 tham số).
  Mẫu: `episodes/ep07` (rumor.py: kể bí mật cho 1 người; script.py; shots.py có `school()`, `bubble()`, `CAL_LABEL = "NGÀY"`).
  Tập 8 `episodes/ep08` (habit.py: thói quen + động lực, có đủ 3 Short, hooks.json; shots.py có `graph()` biểu đồ theo ngày, `town()` lưới xếp hạng 1.000 người, `meter()` đồng hồ động lực, `strip()` dải ngày tập/nghỉ).
  Tập 9 `episodes/ep09` (kind.py: giúp đỡ/bắt chước trong thị trấn 100 người, 3 kiểu người; shots.py có `grid()` lưới 101 người tô màu theo kiểu, `share()` biểu đồ số người mỗi kiểu, `coins()` đường đồng xu nhiều nhân vật, `ladder()` 101 cột xếp hạng, `meet()` hai người gặp nhau có đồng xu/dấu X).
  Tập 10 `episodes/ep10` (luck.py: tung xu công bằng kiểu yard-sale, 101 người, bạn thắng 51%; shots.py có `grid()` lưới theo số xu, `coins()`, `ladder()`, `share()` phần xu của top 10, `flip()` hai người tung xu, `pile()` chồng xu).
  Tập 12 `episodes/ep12` (jackpot.py: trúng số 10 tỷ, 120 tháng, thói quen chi tiêu + hỏi vay + góp vốn; shots.py có `nw()` biểu đồ tài sản theo tháng (m0 để phóng to giai đoạn cuối), `ladder()` 101 cột căn bậc hai, `spend()` chi tiêu mỗi tháng, `know()` lưới người biết chuyện, `where()` 10 tỷ đi đâu, đạo cụ `ticket`/`house`/`car`/`note`/`stack`/`bubble`).
  Tập 13 `episodes/ep13` (goals.py: 10 mục tiêu năm mới, 365 ngày, sức tự giác có hạn, bỏ hẳn lây động lực, thị trấn 1.000 người theo số mục tiêu; shots.py có `grid10()` bảng 10 mục tiêu × ngày, `notepad()` sổ mục tiêu có tick/gạch, `mcurve()` động lực theo ngày, `hbars()` thanh ngang chung, `kbars()` cột theo số mục tiêu, đạo cụ `dumbbell`/`teacup`).
  Tập 14 `episodes/ep14` (immortal.py: bạn bất tử 500 năm, thị trấn 100 người; tiền + rủi ro + bạn thân/độ mở lòng; shots.py có `wchart()` tài sản thang log có vạch khủng hoảng/chấm rủi ro, `rchart()` hạng giàu 1–101, `fchart()` số bạn thân + độ mở lòng, `ring()` bạn ở giữa các bạn thân, `stone()` bia trơn, `hourglass()`, `coins()`).
  KHÔNG dùng `props.grave()` (có chữ thập = biểu tượng tôn giáo); dùng bia trơn như `stone()` tập 14.
  Mẹo: nếu giọng đọc ngắn hơn 8 phút, chèn 0,4–0,5 giây nghỉ giữa các câu bằng ffmpeg atrim+apad rồi viết lại timing.json (tập 13: 7:56 → 8:17).
  Tập mẫu khác (chưa đăng): `episodes/ep06` (100 người cuối cùng, theo dõi dòng máu của "bạn").
- Tiêu đề kiểu: "Sẽ Ra Sao Nếu Bạn Kể Một BÍ MẬT Cho Đúng 1 Người?" + cú lật có số; viết hoa 1–3 từ khóa. Phân tích: `episodes/pivot-analysis-2026-12-25.md`.
- Ý tưởng tiếp theo: mỗi ngày giỏi hơn 1%; giúp đỡ mọi người có thiệt không; may mắn hơn 1%; sống lại một ngày 1.000 lần;
  bỏ ống 50 nghìn mỗi ngày; bất tử; xuyên không với kiến thức hiện đại. Tránh chữ "dịch/bệnh" trong tiêu đề, câu mở đầu Short.
- `render.py` hỗ trợ `CAL_LABEL` trong shots.py (thẻ "NGÀY"/"NĂM"); `props.py` không bắt buộc run.json có 'stats'.

## Nguyên tắc nội dung (bắt buộc)
1. **Mỗi tập phải khác các tập trước ở ít nhất một yếu tố**: cặp đối đầu, bối cảnh đảo, hoặc luật chơi mới.
   Đọc `episodes/LOG.md` trước khi chọn; ghi tập mới vào đó sau khi xong.
2. **Không dùng** chính trị, tôn giáo, dân tộc, vùng miền (Bắc–Nam) làm cặp đối đầu.
3. **Mọi con số và sự kiện trong kịch bản lấy từ log mô phỏng**; không bịa thêm. Chạy 60 seed, báo thống kê
   60 lần ở cuối video, và chọn một seed tiêu biểu có đủ bước ngoặt để kể. Nói rõ đó là một lần chạy.
4. Cuối mô tả và trong video: ghi "mô phỏng giả định", "giọng đọc và hình minh họa có dùng AI".
   Khi đăng: `containsSyntheticMedia: true`, `privacyStatus: public` với `publishAt`, `categoryId: 27`.

## Quy trình
### 1. Chọn chủ đề bằng dữ liệu vidIQ (bắt buộc, tối đa 30 credit mỗi ngày)
Chủ kênh đã duyệt chi tối đa **30 credit vidIQ mỗi ngày** cho phần nghiên cứu này (mỗi lượt tra ~5 credit).
Ghi lại số credit đã dùng. Các lượt tra gợi ý (chọn 4–6 lượt, đổi luân phiên giữa các ngày):
1. `vidiq_outliers` keyword "I gave 100 people an island for 1000 years" (hoặc "simulated 100 years", "what if"),
   contentType long, language en, publishedWithin thisMonth, maxSubscribers 100000 → cặp đối đầu/bối cảnh nào đang bứt phá.
2. `vidiq_keyword_research` mode rising, niche "island simulation" hoặc "survival simulation", period week → từ khóa đang tăng.
3. `vidiq_trending_videos` videoFormat long, videoTitleLanguage vi, titleQuery "sẽ ra sao nếu" / "hoang đảo" / "sinh tồn",
   sortBy recentVph → chủ đề người Việt đang xem.
4. `vidiq_keyword_research` mode country_search, country VN, keyword là 2–3 cặp ứng viên (ví dụ "gen z và gen alpha",
   "nông dân", "người tiền sử") → so sánh lượng tìm kiếm tại Việt Nam.
5. Từ tập 3 trở đi, khi kênh đã có số liệu: `vidiq_channel_analytics` (report top_videos, 7 ngày gần nhất) để xem tập nào
   giữ người xem tốt, và `vidiq_comment_insights` nếu có bình luận đề xuất cặp mới.

Chấm điểm 2–3 ứng viên theo: nhu cầu (outlier/lượng tìm), độ mới so với `episodes/LOG.md`, an toàn nội dung (Nguyên tắc 2),
và khả năng mô phỏng ra bước ngoặt hay. Chọn ứng viên điểm cao nhất.
- Dùng từ khóa đang tăng trong **tiêu đề, 2 dòng đầu mô tả và tag**; tiêu đề vẫn phải đúng nội dung mô phỏng.
- Lưu `episodes/epNN/research.md`: các lượt tra đã chạy, số liệu chính (kèm link video bứt phá), điểm từng ứng viên,
  lý do chọn, từ khóa dùng cho SEO, credit đã dùng.
- Gợi ý cặp: nông dân/dân văn phòng, người tiền sử/người hiện đại, hướng nội/hướng ngoại, tiết kiệm/tiêu hoang,
  bác sĩ/kỹ sư, lính Đại Việt/Viking, Gen Z/Gen Alpha, đảo nhiệt đới/đảo băng giá…

### Bài học từ tập 1 (22/12) — áp dụng mọi tập
Số liệu sau 12 giờ: video dài 3 lượt xem; Short 2 "Năm 400: ai cũng mang dòng máu 8x" 915 lượt; Short 1 40 lượt;
Short 4 3 lượt; 0 bình luận.
- **Tiêu đề video dài phải nêu cú lật / kết quả bất ngờ**, không chỉ mô tả thí nghiệm. Mẫu: "<kết quả gây sốc> | Thả 100 A
  và 100 B lên hoang đảo 1.000 năm". Tránh tiêu đề chỉ có "Thả 100 A và 100 B…".
- **Câu mở đầu Short = bối cảnh + cú lật trong 1–2 câu đầu** ("Tôi thả 100 A và 100 B lên đảo. Đến năm X, …").
  Không mở giữa câu chuyện (Short 1 hỏng vì thiếu bối cảnh). Tiêu đề Short là kết quả bất ngờ có con số năm.
- Mỗi Short có `"ask"` trong shorts.json (câu hỏi cuối, ví dụ "BẠN ĐỨNG VỀ PHE NÀO?\nBÌNH LUẬN NGAY").
  Câu đọc cuối cùng của kịch bản video dài cũng hỏi người xem một câu cụ thể.
- **Mỗi video dài có thumbnail riêng** (bước 5). Mô tả mở bằng câu hỏi để kéo bình luận.
- Chọn Short mạnh nhất (cú lật lớn nhất) cho khung **17:30** (lịch chốt 22/12, xem mục "Lịch mỗi ngày").

### 2. Mô phỏng
- Tạo `episodes/epNN/config.json` (mẫu: `episodes/ep01/config.json`). Khoá `GZ` = nhóm bờ tây, `8X` = nhóm bờ đông;
  `name` là tên hiển thị. Các chỉ số 0–1: practical, theory, learn, saving, coop; `age` = [min, max].
- Nếu cần luật chơi mới (núi lửa, đảo băng…), sửa `sim/sim.py` có kiểm soát và ghi lại trong LOG.
- Chạy 60 seed: `cd sim && CFG=../episodes/epNN/config.json OUT=../episodes/epNN/batch.json python3 batch.py` (~5 phút, chạy nền), tóm tắt kết quả, chọn seed, xuất `run.json`
  (`{"events":…, "stats":…, "first":…}` như ep01). **Lưu ý**: một số câu log trong sim đang ghi cứng chữ "Gen Z"/"8x";
  (đã sửa từ tập 2: mọi câu log dùng `GROUPS[...]['name']`). Sim đã tất định (từ tập 2, trao đổi phát minh dùng `sorted`),
  nên cùng seed luôn ra cùng kết quả ở mọi tiến trình.
- Theo dõi nhân vật có tên: `episodes/ep02/export.py SEED` xuất `run.json` + `chars.json` (năm sinh/mất, số con, số cháu,
  cha mẹ, nguyên nhân mất). Kiểu nhân vật vẽ sẵn trong `art.person`: `GZ`, `8X`, `TS` (tiền sử), `HD` (hiện đại), `TK` (tiết kiệm, túi vải), `TH` (tiêu hoang, vòng hoa), `HN` (hướng nội, tai nghe), `HG` (hướng ngoại, giơ tay vẫy), `ND` (nông dân, nón lá), `VP` (dân văn phòng, sơ mi cà vạt kính).
- Luật bổ sung theo tập: `"rules": {"feast": true}` trong config.json (tập 3); `"rules": {"social": true}` + chỉ số nhóm `mingle` 0–1 (tập 4: ghép đôi, thám hiểm, dịch lây, tập trung nghiên cứu; log `epidemic` ghi số người mất mỗi làng). `"rules": {"know": true}` + `start_inv` trong config nhóm (tập 5: mang theo kiến thức nghề, có từ năm 0 nếu đủ kỹ năng). Mặc định tắt nên tập cũ chạy lại y hệt.
- Theo dõi từng năm (dân số, mức đủ ăn, tay nghề, phụ nữ 16–45 mỗi làng): `episodes/ep05/track.py SEED` → track.json.
- Dựng nhanh hơn: chạy render.py hai nửa song song (0–T/2 và T/2–hết), rồi `ffmpeg -f concat -c copy` (tập 5: ~3 phút).
- Thống kê 60 seed nhanh có số liệu từng bờ: `episodes/ep04/quick.py` (Pool 4, ~5 phút, chạy nền).
  Đạo cụ mới trong `render/props.py`: `sacks`, `granary` (nhà kho, mức đầy 0–1), `feast` (mâm cỗ), `baby`.

### 3. Kịch bản
- **Độ dài: 8–10 phút.** Giọng Ninh Đôn đọc khoảng 3 tiếng/giây (14 ký tự/giây): cần **1.500–1.800 tiếng**
  (khoảng 7.000–8.500 ký tự), 45–50 câu (tối đa 50 dòng mỗi lần gọi giọng đọc). Tập 1 chỉ 5:21 là quá ngắn.
- Kéo dài bằng nội dung thật, không kể lể: thêm **2–3 nhân vật có tên** được mô phỏng theo dõi (ví dụ người lớn tuổi nhất,
  em bé đầu tiên, cặp đôi đầu tiên) và kể số phận họ; kể kỹ hơn các bước ngoặt (nạn đói, phát minh, xung đột) bằng số liệu
  log; thêm đoạn "nếu như" so sánh với các seed khác trong 60 lần chạy; đặt câu hỏi gây tò mò trước mỗi giai đoạn.
- Cấu trúc: mở đầu gây tò mò → luật chơi + giới thiệu nhân vật → các giai đoạn theo năm → cú lật cuối → kết quả 60 lần
  → kêu gọi bình luận.
- Lưu `lines.json` (danh sách `[cảnh, câu]`) và `spoken.json` (câu đọc cho TTS).
- Quy tắc TTS: viết số có dấu chấm/phẩy thành chữ ("1.000" → "một nghìn", "3,8%" → "ba phẩy tám phần trăm"),
  "8x" → "tám x". Số nguyên ngắn (44, 116) để nguyên.
- Tạo tài liệu kịch bản (Docs) theo mẫu tập 1: thông tin tập, luật chơi, kịch bản theo cảnh, Shorts, tiêu đề/mô tả/tag.

### 4. Giọng đọc
- `vidiq_voiceover_generate` với `scriptLines` = spoken.json (≤ 50 dòng), `voiceId: aN7cv9yXNrfIR87bDmyD` (Ninh Đôn),
  `maxCredits` = giá báo (≈ 14 credit mỗi 1.000 ký tự, khoảng 112–126 credit một tập 8–10 phút). Poll `vidiq_job_poll`; lưu `timing.json` = [[index, start, dur], …].
- Tải MP3 về `episodes/epNN/voice.mp3` bằng `curl` từ `result.audioUrl`. Nếu bị chặn (tên miền assets.vidiq.com chưa
  được phép), gửi link cho chủ kênh, nhờ tải và gửi lại file vào phiên.

### 5. Dựng hình
- Viết `episodes/epNN/shots.py` (mẫu ep01): `SHOTS` có đúng một danh sách cảnh cho mỗi câu, `ANCH` neo cảnh vào cụm chữ
  trong câu. Dùng nền và đạo cụ trong `render/props.py`; thêm đạo cụ mới vào đó khi cần, giữ đúng phong cách.
- Chạy: `cd render && EP_DIR=../episodes/epNN python3 render.py 0 9999 ../episodes/epNN/silent.mp4`,
  rồi ghép tiếng: `ffmpeg -i silent.mp4 -i voice.mp3 -c:v copy -c:a aac -b:a 192k -shortest "Tap NN - <ten>.mp4"`.
- **Kiểm tra trước khi đăng**: làm contact sheet mỗi 9 giây, xem từng khung: chữ không tràn, nhãn không đè phụ đề,
  cảnh khớp lời đọc. Sửa rồi dựng lại.
- **Thumbnail**: viết `episodes/epNN/thumb.json` (mẫu ep01: line1 ≤ 14 ký tự là cú lật, line2 ≤ 26 ký tự, nhãn hai phe,
  kiểu nhân vật `GZ`/`8X`, huy hiệu) rồi chạy `cd render && EP_DIR=../episodes/epNN python3 thumbnail.py`.
  Xem lại ảnh: chữ không bị cắt, nhãn không bị huy hiệu che. Chữ thumbnail khác tiêu đề, bổ sung cho tiêu đề.
- **Thumbnail phải đổi phong cách mỗi tập** (chủ kênh yêu cầu 23/12, tránh bị coi là nội dung lặp lại): đặt `"style"` trong thumb.json,
  KHÁC tập liền trước (xem `style` trong thumb.json tập trước; tập 1–2 = `classic`, tập 3 = `chart`, tập 4 = `duel`, tập 5 = `spot`, tập 6–7 = `you`, tập 8 = `curve` (đường trình độ thật lên đỉnh rồi rơi, nền kem cam), tập 9 = `split` (trước/sau: nửa trái xám xanh nhân vật buồn + số hạng lớn, nửa phải xanh lá bục vàng + vương miện; dùng left/right/left_big/right_big/line1/line2/badge); tập 10 = `coin` (nền tím tia sáng, đồng xu vàng khổng lồ ghi % trong `coin`, chữ lớn bên phải; dùng coin/line1/line2/badge/tag); tập 11 = `portal`; tập 12 = `ticket` (nền xanh lá tiền, vé số khổng lồ, mũi tên đỏ; line1/line2/badge/tag); tập 13 = `checklist` (nền xanh đêm confetti, tờ danh sách gạch đỏ, quả tạ gạch chéo; line1/line2/badge/tag/kept); tập 14 = `hourglass` (nền tím đêm, đồng hồ cát đồng vàng, hàng bia trơn; line1/line2/badge/tag/graves); tập 6 phải thêm bố cục MỚI vào thumbnail.py (ví dụ `map` bản đồ đảo hoặc `disaster`), không quay lại bố cục cũ ngay). Các bố cục có sẵn trong
  `render/thumbnail.py`: `classic` (hoàng hôn, hai đám đông), `chart` (hai cột số liệu, cần `left_value`/`right_value`),
  `duel` (nền chéo hai màu, hai nhân vật cận cảnh), `spot` (một nhân vật bên thắng + khối chữ). `winner`: "left"/"right".
  Đổi cả màu nền, vị trí chữ và chữ chính giữa các tập; khi đã dùng hết 4 bố cục, thêm bố cục mới vào thumbnail.py
  (ví dụ bản đồ đảo, cảnh thiên tai) thay vì quay lại bản cũ ngay. Không dùng ảnh AI hay hình kênh khác.
- Shorts (từ tập 3): đọc riêng 3 câu mở đầu Short ("Tôi thả 100 A và 100 B lên cùng một hòn đảo. Năm X, <cú lật>.") bằng một lần gọi
  giọng đọc `scriptLines` (~14 credit), lưu `hooks.mp3` + `hooks.json` ({"timing": [[i, start, dur]…], "text": […]}); trong shorts.json
  thêm `"hook": i, "hook_vis": <số câu lấy hình>`. Câu `ask` dòng đầu ≤ 20 ký tự (26 ký tự bị tràn khung ở tập 4). Câu `ask` không dùng tên nhân vật (người xem Short chưa biết họ). Tránh chữ "dịch/bệnh" trong tiêu đề và câu mở đầu Short (Short 11:30 tập 4 về trận dịch chỉ 79 lượt).
- Tải lên: `vidiq_video_upload localFile` trả lệnh dài; có thể chạy phần lõi (POST resumable lấy location rồi PUT file) bằng script riêng, như tập 4, rồi gọi lại với uploadId.
- Shorts: viết `episodes/epNN/shorts.json` (3 Short, mỗi Short 30–45 giây, câu mở đầu tự đứng được), chạy
  `EP_DIR=../episodes/epNN python3 shorts.py`. Tiêu đề Short tối đa ~20 ký tự mỗi dòng.

### 6. Tải lên và lên lịch
- `vidiq_social_account_list` → tài khoản YouTube `UCkQ9S0CZgZ-SSf5cBpBp01Q`.
- Tải file lên vidIQ: `vidiq_video_upload` với `localFile` rồi chạy lệnh nó trả về. Nếu storage.googleapis.com bị chặn,
  mở `vidiq_file_upload` và nhờ chủ kênh chọn file (gửi file cho họ trước bằng SendUserFile).
- Tạo 4 bản nháp `vidiq_social_post_draft_create` (1 video dài + 3 Shorts), mô tả video dài có mốc chương lấy từ
  `timing.json`. **Cổng tự kiểm tra trước khi đăng:** video dài ≥ 8 phút có tiếng; Short 30–45 giây có tiếng và câu mở đầu đúng;
  contact sheet sạch; số liệu tiêu đề/mô tả/thumbnail khớp run.json/batch; mô tả có "mô phỏng giả định" + "có dùng AI";
  không vi phạm Nguyên tắc 2. Qua cổng thì `vidiq_social_post_publish` ngay (không chờ duyệt), kiểm tra
  `vidiq_social_post_status`, rồi `vidiq_user_videos` (private/unlisted, 5 credit) xác nhận `scheduledPublishAt` đúng giờ —
  cập nhật một bản nháp có thể xóa giờ đăng, luôn gửi lại `publishAt` + `privacyStatus` khi sửa. Gặp `verification_required`:
  giữ nháp, gửi link cho chủ kênh (việc duy nhất cần chủ kênh), lần sau gọi lại. Từ chối tùy chọn phụ đề/cắt khoảng lặng trả phí.
  Gặp `uploadLimitExceeded`: dừng, giữ nháp, báo đăng lại sau 24 giờ.
- Thumbnail (cách nhanh, đã dùng tập 2): `vidiq_upload_image` (lấy uploadUrl, PUT file, gọi lại với transferId) → truyền imageId
  vào `thumbnailImageId` của bản nháp video dài; YouTube nhận thumbnail ngay khi đăng, không tốn 5 credit.
- Thumbnail: không cần `vidiq_update_video_thumbnail` (tập 3 đã xác nhận YouTube nhận ảnh qua `thumbnailImageId`).
  Gửi `thumbnail.jpg` trong tin báo kết quả. Nếu YouTube báo kênh chưa xác minh, nhắc chủ kênh vào youtube.com/verify.
- Nhắc chủ kênh gắn "Video liên quan" (Studio → Nội dung → Shorts → Chi tiết → Video liên quan → chọn tập mới → Lưu).

- Tải file: nếu assets.vidiq.com / storage.googleapis.com bị chặn, vẫn dựng `silent.mp4` đủ hình từ `timing.json`
  (không cần voice.mp3), rồi chỉ cần ghép tiếng khi có file: `ffmpeg -i silent.mp4 -i voice.mp3 -c:v copy -c:a aac -b:a 192k -shortest`.

### 7. Xem lại kết quả hôm qua (≤ 10 credit)
- Trước khi chọn chủ đề, gọi `vidiq_user_videos` (5 credit) xem lượt xem/thích/bình luận của các video 24–48 giờ trước.
  Ghi 3 dòng vào LOG: video tốt nhất, video kém nhất, một điều chỉnh áp dụng cho tập hôm nay (tiêu đề, câu mở đầu, chủ đề).

### 8. Kết thúc
- Ghi vào `episodes/LOG.md`: số tập, cặp, yếu tố mới, seed, kết quả chính, link YouTube, credit đã dùng (nghiên cứu + giọng đọc).
- Commit thư mục tập (trừ file .mp4/.wav) và push.
- Nhắn chủ kênh một tin ngắn: tập mới, giờ đăng, link, việc họ cần làm.
