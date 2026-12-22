"""Kịch bản tập 2 (seed 10). Mọi số liệu lấy từ run.json, chars.json, batch.json. Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Tôi thả 100 người tiền sử lên bờ tây và 100 người hiện đại lên bờ đông của cùng một hòn đảo hoang. Không điện, không điện thoại, không ai đến cứu."),
(0, "Người hiện đại phát minh ra lưới, gốm, ruộng, thuyền và cả chữ viết. Người tiền sử, trong cùng thời gian đó, chỉ tự nghĩ ra đúng một thứ."),
(0, "Vậy mà khi tôi chạy mô phỏng này 60 lần, có tới 53 lần, phần lớn dòng máu trên đảo vào năm 1.000 là của người tiền sử. Chuyện gì đã xảy ra?"),
# 1 luật chơi
(1, "Trước hết là luật chơi. Nhóm người tiền sử từ 16 đến 40 tuổi. Họ cực giỏi việc tay chân: săn bắt, hái lượm, đánh cá, dựng lều. Họ đoàn kết và biết để dành."),
(1, "Nhưng họ gần như không biết gì về khoa học. Nhóm người hiện đại từ 20 đến 45 tuổi. Họ biết nhiều kiến thức, học nhanh, nhưng kỹ năng sinh tồn thì rất kém."),
(1, "Hòn đảo có rừng, có biển và có đất trồng. Rừng và cá tự hồi phục, nhưng sẽ cạn nếu khai thác quá sức. Mỗi người cần một suất ăn mỗi năm."),
(1, "Phát minh đến từ điểm nghiên cứu, tức là số người lớn nhân với hiểu biết. Bão, hạn hán và dịch bệnh xảy ra ngẫu nhiên. Mọi sự kiện trong video là kết quả mô phỏng, không phải do tôi viết sẵn."),
(1, "Tôi cũng theo dõi vài người cụ thể trong lần chạy này, và đặt tên cho họ để dễ kể. Hãy nhớ những cái tên này, vì số phận của họ sẽ quyết định cả hòn đảo."),
(1, "Ở bờ tây có Đá, một người tiền sử 23 tuổi. Ở bờ đông có Minh, một người hiện đại cũng 23 tuổi. Hai người cùng tuổi, hai thế giới cách nhau hàng chục nghìn năm, giờ sống trên cùng một hòn đảo. Ai sẽ để lại nhiều con cháu hơn?"),
# 2 năm 1-13
(2, "Năm thứ nhất, cả hai làng đều đón em bé đầu tiên. Làng tiền sử có 110 người, làng hiện đại có 111 người. Một cuộc đua cân bằng."),
(2, "Nhưng em bé đầu tiên của làng hiện đại chỉ sống được 4 năm. Còn bé gái đầu tiên của làng tiền sử sẽ sống tới 80 tuổi và có 10 người con."),
(2, "Năm thứ 5, người hiện đại phát minh bẫy cá và lưới đan. Năm thứ 8, họ biết phơi khô, xông khói. Năm thứ 10, họ có thuốc thảo dược và biết đun sôi nước."),
(2, "Ba phát minh chỉ trong mười năm. Còn người tiền sử: không có gì cả, họ vẫn sống như tổ tiên của họ. Vậy ai đông hơn? Năm thứ 10, làng tiền sử có 189 người. Làng hiện đại chỉ có 138."),
(2, "Lý do rất đơn giản. Biết lý thuyết về lưới cá không làm bạn no. Người tiền sử ra rừng là có ăn, nên trẻ con sinh ra nhiều hơn và sống sót nhiều hơn."),
(2, "Nhưng lợi thế đó không kéo dài. Năm 11 và năm 13 có hai cơn bão lớn, rồi năm 18 dịch bệnh bùng phát. Làng hiện đại đã có thuốc thảo dược, làng tiền sử thì chưa. Từ năm 10 đến năm 20, làng tiền sử tụt từ 189 xuống 144 người, còn làng hiện đại vẫn giữ ở mức 137."),
# 3 chạm mặt, dạy nghề
(3, "Quay lại năm 13. Giữa mùa bão, hai nhóm chạm mặt nhau lần đầu tiên trong rừng giữa đảo. Không ai biết bên kia sẽ là bạn hay thù. Một bên mặc da thú, một bên mặc quần áo của thế giới hiện đại."),
(3, "Năm 20, người hiện đại làm ra đồ gốm. Rồi năm 23, xảy ra một chuyện mà tôi không ngờ tới."),
(3, "Người tiền sử bắt đầu dạy người hiện đại cách đi rừng, đánh cá và dựng nhà. Những người từng đi học đại học giờ ngồi học nghề từ người chưa từng thấy chữ."),
(3, "Đổi lại, người tiền sử học được làm gốm năm 26, rồi trồng khoai môn và kê năm 30, ngay trong năm người hiện đại vừa nghĩ ra cách trồng."),
(3, "Năm 32, người tiền sử tự nghĩ ra bẫy cá. Đây là phát minh duy nhất họ tự làm ra, muộn hơn bên kia 27 năm."),
# 4 Lúa và Khang
(4, "Năm 30 còn có một sự kiện lớn hơn: ba đám cưới đầu tiên giữa hai làng. Một cô dâu là Lúa, 17 tuổi, con gái của Đá. Chú rể là Khang, 18 tuổi, con của hai người hiện đại."),
(4, "Khang chuyển sang sống ở bờ tây cùng vợ. Năm 31, đứa con trai đầu tiên mang dòng máu của cả hai làng chào đời. Tôi gọi cậu bé là Sóc."),
(4, "Có vẻ như hai làng sắp hòa làm một, và câu chuyện sẽ có một cái kết đẹp. Nhưng năm 35, sau một trận bão, hai làng xung đột vì tranh giành lương thực."),
(4, "Bờ tây mất 9 người, bờ đông mất 13 người. Và một trong những người ngã xuống ở bờ tây là Lúa. Cô mới 22 tuổi."),
# 5 suy tàn bờ đông
(5, "Từ đây, làng hiện đại bắt đầu lụi dần. Năm 42, Đá qua đời ở tuổi 65. Ông để lại 9 người con và tổng cộng 42 đứa cháu."),
(5, "Năm 43, trung bình hiểu biết trên đảo tụt xuống dưới ngưỡng. Điện, điện thoại, máy móc giờ chỉ còn là chuyện kể của người già."),
(5, "Năm 45, cả hai làng cùng gặp nạn đói đầu tiên. Lương thực bờ tây đủ 72%, bờ đông chỉ đủ 67%. Lại một trận xung đột: bờ tây mất 2 người, bờ đông mất 5."),
(5, "Cũng năm đó, Minh qua đời ở tuổi 68. Anh có 7 người con nhưng chỉ có 15 đứa cháu, chưa bằng một nửa số cháu của Đá."),
(5, "Năm 54, xung đột lần thứ ba. Bờ tây mất 4 người, bờ đông mất 11. Làng hiện đại chỉ còn 88 người, trong khi làng tiền sử có 254 người."),
(5, "Lúc này, dòng máu người hiện đại chỉ còn chiếm 28% trên toàn đảo. Nếu dừng mô phỏng ở đây, câu trả lời đã quá rõ ràng: người tiền sử thắng tuyệt đối. Nhưng tôi không dừng lại."),
(5, "Năm 63, người đổ bộ cuối cùng qua đời. Không còn ai trên đảo từng tận mắt thấy thế giới hiện đại."),
# 6 cú hồi sinh
(6, "Nhưng câu chuyện chưa kết thúc. Năm 68, chính làng hiện đại đang lụi tàn lại phát minh ra thuyền độc mộc để đánh cá xa bờ. Hai năm sau, bờ tây cũng học được."),
(6, "Năm 70, đảo vượt 500 người. Bờ tây ngày càng đông đúc, còn bờ đông vẫn rộng đất. Theo luật của mô phỏng, khi trai gái hai làng cưới nhau, người chồng chuyển về làng của vợ."),
(6, "Từ năm 90 đến năm 125, bờ tây giảm từ 603 xuống 498 người, còn bờ đông tăng từ 208 lên 557 người. Lần đầu tiên, bờ đông đông hơn."),
(6, "Năm 114, làng hiện đại phát minh chữ viết khắc trên gỗ, và bờ tây học được ngay trong năm đó. Từ đây, kiến thức không còn bị mai một qua từng thế hệ, và đây chính là bước ngoặt của cả hòn đảo."),
(6, "Năm 117, đảo vượt 1.000 người. Năm 133, hai làng chính thức hợp nhất thành một cộng đồng chung."),
# 7 kỷ nguyên chung
(7, "Còn Sóc, đứa trẻ lai đầu tiên, mất năm 67 ở tuổi 36. Cậu để lại 4 người con và 18 đứa cháu. Khang, cha cậu, sống tới 74 tuổi."),
(7, "Sau khi hợp nhất, cả đảo phát minh thủy lợi năm 161, lịch mùa vụ năm 173, lò nung gạch năm 190. Năm 190, đảo vượt 2.000 người."),
(7, "Năm 199, dân số đạt đỉnh 2.607 người. Cùng năm đó họ học cách trồng lại rừng, nhưng đã quá muộn. Năm 202, rừng chỉ còn chưa tới 15%."),
(7, "Năm 217, hòn đảo có trường học đầu tiên. Năm 248, họ đóng được thuyền buồm, và năm 277, đoàn thuyền đầu tiên chở 35 người rời đảo đi tìm vùng đất mới."),
(7, "Nhưng đất trồng có hạn. Năm 352, nội chiến giữa các dòng họ vì tranh ruộng làm 73 người chết. Chỉ 14 năm sau, thêm 55 người nữa."),
(7, "Trong 1.000 năm, đảo hứng 61 cơn bão, 29 trận hạn hán, 25 trận dịch, 5 cuộc nội chiến và tiễn 4 đoàn thuyền ra biển."),
# 8 cú lật cuối
(8, "Và đây là điều thú vị nhất. Đến năm 300, hiểu biết trung bình của người dân đã gần bằng người hiện đại lúc đổ bộ, còn kỹ năng sinh tồn thì cao hơn cả người tiền sử."),
(8, "Hòn đảo không chọn một bên. Nó lấy đôi tay của người tiền sử và cái đầu của người hiện đại."),
(8, "Năm 1.000, đảo còn 2.071 người. Trong lần chạy này, 54% dòng máu là của người tiền sử, 46% là của người hiện đại."),
# 9 60 lần
(9, "Đó chỉ là một lần chạy. Tôi chạy thêm 60 lần với cùng luật chơi. Không lần nào có làng bị xóa sổ, và cả 60 lần hai làng đều hợp nhất."),
(9, "Trong 58 lần, người tiền sử là bên dạy nghề cho người hiện đại, trung bình vào năm 26. Và 53 trên 60 lần, người tiền sử chiếm phần lớn dòng máu vào năm 1.000."),
(9, "Có một lần dòng máu hiện đại chiếm tới 94%, nhưng cũng có lần chỉ còn 12%. Tính trung vị, người hiện đại chỉ giữ được 35%."),
(9, "Vậy nên, kiến thức giúp bạn phát minh ra tương lai. Nhưng để có tương lai, trước hết bạn phải sống sót qua mùa đói năm nay."),
(9, "Nếu bị thả lên hòn đảo này, bạn sẽ theo Đá hay theo Minh? Viết Đá hoặc Minh vào phần bình luận, kèm lý do của bạn, và cho tôi biết cặp đôi nào nên được thả lên đảo ở tập sau."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)


def speak(t):
    rep = {"1.000": "một nghìn", "2.000": "hai nghìn", "2.607": "hai nghìn sáu trăm linh bảy",
           "2.071": "hai nghìn không trăm bảy mươi mốt"}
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
