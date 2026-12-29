"""Thí nghiệm 11: Sẽ ra sao nếu bạn XUYÊN KHÔNG về làng cổ với kiến thức hiện đại? (seed 44)
Mọi số liệu lấy từ run.json, base.json, batch.json, ablate.json, stats.json (xuyen.py). Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Nếu một sáng thức dậy, bạn thấy mình đang ở một ngôi làng cổ cách đây cả nghìn năm, với toàn bộ kiến thức của người hiện đại, bạn sẽ thay đổi được gì? Tôi đã thử điều đó trên máy tính."),
(0, "Bạn biết làm xà phòng, guồng nước, thậm chí cả máy in. Nhưng sau 20 năm, thứ làm thay đổi cả ngôi làng lại là một cây kim khâu. Còn chiếc máy in khiến bạn mất hơn 7 năm và 13 lần thất bại."),
(0, "Và có một câu hỏi lớn hơn: kiến thức hiện đại có cứu được ai không, nếu không ai chịu nghe bạn?"),
# 1 luật chơi
(1, "Chào mừng đến với Thí Nghiệm Hoang Đảo, nơi tôi đưa những câu hỏi nếu như vào máy tính để xem chuyện gì thật sự xảy ra. Hôm nay, hòn đảo của chúng ta là một ngôi làng cổ tưởng tượng, 100 người, sống bằng ruộng lúa. Và người lạ vừa xuất hiện giữa làng, như mọi lần, là bạn."),
(1, "Bạn mang theo trong đầu 10 thứ của thế giới hiện đại: đun sôi nước uống, xà phòng từ tro và mỡ, phân ủ, luân canh, xe cút kít, kho lương dự trữ, guồng nước tưới ruộng, la bàn từ kim khâu, pin từ quả chanh, và máy in."),
(1, "Mỗi thứ cần một số tháng làm việc. Bạn chỉ nhớ lờ mờ cách làm, nên mỗi lần làm xong vẫn có thể hỏng. Xà phòng chỉ thành công 40% mỗi lần thử. Máy in chỉ 25%."),
(1, "Việc lớn thì cần người phụ. Kho lương cần 4 người, guồng nước cần 8 người, máy in cần 3 người. Và chỉ người đủ tin bạn mới chịu giúp."),
(1, "Đó là luật quan trọng nhất: làm ra thứ gì thì dân làng cũng chỉ dùng nếu họ tin bạn. Lúc đầu, điểm tin tưởng trung bình chỉ khoảng 5 trên 100. Bạn là một người lạ nói những điều kỳ quặc."),
(1, "Niềm tin tăng khi họ thấy điều gì đó kỳ diệu, hoặc thấy lợi ích tận mắt, như ruộng nhà bên tốt hơn. Niềm tin giảm khi bạn thất bại trước mặt cả làng. Và niềm tin lan qua bạn bè."),
(1, "Mùa màng thì do trời: có năm được mùa, có năm mất mùa. Tôi cho chạy song song một ngôi làng giống hệt, cùng những năm được và mất mùa, nhưng không có bạn. Ta sẽ so sánh hai làng sau 20 năm."),
(1, "Bạn chọn cách mà người hiện đại nào cũng nghĩ là hợp lý: làm thứ hữu ích nhất trước. Tôi sẽ theo dõi bạn và ba người trong làng: bà Tư, người lớn tuổi nhất; anh Ba, 30 tuổi, làm ruộng; và bé Cún, 8 tuổi."),
# 2 không ai nghe
(2, "Tháng đầu tiên, bạn dạy cả làng đun sôi nước trước khi uống. Rất dễ, chỉ mất một tháng. Nhưng không một ai làm theo."),
(2, "Bạn chuyển sang xà phòng. Lần thử đầu, hỏng. Lần thứ hai, hỏng. Bạn thất bại 9 lần liền, gần hai năm trời, mới làm ra được bánh xà phòng đầu tiên vào tháng 23."),
(2, "Mỗi lần hỏng, cả làng lại nhìn bạn kỳ quặc hơn. Cuối năm đầu tiên, điểm tin tưởng trung bình gần như bằng 0. Bà Tư chưa bao giờ tin bạn. Tháng 11, bà qua đời vì tuổi già."),
(2, "Bạn không bỏ cuộc. Từ tháng 24 đến tháng 33, bạn làm xong phân ủ, luân canh và xe cút kít, ba thứ có thể làm ruộng tốt hơn hẳn."),
(2, "Nhưng tháng 30, chỉ có đúng 1 người trong làng dùng thử một trong những thứ bạn làm. Gần ba năm, bạn biết cách làm làng no hơn, sạch hơn, và gần như không ai nghe bạn."),
(2, "Kiến thức của bạn không sai. Chỉ là chưa ai tin bạn đủ để thử."),
# 3 la bàn
(3, "Tháng 34, bạn làm một thứ gần như vô dụng: bạn cọ cây kim khâu vào miếng vải, đặt nó lên một chiếc lá nổi trên bát nước. Cây kim tự xoay và luôn chỉ về một hướng."),
(3, "Cả làng kéo đến xem. Chỉ sau một tháng, điểm tin tưởng trung bình từ khoảng 8 vọt lên 27, gấp hơn ba lần."),
(3, "Rồi bạn làm pin từ quả chanh. Tháng 38, điểm tin tưởng lên gần 38. Cũng tháng đó, anh Ba bắt đầu đun sôi nước uống và dùng xà phòng."),
(3, "Hai món đồ chẳng làm ra thêm hạt lúa nào. Nhưng chúng làm được điều mà ba năm làm việc chăm chỉ không làm được: khiến người ta chịu lắng nghe."),
# 4 làng thay đổi
(4, "Tháng 39, lần đầu tiên có đủ người chịu giúp. Bạn xây kho lương dự trữ, xong sau 4 tháng. Tháng 43, bạn bắt đầu làm guồng nước. Lần đầu hỏng, nhưng tháng 51, guồng nước đã quay."),
(4, "Tháng 42, có 29 người làm theo ít nhất một điều bạn dạy. Tháng 60, con số đó là 74 trên 111 người."),
(4, "Cuối năm thứ 5, làng của bạn có 111 người và lương thực dư khoảng 30% so với nhu cầu. Làng không có bạn có 105 người, dư khoảng 10%."),
(4, "Tháng 75, bé Cún vừa đủ 14 tuổi. Việc đầu tiên Cún làm theo bạn là dùng xe cút kít để chở lúa."),
# 5 mất mùa
(5, "Rồi năm thứ 6, trời hạn, mất mùa. Ở làng không có bạn, lương thực chỉ đủ khoảng 73% nhu cầu. 14 người chết đói. Dân số từ 105 người rơi xuống 90."),
(5, "Ở làng của bạn, cùng một năm hạn đó. Nhờ guồng nước, kho lương, ruộng phân ủ và luân canh, lương thực vẫn đủ. Không một ai chết đói. Dân số còn tăng lên 114 người."),
(5, "Năm thứ 8 lại mất mùa. Làng không có bạn thêm 4 người chết đói. Làng của bạn, 0 người."),
(5, "Đó là lúc cả làng thấy tận mắt. Không còn là chuyện cây kim biết chỉ hướng nữa. Là chuyện con cái họ có cơm ăn."),
# 6 máy in
(6, "Còn chiếc máy in, thứ ấn tượng nhất bạn biết? Bạn bắt đầu làm từ tháng 52. Lần thử đầu tiên hỏng ở tháng 71. Rồi hỏng lần nữa, và lần nữa."),
(6, "Sau 13 lần thất bại, niềm tin của cả làng tụt từ khoảng 58 ở năm thứ 6 xuống còn 29 ở tháng 131. Người ta bắt đầu nghĩ bạn lại quay về làm người lạ kỳ quặc."),
(6, "Tháng 137, năm thứ 12, sau hơn 7 năm, chiếc máy in đầu tiên in được trang giấy. Điểm tin tưởng vọt lên 63."),
(6, "Nhưng trong mô phỏng này, máy in không thêm một hạt lúa nào và không giữ thêm được ai. Bỏ nó đi, cuối cùng làng vẫn có khoảng 134 người, gần như y hệt."),
# 7 sau 20 năm
(7, "Năm 17 và năm 18, trời hạn hai năm liền. Làng không có bạn thêm 15 người chết đói, dân số chỉ còn 74 người. Làng của bạn không có ai chết đói."),
(7, "Sau 20 năm, làng của bạn có 136 người. Làng không có bạn chỉ còn 73 người, ít hơn lúc bắt đầu. Cả 20 năm, làng không có bạn có 33 người chết đói. Làng của bạn: 0."),
(7, "Cuối cùng, điểm tin tưởng trung bình là 95 trên 100. 75 người dùng cả năm thứ bạn dạy làm ruộng và giữ vệ sinh. Bé Cún giờ đã gần 28 tuổi, và tin bạn gần như tuyệt đối."),
(7, "Nhưng hãy nhớ lại: ba năm đầu, gần như không ai làm theo bạn. Mọi thứ chỉ bắt đầu từ cây kim khâu ở tháng 34."),
# 8 60 lần + bỏ đi
(8, "Có thể đây chỉ là một lần chạy may mắn. Vậy nên tôi chạy lại 60 lần, mỗi lần một ngôi làng mới, những người mới, những năm mất mùa mới."),
(8, "Kết quả: 59 trên 60 lần, sau 20 năm làng có bạn đông người hơn làng không có bạn. Trung vị: 113 người so với 83 người. Làng không có bạn tụt dưới 100 người 55 trên 60 lần."),
(8, "Cộng cả 60 lần, làng không có bạn có 1.461 người chết đói. Làng có bạn: 230 người. Nhưng trung vị, phải đến năm thứ 6 mới có một nửa người lớn chịu đun sôi nước uống."),
(8, "Rồi tôi thử bỏ từng thứ một trong 10 thứ bạn biết. Bỏ máy in, dân số trung vị vẫn khoảng 113 người. Gần như không thay đổi gì."),
(8, "Nhưng bỏ cây kim khâu, tức la bàn, dân số trung vị chỉ còn khoảng 97 người, và số người chết đói trung vị tăng từ khoảng 3 lên 13. 52 trên 60 lần, làng nhỏ hơn. Thứ vô dụng nhất lại là thứ quan trọng nhất."),
# 9 nếu như
(9, "Vậy nếu bạn làm máy in trước tiên, vì nó ấn tượng nhất? Trung vị 60 lần, làng còn khoảng 107 người, và khoảng 7 người chết đói. Kém hơn làm thứ hữu ích trước."),
(9, "Còn nếu bạn bắt đầu bằng la bàn rồi xen kẽ thứ hữu ích? Khoảng 109 người và 3 người chết đói, gần bằng cách làm thứ hữu ích trước."),
(9, "Vậy nên điều quyết định không phải bạn biết nhiều đến đâu, mà là bao lâu sau người ta mới chịu tin bạn."),
# 10 kết
(10, "Tóm lại, thí nghiệm hôm nay cho thấy ba điều. Một: kiến thức đúng chưa đủ, phải có người tin. Hai: một điều nhỏ mà ai cũng tận mắt thấy có thể mở đường cho những điều lớn. Ba: thứ hoành tráng nhất chưa chắc là thứ có ích nhất."),
(10, "Đây là mô phỏng giả định trên máy tính với luật chơi đơn giản và các con số do tôi đặt ra, không phải lịch sử thật của nơi nào. Tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."),
(10, "Ngoài đời cũng vậy: muốn người khác nghe một ý tưởng hay, đôi khi trước hết bạn phải cho họ thấy một điều nhỏ mà họ tin được."),
(10, "Còn bạn, nếu được xuyên không về làng cổ, bạn sẽ làm thứ gì đầu tiên để cả làng tin bạn? Bình luận cho tôi biết nhé."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)

REP = {"1.461": "một nghìn bốn trăm sáu mươi mốt"}


def speak(t):
    for a, b in REP.items():
        t = t.replace(a, b)
    t = re.sub(r"(\d+)%", r"\1 phần trăm", t)
    assert not re.search(r"\d[.,]\d", t), t
    return t


spoken = [speak(t) for _, t in L]
json.dump(spoken, open("spoken.json", "w"), ensure_ascii=False, indent=0)
open("narration.txt", "w").write("\n".join(t for _, t in L))
print(len(L), "câu", sum(len(t.split()) for t in spoken), "tiếng", sum(len(t) for t in spoken), "ký tự")
