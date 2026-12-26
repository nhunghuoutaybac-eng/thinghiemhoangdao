"""Thí nghiệm 08: Sẽ ra sao nếu mỗi ngày bạn giỏi hơn 1%? (seed 18)
Mọi số liệu lấy từ run.json, batch.json, scan.json (habit.py). Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Người ta hay nói: mỗi ngày giỏi hơn 1%, sau một năm bạn sẽ giỏi gấp 37,8 lần. Tôi quyết định thử điều đó trên máy tính."),
(0, "Kết quả: đến ngày 68, bạn trở thành người giỏi nhất trong một thị trấn 1.000 người. Nhưng đến ngày 351, bạn quay về đúng vạch xuất phát."),
(0, "Còn Linh, người bắt đầu giống hệt bạn, cuối năm giỏi gấp gần 23 lần. Chuyện gì đã xảy ra giữa hai người?"),
# 1 luật chơi
(1, "Chào mừng đến với Thí Nghiệm Hoang Đảo, nơi tôi đưa những câu hỏi nếu như vào máy tính để xem chuyện gì thật sự xảy ra. Hôm nay, hòn đảo của chúng ta là một thị trấn 1.000 người. Và nhân vật chính, như mọi lần, là bạn."),
(1, "Mỗi người trong thị trấn có một trình độ khác nhau ở cùng một kỹ năng. Có thể là tiếng Anh, chạy bộ, vẽ, hay bất cứ thứ gì bạn muốn giỏi lên. Bạn đứng đúng ở giữa: 100 điểm, xếp hạng 511 trên 1.000."),
(1, "Người giỏi nhất thị trấn tên là Khoa, 188 điểm. 999 người còn lại sống bình thường, trình độ giữ nguyên suốt cả năm."),
(1, "Còn bạn bắt đầu một thử thách: mỗi ngày tập luyện, trình độ tăng 1%. Nhưng ngày nào nghỉ, bạn mất 1%, vì không dùng thì quên. Chỉ có điều, bạn không bao giờ tụt xuống dưới mức ban đầu."),
(1, "Và đây là phần khác với lý thuyết. Mỗi sáng, bạn có tập hay không phụ thuộc vào động lực. Ngày đầu tiên, động lực của bạn rất cao: 95% khả năng bạn sẽ tập."),
(1, "Mỗi ngày tập, sự hứng thú giảm đi một chút. Tập đủ 7 ngày liền, bạn thấy tự hào, động lực tăng lên. Mỗi lần trình độ cao thêm 10%, bạn thấy mình tiến bộ, động lực tăng mạnh."),
(1, "Nhưng mỗi ngày nghỉ vì lười, động lực giảm. Nghỉ hai ngày liền thì giảm mạnh hơn nữa. Thỉnh thoảng bạn còn bị ốm hoặc bận, phải nghỉ từ 1 đến 4 ngày. Và nếu động lực tụt xuống dưới 20%, bạn bỏ cuộc hẳn."),
(1, "Cùng bắt đầu với bạn là Linh, bạn thân của bạn, cũng 100 điểm, cùng luật chơi. Hai người hẹn nhau: một năm sau sẽ xem ai giỏi hơn."),
# 2 những ngày đầu
(2, "Ngày đầu tiên, bạn tập. 101 điểm. Ngày thứ bảy, cả hai đều tập đủ 7 ngày liền: 107 điểm, và bạn đã vượt qua hơn 100 người trong thị trấn, lên hạng 382."),
(2, "Ngày 14, bạn có 115 điểm, hạng 258. Linh có 110 điểm, vì đã có vài ngày nghỉ. Ngày 21, bạn lên 123 điểm, hạng 164."),
(2, "Ngày 30, sau đúng một tháng, bạn có 135 điểm. Nghe thì không nhiều, chỉ hơn lúc đầu khoảng một phần ba. Nhưng bạn đã đứng hạng 73 trong cả thị trấn."),
(2, "Đây là điều thú vị đầu tiên. Bạn không cần giỏi gấp 37 lần để đứng đầu. Vì người giỏi nhất thị trấn cũng chỉ hơn bạn lúc đầu chưa tới gấp đôi."),
(2, "Ngày 45, bạn lên hạng 20. Ngày 60, hạng 4. Và ngày 68, bạn có 189 điểm, vượt qua Khoa đúng 1 điểm. Bạn là người giỏi nhất thị trấn."),
(2, "Mười ngày sau, ngày 78, Linh cũng vượt qua Khoa. Giờ hai người bạn thân là hai người giỏi nhất trong số 1.000 người."),
# 3 giữa năm
(3, "Ngày 100, bạn có 240 điểm, bỏ xa con số 188 điểm của Khoa. Đến lúc này, chuỗi tập dài nhất của bạn là 39 ngày liền."),
(3, "Nhưng có một điều bạn không để ý. Ngày 109, Linh vượt qua bạn. Từ đó, Linh không bao giờ ở phía sau nữa."),
(3, "Ngày 150, bạn có 350 điểm, Linh có 372 điểm. Khoảng cách vẫn nhỏ. Cả hai vẫn đều đặn. Nếu dừng câu chuyện ở đây, đây là một câu chuyện thành công."),
(3, "Ngày 156 và 157, bạn bị ốm, phải nghỉ hai ngày. Không sao, động lực vẫn còn cao. Bạn quay lại tập ngay."),
# 4 trượt dốc
(4, "Rồi đến ngày 171. Không ốm, không bận. Chỉ là hôm đó bạn không muốn tập. Ngày 172 cũng vậy. Lần đầu tiên, bạn nghỉ hai ngày liền vì lười."),
(4, "Động lực của bạn tụt từ 98% xuống 87%. Vẫn còn cao. Nhưng từ đây, những ngày nghỉ bắt đầu đến dày hơn: ngày 175, ngày 178, ngày 185."),
(4, "Và có một cái bẫy mà bạn không thấy. Khi chuỗi tập bị cắt, bạn không còn được thưởng vì tập đủ tuần. Khi nghỉ nhiều, trình độ tăng chậm lại, nên cũng lâu hơn mới chạm mốc tiến bộ tiếp theo. Những thứ từng giữ bạn lại đều biến mất cùng lúc."),
(4, "Ngày 180, động lực còn 79%. Ngày 189 và 190, lại nghỉ hai ngày liền. Ngày 194, 195, thêm hai ngày nữa. Ngày 200, động lực chỉ còn 40%."),
(4, "Ngày 203, bạn tập buổi cuối cùng. Trình độ của bạn lúc đó là 439 điểm, gấp hơn 4 lần ngày đầu, cao nhất trong cả năm."),
(4, "Ngày 204, 205, 206, bạn nghỉ ba ngày liền. Động lực tụt xuống dưới 20%. Ngày 206, bạn bỏ cuộc."),
# 5 sụp đổ
(5, "Điều đáng sợ là bỏ cuộc không làm bạn mất hết ngay. Ngày 230, bạn vẫn có 335 điểm. Ngày 250, 274 điểm. Bạn vẫn đứng đầu thị trấn, và có lẽ bạn nghĩ mình vẫn ổn."),
(5, "Nhưng mỗi ngày trôi qua lại mất thêm 1%. Ngày 288, bạn mất vị trí số một. Ngày 304, bạn rơi khỏi top 10. Ngày 324, rơi khỏi top 100."),
(5, "Và ngày 351, trình độ của bạn quay về đúng 100 điểm. Ngày cuối cùng của năm, bạn xếp hạng 511, y hệt như ngày đầu tiên. Như thể cả năm đó chưa từng xảy ra."),
(5, "Còn Linh? Linh tập 340 trên 365 ngày. Linh cũng nghỉ 25 ngày, nhưng 16 ngày trong số đó là vì ốm hoặc bận. Cả năm, Linh chỉ nghỉ vì lười đúng 9 ngày."),
(5, "Cuối năm, Linh có 2.292 điểm, giỏi gấp gần 23 lần lúc đầu, và gấp hơn 12 lần Khoa, người từng giỏi nhất thị trấn."),
(5, "Hai người bắt đầu giống hệt nhau, cùng luật chơi, cùng một năm. Bạn tập 176 ngày, Linh tập 340 ngày. Nhưng kết quả không chênh lệch gấp đôi, mà là gấp gần 23 lần."),
# 6 60 lần
(6, "Nhưng có thể bạn chỉ không may. Vậy nên tôi chạy lại thí nghiệm 60 lần, mỗi lần một thị trấn mới, một bạn mới, một Linh mới."),
(6, "Ở 45 trên 60 lần, bạn bỏ cuộc trước khi hết năm. Trung vị là ngày 130. Chỉ 15 lần bạn đi hết cả năm."),
(6, "Ở 39 trên 60 lần, bạn từng đứng nhất thị trấn, trung vị là vào ngày 80. Nhưng đến cuối năm, chỉ 21 lần bạn còn giữ được vị trí đó. 18 lần, bạn đã từng đứng nhất rồi lại đánh mất."),
(6, "Và đây là con số khiến tôi bất ngờ nhất. Ở 33 trên 60 lần, sau một năm, bạn quay về đúng 100 điểm, đúng vạch xuất phát. Nghĩa là trung vị của 60 lần chạy là: không giỏi hơn chút nào."),
(6, "Còn 15 lần bạn không bỏ cuộc thì sao? Kết quả thấp nhất là gấp 13,9 lần, cao nhất gấp 27,4 lần. Không lần nào đạt con số 37,8 lần trong lý thuyết."),
# 7 biến thể
(7, "Vì sao không ai đạt 37,8 lần? Tôi thử một bạn không bao giờ lười, tập mọi ngày trừ khi ốm hay bận. Chỉ những ngày ốm và bận thôi cũng kéo kết quả xuống còn gấp khoảng 25 lần."),
(7, "Rồi tôi thử bỏ động lực đi, cho bạn tập theo một tỉ lệ cố định. Tập 9 trên 10 ngày, kết quả gấp khoảng 12 lần. 8 trên 10 ngày, gấp 6 lần. 7 trên 10 ngày, còn gấp khoảng 3 lần."),
(7, "6 trên 10 ngày, chỉ còn khoảng 1,6 lần, và bạn chỉ đứng nhất thị trấn ở 9 trên 60 lần. Còn nếu cứ 2 ngày nghỉ 1, sau cả năm, bạn gần như không hơn ngày đầu, và không lần nào đứng nhất."),
(7, "Và đây là phần thú vị nhất. Tôi giữ nguyên mọi thứ, chỉ thêm đúng một luật: không bao giờ nghỉ hai ngày liền. Nghỉ một ngày thì được, nhưng ngày hôm sau, dù lười đến đâu, cũng phải tập."),
(7, "Kết quả: số lần bỏ cuộc giảm từ 45 xuống 18 trên 60. Số lần đứng nhất cuối năm tăng từ 21 lên 46. Và trung vị tăng từ gấp 1 lần lên gấp hơn 17 lần."),
(7, "Vì trong mô hình này, bạn không bỏ cuộc vì một ngày nghỉ. Bạn bỏ cuộc vì những ngày nghỉ đi liền nhau, kéo động lực xuống nhanh hơn những ngày tập kéo nó lên."),
# 8 kết
(8, "Tóm lại, thí nghiệm hôm nay cho thấy ba điều. Một: bạn không cần giỏi gấp 37 lần để vượt lên. Chỉ sau 68 ngày, bạn đã đứng nhất thị trấn. Hai: điều khó không phải là bắt đầu, mà là ngày thứ 171, khi không có lý do gì để nghỉ ngoài việc không muốn. Ba: trong 60 lần chạy, hơn một nửa số lần bạn về lại vạch xuất phát, nhưng chỉ cần không bao giờ nghỉ hai ngày liền, số lần bỏ cuộc giảm còn chưa tới một nửa."),
(8, "Đây là mô phỏng giả định trên máy tính với luật chơi đơn giản, giọng đọc và hình minh họa có dùng AI. Con người thật phức tạp hơn nhiều, và kỹ năng thật không mất đi nhanh như vậy."),
(8, "Nhưng bài học thì khá rõ: Linh không giỏi hơn bạn ở ngày đầu tiên. Linh chỉ ít bỏ lỡ hơn bạn vào những ngày không muốn tập."),
(8, "Còn bạn, nếu bắt đầu thử thách 1% mỗi ngày từ ngày mai, bạn sẽ chọn luyện kỹ năng gì? Bình luận cho tôi biết, và gợi ý câu hỏi sẽ ra sao nếu cho thí nghiệm tiếp theo nhé."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)

REP = {"37,8": "ba mươi bảy phẩy tám", "13,9": "mười ba phẩy chín", "27,4": "hai mươi bảy phẩy bốn", "1,6": "một phẩy sáu",
       "2.292": "hai nghìn hai trăm chín mươi hai", "1.000": "một nghìn"}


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
