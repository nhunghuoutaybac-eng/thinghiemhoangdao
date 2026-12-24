"""Kịch bản tập 4 (seed 6): 100 người hướng nội vs 100 người hướng ngoại, luật mới rules.social.
Mọi số liệu lấy từ run.json, chars.json, facts.json, batch.json. Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Tôi thả 100 người hướng nội lên bờ tây và 100 người hướng ngoại lên bờ đông của cùng một hòn đảo hoang. Cùng tuổi, cùng tay nghề, cùng hiểu biết. Khác nhau đúng một điều: thích ở một mình, hay thích tụ tập."),
(0, "Suốt 30 năm đầu, người hướng ngoại dẫn trước. Họ kết đôi nhanh hơn, sinh nhiều con hơn, và năm 30, làng của họ có 205 người, làng hướng nội chỉ có 178."),
(0, "Rồi bốn trận dịch ập đến. Năm 58, khi hai làng hợp nhất, 53% dòng máu trên đảo lại là của người hướng nội. Chuyện gì đã xảy ra trên hòn đảo này?"),
# 1 luật chơi
(1, "Trước hết là luật chơi. Cả hai nhóm đều từ 18 đến 40 tuổi, biết săn bắt, hái lượm, đánh cá ở mức như nhau, và hiểu biết cũng như nhau. Mỗi người cần một suất ăn mỗi năm. Thiếu ăn thì dễ ốm, dễ chết, và ít sinh con hơn."),
(1, "Người hướng ngoại thích gặp gỡ. Họ ghép đôi nhanh hơn, dễ tin người lạ hơn, và hay đi thám hiểm, nên dễ gặp làng bên kia sớm hơn."),
(1, "Người hướng nội thì ngược lại. Họ ít tụ tập, ghép đôi chậm hơn, nhưng có nhiều thời gian yên tĩnh để mày mò, nên nghĩ ra phát minh nhanh hơn."),
(1, "Còn một điều nữa: ở đâu đông người tụ tập, ở đó dịch bệnh lây nhanh. Khi dịch đến, người hướng ngoại bị nặng hơn khoảng hai lần rưỡi."),
(1, "Bão, hạn hán và dịch bệnh xảy ra ngẫu nhiên. Mọi con số trong video là kết quả mô phỏng trên máy tính, không phải do tôi viết sẵn."),
(1, "Tôi cũng theo dõi vài người cụ thể và đặt tên cho họ để dễ kể. Ở bờ tây có Lặng, một cô gái hướng nội 21 tuổi. Ở bờ đông có Rộn, một chàng trai hướng ngoại 26 tuổi. Hãy nhớ hai cái tên này."),
# 2 ba mươi năm đầu
(2, "Ngay ngày đầu tiên, cả 50 phụ nữ hướng ngoại đều đã có đôi. Bên hướng nội là 48 trên 50. Chênh lệch rất nhỏ, nhưng nó sẽ lớn dần."),
(2, "Năm thứ nhất, cả hai làng cùng đón em bé đầu tiên. Bé trai đầu tiên của làng hướng ngoại, tôi gọi là Nắng, sẽ sống tới 66 tuổi và có 10 người con. Còn bé đầu tiên của làng hướng nội chỉ sống được 3 năm."),
(2, "Năm 6, người hướng nội nghĩ ra bẫy cá và lưới đan. Người hướng ngoại phải đến năm 9 mới làm được."),
(2, "Năm 10, một cơn bão lớn quét qua đảo. Cùng năm đó, người hướng nội biết phơi khô và xông khói thực phẩm. Người hướng ngoại chậm hơn họ 7 năm."),
(2, "Năm 11, hai nhóm chạm mặt nhau lần đầu tiên trong rừng giữa đảo. Năm 13, người hướng nội làm ra thuốc thảo dược và biết đun sôi nước uống."),
(2, "Nhưng phát minh không tự sinh ra em bé. Trong 30 năm đầu, làng hướng ngoại đón 179 em bé, làng hướng nội chỉ có 161."),
(2, "Năm 20, làng hướng ngoại có 169 người, làng hướng nội 151. Đến năm 30, cách biệt là 205 so với 178. Nếu câu chuyện dừng ở đây, người hướng ngoại đã thắng."),
# 3 trận dịch đầu tiên
(3, "Năm 23, người hướng nội làm ra đồ gốm. Lần này người hướng ngoại không cần tự nghĩ: họ học luôn từ làng bên kia, ngay trong năm đó."),
(3, "Năm 30, đám cưới đầu tiên giữa hai làng diễn ra. Năm 31, em bé đầu tiên mang dòng máu của cả hai làng chào đời, nhưng bé chỉ sống được 4 năm."),
(3, "Cha mẹ em bé ấy cũng không may mắn. Người cha hướng ngoại mất năm 34, khi mới 24 tuổi. Người mẹ hướng nội sẽ ngã xuống trong cuộc xung đột năm 45, lúc 34 tuổi."),
(3, "Rồi năm 32, dịch bệnh bùng phát. Trong năm có dịch đó, làng hướng nội mất 10 trên 186 người. Làng hướng ngoại mất 37 trên 209 người."),
(3, "Chỉ trong một năm, lợi thế 30 năm gần như biến mất. Năm 33, lần đầu tiên làng hướng nội đông hơn: 199 người so với 187."),
(3, "Những cuộc gặp gỡ, những buổi tụ tập, chính là thứ giúp người hướng ngoại đông lên. Và cũng chính thứ đó giúp dịch bệnh lan nhanh trong làng của họ."),
# 4 năm 45
(4, "Năm 36, người hướng nội bắt đầu trồng khoai môn và kê. Người hướng ngoại lại học theo ngay trong năm."),
(4, "Năm 39 và năm 40, hai cơn bão lớn liên tiếp. Năm 40, làng hướng ngoại lại nhỉnh hơn một chút: 191 so với 186. Cuộc đua vẫn chưa ngã ngũ."),
(4, "Rồi đến năm 45, năm tồi tệ nhất. Hạn hán làm rừng và mùa màng giảm một nửa. Cả hai làng cùng gặp nạn đói đầu tiên: làng hướng nội chỉ đủ 60% lương thực, làng hướng ngoại đủ 66%."),
(4, "Cùng năm đó, dịch bệnh quay lại. Làng hướng nội mất 28 người, làng hướng ngoại mất 41 người."),
(4, "Đói và bệnh dẫn tới xung đột tranh giành lương thực giữa hai làng. Bờ tây mất 8 người, bờ đông mất 11 người."),
(4, "Rộn qua đời đúng năm 45, ở tuổi 71. Chàng trai hướng ngoại ngày nào để lại 9 người con và 16 đứa cháu."),
(4, "Cuối năm 45, làng hướng nội còn 157 người. Làng hướng ngoại chỉ còn 126. Chỉ một năm trước, con số đó còn là 174."),
# 5 hợp nhất
(5, "Năm 49, dịch quay lại lần thứ ba: làng hướng nội mất 8 người, làng hướng ngoại mất 15. Năm 56, lần thứ tư: 10 người so với 20 người."),
(5, "Cộng cả bốn năm có dịch, làng hướng ngoại mất 113 người, làng hướng nội mất 56. Gấp đôi."),
(5, "Năm 58, hai làng chính thức hợp nhất thành một cộng đồng chung. Lúc đó đảo có 358 người, và 53% dòng máu là của người hướng nội."),
# 6 Lặng và Nắng
(6, "Còn Lặng thì sao? Cô gái hướng nội ít nói ấy sống tới 86 tuổi, có 8 người con và 22 đứa cháu."),
(6, "Tính chung, 100 người hướng ngoại đổ bộ có 238 người con, còn 100 người hướng nội có 224. Người hướng ngoại sinh nhiều hơn, nhưng cũng mất nhiều hơn."),
(6, "Năm 62, người hướng ngoại cuối cùng trong nhóm đổ bộ qua đời. Lặng còn sống thêm 3 năm nữa. Năm 65, bà ra đi, là người cuối cùng trong 200 người đã đặt chân lên đảo."),
(6, "Còn Nắng, em bé đầu tiên của làng hướng ngoại, mất năm 67 và để lại 30 đứa cháu. Con cháu của Lặng và của Nắng giờ sống chung một làng."),
# 7 kỷ nguyên chung
(7, "Nhưng hợp nhất không có nghĩa là hết khổ. Từ năm 67 đến năm 95, thêm sáu trận dịch nữa quét qua đảo. Riêng năm 95, cả đảo mất 75 trên 722 người."),
(7, "Năm 86, cả đảo có chữ viết khắc trên gỗ. Năm 105, họ làm thủy lợi và ruộng bậc thang. Năm 109, dân số vượt 1.000 người."),
(7, "Năm 131, đảo vượt 2.000 người, và năm 145, dân số đạt đỉnh 2.620. Năm 160, đảo có trường học đầu tiên."),
(7, "Năm 190, họ đóng được thuyền buồm. Năm 257, đoàn thuyền đầu tiên chở 46 người rời đảo đi tìm vùng đất mới. Tổng cộng có 7 đoàn thuyền ra đi."),
(7, "Trong 1.000 năm, hòn đảo hứng 55 cơn bão lớn, 25 trận hạn hán, 29 trận dịch và 4 cuộc nội chiến. Năm 1.000, đảo còn 2.292 người, và 52% dòng máu vẫn là của người hướng nội."),
# 8 60 lần
(8, "Đó chỉ là một lần chạy. Tôi chạy thêm 60 lần với cùng luật chơi. Không lần nào có làng bị xóa sổ, và cả 60 lần hai làng đều hợp nhất."),
(8, "Trong cả 60 lần, người hướng nội luôn tự nghĩ ra nhiều phát minh hơn trước khi hợp nhất. Trung vị là 6 phát minh, so với 3 của người hướng ngoại."),
(8, "Trong 50 lần có dịch trước khi hợp nhất, làng hướng ngoại mất nhiều người hơn ở 48 lần."),
(8, "Còn nếu không có dịch thì sao? Có 10 lần đảo không gặp trận dịch nào trước khi hợp nhất. Trong 10 lần đó, dòng máu hướng ngoại chiếm đa số ở 7 lần. Vậy kẻ quyết định trận đấu này chính là dịch bệnh."),
(8, "Và người hướng ngoại chỉ dẫn trước ở năm 30 trong 19 lần. Nghĩa là lần chạy tôi vừa kể là một lần người hướng ngoại chơi tốt hơn bình thường."),
(8, "Đến năm 1.000, dòng máu hướng nội chiếm đa số trong 42 trên 60 lần, trung vị 54%. Không phải thắng tuyệt đối, nhưng nghiêng rõ về một phía."),
(8, "Vậy hòn đảo nói gì? Không phải hướng ngoại là xấu. Gặp gỡ giúp họ đông lên rất nhanh. Nhưng trên một hòn đảo chưa có thuốc men, khoảng cách và sự yên tĩnh lại là một tấm khiên."),
(8, "Đây là mô phỏng giả định, không phải nghiên cứu về tính cách con người thật. Nhưng nó cho thấy một điều: điểm mạnh nào cũng có cái giá của nó."),
(8, "Còn bạn, nếu bị thả lên hòn đảo này, bạn sẽ sống ở làng của Lặng hay làng của Rộn? Viết Lặng hoặc Rộn vào phần bình luận kèm lý do, và cho tôi biết cặp nào nên lên đảo ở tập sau."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)


def speak(t):
    rep = {"1.000": "một nghìn", "2.000": "hai nghìn", "2.620": "hai nghìn sáu trăm hai mươi",
           "2.292": "hai nghìn hai trăm chín mươi hai"}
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
