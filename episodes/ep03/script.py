"""Kịch bản tập 3 (seed 40): 100 người tiết kiệm vs 100 người tiêu hoang.
Mọi số liệu lấy từ run.json, chars.json, store.json, batch.json, batch2.json. Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Tôi thả 100 người tiết kiệm lên bờ tây và 100 người tiêu hoang lên bờ đông của cùng một hòn đảo hoang. Cùng tuổi, cùng sức khỏe, cùng tay nghề. Khác nhau đúng một điều: có dư thì cất đi, hay ăn luôn."),
(0, "Ai cũng nghĩ người tiết kiệm sẽ thắng. Họ có kho lương thực đầy, còn người tiêu hoang thì gặp nạn đói trước."),
(0, "Vậy mà đến năm 83, làng tiêu hoang có 713 người, còn làng tiết kiệm chỉ có 407. Gần gấp đôi. Chuyện gì đã xảy ra trên hòn đảo này?"),
# 1 luật chơi
(1, "Trước hết là luật chơi. Cả hai nhóm đều từ 18 đến 40 tuổi, biết săn bắt, hái lượm, đánh cá ở mức như nhau, và hiểu biết cũng như nhau."),
(1, "Mỗi người cần một suất ăn mỗi năm. Năm nào làm được nhiều hơn mức cần, phần dư đó phải được quyết định: cất vào kho, hay ăn ngay."),
(1, "Người tiết kiệm cất gần như toàn bộ phần dư. Người tiêu hoang chỉ cất chưa tới 40%, phần còn lại họ ăn uống thoải mái ngay trong năm."),
(1, "Ăn no hơn thì khỏe hơn, nên phụ nữ sinh nhiều con hơn, tối đa thêm 40%. Đó là cái lợi của tiêu hoang."),
(1, "Còn cái lợi của tiết kiệm là kho dự trữ cho năm mất mùa. Nhưng kho cũng có cái giá của nó: khi chưa biết phơi khô hay làm gốm, đồ cất đi mỗi năm hỏng hơn một nửa. Và một cơn bão lớn có thể cuốn mất 70% kho."),
(1, "Ngoài ra, người tiêu hoang thoáng tính và dễ kết bạn hơn, còn người tiết kiệm dè dặt hơn. Bão, hạn hán và dịch bệnh xảy ra ngẫu nhiên. Mọi sự kiện trong video là kết quả mô phỏng, không phải do tôi viết sẵn."),
(1, "Tôi cũng theo dõi vài người cụ thể và đặt tên cho họ để dễ kể. Ở bờ tây có Chắt, một cô gái tiết kiệm 19 tuổi, và Dành, một người đàn ông 31 tuổi. Ở bờ đông có Phóng, một chàng trai tiêu hoang 18 tuổi. Hãy nhớ ba cái tên này."),
# 2 những năm đầu
(2, "Năm thứ nhất, cả hai làng đều đón em bé đầu tiên. Làng tiết kiệm có 114 người, làng tiêu hoang có 120."),
(2, "Ngay năm đầu, làng tiết kiệm đã cất được 31 suất ăn vào kho, làng tiêu hoang chỉ cất 12. Phần còn lại, người tiêu hoang ăn hết."),
(2, "Em bé đầu tiên của làng tiêu hoang chỉ sống được 2 năm. Còn bé gái đầu tiên của làng tiết kiệm sẽ sống tới 67 tuổi và có 10 người con."),
(2, "Nhưng kho của người tiết kiệm không giữ được lâu. Đồ ăn cứ hỏng dần, và đến năm thứ 8, kho của cả hai làng đều trống rỗng. Cùng năm đó, cả hai làng cùng nghĩ ra bẫy cá và lưới đan."),
(2, "Năm 13, hạn hán đến. Rừng và mùa màng giảm một nửa. Làng tiêu hoang gặp nạn đói đầu tiên, lương thực chỉ đủ 72%. Làng tiết kiệm đủ 75%, chỉ vừa sát ngưỡng."),
(2, "Vậy người tiết kiệm đã thắng ván đầu? Không hẳn. Năm 15, làng tiết kiệm có 160 người, làng tiêu hoang 158. Gần như hòa."),
# 3 kho đầy và những cơn bão
(3, "Năm 15, người tiết kiệm phát minh cách phơi khô, xông khói thực phẩm. Chỉ một năm sau, người tiêu hoang cũng làm được. Từ đây, đồ cất trong kho hỏng chậm hơn."),
(3, "Và kho của người tiết kiệm bắt đầu đầy lên thật sự. Năm 26, làng tiết kiệm có 89 suất ăn dự trữ, gấp hơn bốn lần làng tiêu hoang, chỉ có 20 suất."),
(3, "Nhưng năm 27, một cơn bão lớn quét qua đảo. Kho của làng tiết kiệm từ 89 suất tụt xuống còn 29. Hai năm sau, năm 29, lại thêm một cơn bão nữa, và kho chỉ còn 10 suất."),
(3, "Cả chục năm dành dụm, hai cơn bão cuốn đi gần hết. Trong khi đó, những bữa ăn no của người tiêu hoang đã biến thành những đứa trẻ, và không cơn bão nào cuốn được chúng đi."),
(3, "Năm 30, làng tiêu hoang có 217 người, làng tiết kiệm có 200. Lần đầu tiên, bờ đông vượt lên rõ rệt."),
# 4 chạm mặt và xung đột
(4, "Năm 31, hai nhóm chạm mặt nhau lần đầu tiên trong rừng giữa đảo. Một bên có kho, một bên có người."),
(4, "Năm 37, kho của làng tiết kiệm lại cạn sạch. Năm 38 và năm 39, chính làng tiết kiệm lại đói hơn: họ chỉ đủ 87% rồi 83%, trong khi làng tiêu hoang vẫn đủ khoảng 95%."),
(4, "Năm 40, thêm một cơn bão lớn, và cả đảo thiếu ăn. Hai làng lao vào xung đột tranh giành lương thực. Bờ tây mất 19 người, bờ đông mất 17 người."),
(4, "Một năm sau, năm 41, Phóng qua đời ở tuổi 59. Chàng trai tiêu hoang ấy để lại 10 người con và 34 đứa cháu."),
(4, "Năm 50, dịch bệnh bùng phát. Đến cuối năm đó, làng tiêu hoang có 270 người, làng tiết kiệm chỉ còn 184."),
# 5 Chắt và Dành
(5, "Còn bờ tây thì sao? Năm 57, Dành qua đời ở tuổi 88. Ông là người đổ bộ sống thọ nhất của làng tiết kiệm."),
(5, "Hai năm sau, Chắt, vợ ông, cũng ra đi ở tuổi 78. Hai người có 7 người con và 26 đứa cháu. Một gia đình lớn, nhưng vẫn ít hơn gia đình của Phóng."),
(5, "Năm 51, người tiêu hoang bắt đầu trồng khoai môn và kê. Một năm sau, người tiết kiệm cũng trồng được. Năm 55, đảo vượt 500 người."),
(5, "Năm 60, đám cưới đầu tiên giữa hai làng diễn ra. Năm 61, em bé đầu tiên mang dòng máu của cả hai làng chào đời, nhưng bé chỉ sống được 2 năm."),
(5, "Năm 62, kho của làng tiết kiệm đã gom lại được 51 suất. Năm 63, một cơn bão nữa đến, và kho của cả hai làng về số 0."),
(5, "Năm 65, người tiêu hoang cuối cùng trong nhóm đổ bộ qua đời. Năm 69, đến lượt người tiết kiệm cuối cùng. Không còn ai trên đảo nhớ ngày đặt chân lên bờ."),
# 6 cú lật năm 83
(6, "Năm 72, làng tiêu hoang phát minh thuyền độc mộc để đánh cá xa bờ. Hai năm sau, làng tiết kiệm học được từ họ."),
(6, "Từ năm 75, làng tiết kiệm lại tích trữ. Đến năm 82, kho của họ đạt 207 suất ăn, nhiều nhất từ trước tới nay. Kho của làng tiêu hoang lúc đó chưa tới 2 suất."),
(6, "Nghe thì có vẻ người tiết kiệm đã thắng. Nhưng hãy nhìn vào số người. Năm 83, làng tiêu hoang có 713 người. Làng tiết kiệm chỉ có 407."),
(6, "Kho đầy không sinh ra con cháu. Một bữa ăn no hôm nay lại sinh ra thêm người làm cho ngày mai."),
(6, "Năm 84, hai làng chính thức hợp nhất thành một cộng đồng chung. Lúc đó, 59% dòng máu trên đảo là của người tiêu hoang."),
# 7 kỷ nguyên chung
(7, "Nhưng hợp nhất không có nghĩa là hết khổ. Năm 91 và năm 93, hai cuộc nội chiến giữa các dòng họ vì tranh ruộng đất làm 52 rồi 60 người thiệt mạng."),
(7, "Năm 96, cả đảo phát minh chữ viết khắc trên gỗ. Năm 108, hạn hán gây ra nạn đói đầu tiên của cả đảo, lương thực chỉ đủ 44%."),
(7, "Rồi họ làm thủy lợi năm 115, lịch mùa vụ năm 128 và lò nung gạch năm 145. Năm 149, dân số đạt đỉnh 2.775 người."),
(7, "Nhưng năm 151, rừng bị khai thác cạn kiệt, chỉ còn chưa tới 15%. Cùng năm đó, nội chiến làm 104 người chết. Năm 155, họ học cách trồng lại rừng."),
(7, "Năm 174, đảo có trường học đầu tiên. Năm 205, họ đóng được thuyền buồm, nhưng phải đến năm 812, đoàn thuyền đầu tiên mới chở 47 người rời đảo."),
(7, "Trong 1.000 năm, hòn đảo hứng 50 cơn bão lớn, 22 trận hạn hán, 27 trận dịch và 8 cuộc nội chiến. Năm 1.000, đảo còn 2.330 người, và 59% dòng máu vẫn là của người tiêu hoang."),
# 8 60 lần
(8, "Đó chỉ là một lần chạy, và là một trong những lần chênh lệch nhất. Tôi chạy thêm 60 lần với cùng luật chơi. Không lần nào có làng bị xóa sổ, và cả 60 lần hai làng đều hợp nhất."),
(8, "Trước khi hợp nhất, làng tiêu hoang gặp nạn đói trong 44 lần, làng tiết kiệm chỉ 33 lần. Vậy là tiết kiệm đúng là giúp bớt đói."),
(8, "Nhưng ở năm 50, làng tiêu hoang đông hơn trong 40 trên 60 lần. Và đến năm 1.000, dòng máu tiêu hoang chiếm đa số trong 35 lần, trung vị 51%. Gần như hòa, nhưng nghiêng về phía tiêu hoang."),
(8, "Vậy nên bài học của hòn đảo không phải là tiêu hoang tốt hơn. Kho đầy giúp bạn sống sót qua năm đói, còn ăn no giúp bạn có người để cùng sống tiếp. Cả hai đều cần."),
(8, "Nếu bị thả lên hòn đảo này, bạn sẽ là người cất kho như Chắt, hay ăn hết như Phóng? Viết Chắt hoặc Phóng vào phần bình luận kèm lý do, và cho tôi biết cặp đôi nào nên lên đảo ở tập sau."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)


def speak(t):
    rep = {"1.000": "một nghìn", "2.775": "hai nghìn bảy trăm bảy mươi lăm", "2.330": "hai nghìn ba trăm ba mươi"}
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
