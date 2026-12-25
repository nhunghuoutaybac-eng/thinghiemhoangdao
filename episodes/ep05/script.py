"""Kịch bản tập 5 (seed 8): 100 nông dân vs 100 dân văn phòng, luật mới rules.know (mang theo kiến thức nghề).
Mọi số liệu lấy từ run.json, chars.json, track.json, quick.json. Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Tôi thả 100 nông dân lên bờ tây và 100 dân văn phòng lên bờ đông của cùng một hòn đảo hoang. Nông dân mang theo nghề trồng khoai, đan lưới và phơi khô thực phẩm. Dân văn phòng chỉ mang theo chữ viết và lịch."),
(0, "Suốt 61 năm sống riêng, làng nông dân chưa từng thiếu ăn một năm nào. Làng văn phòng thì đói tới 19 năm."),
(0, "Vậy mà năm 61, làng văn phòng có 202 người, làng nông dân chỉ có 130. Chuyện gì đã xảy ra trên hòn đảo này?"),
# 1 luật chơi
(1, "Trước hết là luật chơi. Cả hai nhóm đều từ 20 đến 45 tuổi, một nửa là nam, một nửa là nữ. Mỗi người cần một suất ăn mỗi năm. Thiếu ăn thì dễ ốm, dễ chết, và ít sinh con hơn."),
(1, "Nông dân giỏi tay nghề: đi rừng, đánh cá, dựng nhà, làm ruộng. Nhưng họ ít đọc sách, và học cái mới chậm hơn."),
(1, "Dân văn phòng thì ngược lại. Tay chân vụng về, chưa từng cầm cuốc, nhưng hiểu biết rộng và học rất nhanh. Vụng tới mức nghề trồng trọt họ biết trên giấy, nhưng chưa làm nổi."),
(1, "Luật mới của tập này: mỗi nhóm mang theo kiến thức từ đất liền. Nông dân có ngay ba nghề từ ngày đầu tiên. Dân văn phòng có chữ viết, nên những gì họ nghĩ ra không bị quên qua các thế hệ."),
(1, "Bão, hạn hán và dịch bệnh xảy ra ngẫu nhiên. Mọi con số trong video là kết quả mô phỏng trên máy tính, không phải do tôi viết sẵn."),
(1, "Tôi cũng theo dõi vài người cụ thể và đặt tên cho họ để dễ kể. Ở bờ tây có Cấy, một cô nông dân 24 tuổi. Ở bờ đông có Phong, một anh nhân viên văn phòng 33 tuổi. Hãy nhớ hai cái tên này."),
# 2 những năm đầu
(2, "Năm thứ nhất, cả hai làng cùng đón em bé đầu tiên. Nông dân đủ ăn ngay từ đầu, lương thực dư gần 70%. Làng văn phòng chỉ dư 14%."),
(2, "Năm thứ ba, hai nhóm đã chạm mặt nhau trong rừng giữa đảo. Nhưng chưa ai chịu dạy ai."),
(2, "Năm 4, làng văn phòng sinh con rất nhanh, lên tới 152 người, trong khi làng nông dân có 126 người. Nhưng nhiều miệng ăn hơn cũng có nghĩa là đói hơn: năm đó họ chỉ đủ 95% lương thực."),
(2, "Thế là dân văn phòng làm điều họ giỏi nhất: ngồi nghĩ. Năm 5, họ tự làm ra bẫy cá và lưới đan. Năm 8, họ tự học cách phơi khô và xông khói thực phẩm. Đó là hai nghề nông dân đã biết sẵn từ ngày đầu."),
(2, "Cũng năm 8, dịch bệnh bùng phát. Làng văn phòng từ 150 người còn 119. Làng nông dân từ 136 còn 116."),
# 3 năm 10 – 12
(3, "Rồi năm 10, một cơn bão lớn quét qua đảo, cuốn mất phần lớn lương thực dự trữ. Làng văn phòng chỉ còn đủ 82% lương thực."),
(3, "Đói dẫn tới xung đột. Năm 10, hai làng đánh nhau tranh giành lương thực: bờ tây mất 5 người, bờ đông mất 6 người."),
(3, "Năm 11, dân văn phòng làm ra thuốc thảo dược và biết đun sôi nước uống. Nhưng năm 12, lại thêm một cơn bão nữa, và lại một cuộc xung đột: bờ tây mất 7 người, bờ đông mất 8 người."),
(3, "Đến năm 16, làng văn phòng chỉ còn 96 người. Từ 152 xuống 96 chỉ trong 12 năm. Làng nông dân còn 108. Nếu câu chuyện dừng ở đây, nông dân đã thắng."),
# 4 học
(4, "Nhưng có một thứ đang lặng lẽ thay đổi. Dân văn phòng học rất nhanh. Năm đầu, tay nghề trung bình của họ chỉ là 0,36 trên thang điểm 1. Năm 20, đã là 0,52."),
(4, "Năm 22, dân văn phòng tự làm ra đồ gốm. Tính đến lúc đó, họ đã tự nghĩ ra 4 phát minh. Làng nông dân chưa thêm được phát minh nào ngoài ba nghề mang theo."),
(4, "Cấy, cô nông dân 24 tuổi ngày nào, vẫn chăm chỉ làm ruộng. Bà có 7 người con, không ai trong 100 nông dân đổ bộ đông con hơn bà, và đến cuối đời có 28 đứa cháu."),
(4, "Năm 25, làng văn phòng quay lại 104 người, gần bằng làng nông dân 105. Năm 28, họ vượt lên: 107 so với 106."),
(4, "Năm 28, làng nông dân mới có phát minh đầu tiên của riêng mình: thuốc thảo dược. Dân văn phòng đã có nó từ 17 năm trước."),
(4, "Năm 36, chuyện khó tin nhất xảy ra. Dân văn phòng, những người chưa từng cầm cuốc, tự trồng được khoai môn và kê. Tay nghề của họ lúc đó đã lên 0,64."),
# 5 dạy và học
(5, "Năm 37, nông dân bắt đầu dạy dân văn phòng đi rừng, đánh cá, dựng nhà. Đổi lại, làng nông dân học được lịch mùa vụ năm 38, đồ gốm năm 39, và chữ viết năm 40."),
(5, "Năm 44, Cấy qua đời ở tuổi 68. Năm 45, đám cưới đầu tiên giữa người gốc nông dân và người gốc văn phòng diễn ra."),
(5, "Năm 46, em bé đầu tiên mang dòng máu của cả hai làng chào đời. Tôi gọi bé là Hòa. Mẹ Hòa sinh ra ở làng văn phòng, bố Hòa sinh ra ở làng nông dân."),
(5, "Bố của Hòa có tổng cộng 14 người con. Còn Hòa sẽ sống tới 75 tuổi, có 7 người con và 39 đứa cháu."),
(5, "Năm 50, làng văn phòng có 139 người, làng nông dân 116. Lúc này tay nghề dân văn phòng đã là 0,80, gần bằng nông dân 0,86."),
# 6 vượt lên
(6, "Vì sao làng nông dân không đông lên dù chưa bao giờ đói? Năm 16, cả làng chỉ còn 10 phụ nữ ở tuổi sinh con. Làng văn phòng có 12, và khoảng cách đó cứ lớn dần."),
(6, "Năm 55, làng văn phòng có 32 phụ nữ ở tuổi sinh con, làng nông dân chỉ có 22. Tính chung, 100 dân văn phòng đổ bộ có 206 người con, còn 100 nông dân có 150."),
(6, "Năm 53, Phong qua đời ở tuổi 86, là người văn phòng sống thọ nhất. Anh để lại 6 người con và 8 đứa cháu. Năm 55, người văn phòng cuối cùng trong nhóm đổ bộ ra đi."),
(6, "Năm 59, dân văn phòng tự đóng được thuyền độc mộc để đánh cá xa bờ. Năm 60, người nông dân cuối cùng trong nhóm đổ bộ cũng qua đời."),
(6, "Năm 61, làng văn phòng có 202 người. Làng nông dân 130. Những người từng đói 19 năm giờ đông gấp rưỡi những người chưa từng đói năm nào."),
(6, "Năm 62, hai làng hợp nhất thành một cộng đồng chung. Đảo có 333 người, và 55% dòng máu là của dân văn phòng."),
# 7 1.000 năm
(7, "Năm 78, đảo vượt 500 người. Năm 100, cả đảo làm thủy lợi và ruộng bậc thang. Năm 102, dân số vượt 1.000 người."),
(7, "Năm 125, đảo vượt 2.000 người, và năm 139, dân số đạt đỉnh 2.802. Năm 141, đảo có trường học đầu tiên."),
(7, "Nhưng đông người thì cũng nhiều tranh chấp. Năm 142, nội chiến đầu tiên nổ ra giữa các dòng họ vì tranh ruộng đất, 63 người thiệt mạng. Năm 144, rừng trên đảo bị khai thác chỉ còn chưa tới 15%."),
(7, "Năm 165, họ đóng được thuyền buồm. Năm 237, đoàn thuyền đầu tiên chở 68 người rời đảo đi tìm vùng đất mới. Tổng cộng có 6 đoàn thuyền ra đi."),
(7, "Trong 1.000 năm, hòn đảo hứng 53 cơn bão lớn, 30 trận hạn hán, 18 trận dịch và 6 cuộc nội chiến. Năm 1.000, đảo còn 2.190 người, và 61% dòng máu là của dân văn phòng."),
# 8 60 lần
(8, "Đó chỉ là một lần chạy, và tôi phải nói thật: đó là lần dòng máu văn phòng thắng đậm nhất. Tôi chạy thêm 60 lần với cùng luật chơi. Không lần nào có làng bị xóa sổ, và cả 60 lần hai làng đều hợp nhất."),
(8, "Trong cả 60 lần, dân văn phòng luôn tự nghĩ ra nhiều phát minh hơn trước khi hợp nhất. Trung vị là 6 phát minh, so với 1 của nông dân."),
(8, "Ở 33 trên 60 lần, dân văn phòng tự nghĩ ra cách trồng trọt, trung vị vào năm 29."),
(8, "Nhưng làng văn phòng cũng đói nhiều hơn. Trước khi hợp nhất, làng văn phòng gặp nạn đói ở 35 lần, làng nông dân chỉ 24 lần."),
(8, "Và ở năm 30, làng nông dân đông hơn trong 44 trên 60 lần. Ngay trước khi hợp nhất, vẫn đông hơn trong 37 lần."),
(8, "Đến năm 1.000, dòng máu nông dân chiếm đa số trong 40 trên 60 lần. Dòng máu văn phòng chỉ thắng 20 lần, trung vị 49%. Gần như cân bằng."),
(8, "Vậy hòn đảo nói gì? Biết sẵn một nghề giúp bạn sống tốt ngay hôm nay. Nhưng biết cách học thì giúp bạn sống sót khi mọi thứ thay đổi. Và trên hòn đảo này, hai bên cần nhau."),
(8, "Đây là mô phỏng giả định, không phải nghiên cứu về nghề nghiệp hay con người thật. Nhưng nó cho thấy: kỹ năng có thể học, còn tốc độ học mới là lợi thế dài hạn."),
(8, "Còn bạn, nếu bị thả lên hòn đảo này, bạn chọn đi theo nông dân hay dân văn phòng? Viết nông dân hoặc văn phòng vào phần bình luận kèm lý do, và cho tôi biết cặp nào nên lên đảo ở tập sau."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)


def speak(t):
    rep = {"1.000": "một nghìn", "2.000": "hai nghìn", "2.802": "hai nghìn tám trăm linh hai",
           "2.190": "hai nghìn một trăm chín mươi", "0,36": "không phẩy ba mươi sáu", "0,52": "không phẩy năm mươi hai",
           "0,64": "không phẩy sáu mươi bốn", "0,80": "không phẩy tám mươi", "0,86": "không phẩy tám mươi sáu"}
    for a, b in rep.items():
        t = t.replace(a, b)
    t = re.sub(r"(\d+)%", r"\1 phần trăm", t)
    assert not re.search(r"\d[.,]\d", t), t
    return t


spoken = [speak(t) for _, t in L]
json.dump(spoken, open("spoken.json", "w"), ensure_ascii=False, indent=0)
open("narration.txt", "w").write("\n".join(t for _, t in L))
syl = sum(len(t.split()) for t in spoken)
print(len(L), "câu", syl, "tiếng", sum(len(t) for t in spoken), "ký tự")
