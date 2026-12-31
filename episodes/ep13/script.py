"""Thí nghiệm 13: Sẽ ra sao nếu bạn đặt 10 MỤC TIÊU NĂM MỚI? (seed 53)
Mọi số liệu lấy từ run.json, batch.json, stats.json (goals.py). Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Năm mới, bạn viết ra 10 mục tiêu: tập thể dục, đọc sách, dậy lúc 6 giờ, học tiếng Anh, bỏ trà sữa, và còn nữa. Tôi đã đưa danh sách đó vào máy tính, rồi để bạn sống trọn một năm."),
(0, "Đến ngày thứ 10, bạn đã bỏ 5 trong 10 mục tiêu. Và tập thể dục, mục tiêu đầu tiên trong danh sách, cả năm không được buổi nào."),
(0, "Nhưng điều bất ngờ nhất không nằm ở đó. Một người hàng xóm chỉ đặt đúng 1 mục tiêu là tập thể dục, cuối năm tập 364 buổi."),
# 1 luật chơi
(1, "Chào mừng đến với Thí Nghiệm Hoang Đảo, nơi tôi đưa những câu hỏi nếu như vào máy tính để xem chuyện gì thật sự xảy ra. Hôm nay, hòn đảo của chúng ta là một thị trấn tưởng tượng 1.000 người, và ai cũng đặt mục tiêu năm mới."),
(1, "Người thì đặt 1 mục tiêu, người đặt 2, người đặt 3, cứ thế cho đến 10, mỗi mức 100 người. Bạn là người chăm chỉ nhất: bạn đặt cả 10."),
(1, "Luật một: mỗi mục tiêu tốn một ít sức tự giác mỗi ngày. Uống đủ nước hay để dành 50 nghìn thì tốn ít. Tập thể dục hay bớt lướt điện thoại thì tốn nhiều nhất, gấp ba lần."),
(1, "Luật hai: mỗi ngày bạn có một lượng sức tự giác nhất định. Ngày đầu năm, bạn hăng hái gấp rưỡi bình thường, nhưng sự hăng hái đó giảm dần, cứ khoảng 10 ngày lại vơi đi một nửa. Thỉnh thoảng có ngày tệ, ốm, bận hay mệt, sức tự giác chỉ còn chút ít."),
(1, "Luật ba: việc gì làm lặp lại nhiều lần sẽ thành thói quen, và càng quen thì càng ít tốn sức. Nhưng bỏ một ngày thì độ quen giảm đi một chút."),
(1, "Luật bốn: mỗi ngày bạn làm những việc dễ trước, cho đến khi hết sức. Việc nào bị bỏ nhiều ngày liền thì càng dễ bị bỏ hẳn. Bỏ 1 ngày, có 6% khả năng bạn bỏ luôn. Bỏ 3 ngày liền, khả năng đó là 18% mỗi ngày."),
(1, "Và mỗi lần bỏ hẳn một mục tiêu, bạn hơi nản, sự nản đó lan sang tất cả các mục tiêu còn lại."),
# 2 tuần đầu
(2, "Ngày 1 tháng 1. Bạn hăng hái nhất cả năm. Và bạn làm được 7 trong 10 việc: đọc sách, học tiếng Anh, bỏ trà sữa, để dành tiền, ngủ trước 11 giờ, uống đủ nước, viết nhật ký."),
(2, "Ba việc còn lại, tập thể dục, dậy lúc 6 giờ và bớt lướt điện thoại, bạn để mai làm. Ngay ngày hăng hái nhất năm, bạn đã không đủ sức cho cả 10."),
(2, "Ngày 2, bạn bỏ trà sữa được đúng một ngày, rồi bỏ luôn mục tiêu đó. Ngày 3, mục tiêu tập thể dục bị gạch, khi bạn còn chưa tập buổi nào."),
(2, "Mỗi lần gạch một mục tiêu, bạn nản thêm một chút, và các việc còn lại càng khó giữ. Ngày 5, bạn bỏ cùng lúc hai mục tiêu: bớt lướt điện thoại và ngủ trước 11 giờ."),
(2, "Ngày 10, dậy lúc 6 giờ cũng đi theo, sau đúng một buổi sáng dậy sớm. Mới 10 ngày, danh sách 10 mục tiêu chỉ còn 5."),
(2, "Và để ý thứ tự: những mục tiêu ra đi đầu tiên chính là những mục tiêu khó nhất, những thứ bạn muốn thay đổi nhất."),
# 3 tháng 1 - 3
(3, "Đến cuối tháng 1, sự hăng hái năm mới đã hết hẳn, thậm chí còn thấp hơn mức bình thường, vì bạn đã gạch đi 5 mục tiêu."),
(3, "Ngày 1 tháng 2, bạn có thêm một chút động lực, cảm giác được bắt đầu lại. Nhưng chỉ một chút."),
(3, "Rồi tin tốt đến. Ngày 9 tháng 2, ngày thứ 40, để dành tiền và uống đủ nước trở thành thói quen. Bạn làm chúng mà gần như không cần cố."),
(3, "Ngày 19 tháng 2, đọc sách thành thói quen. Ngày 26 tháng 2, viết nhật ký. Và ngày 12 tháng 3, ngày thứ 71, học tiếng Anh cũng thành thói quen."),
(3, "Từ đó, suốt gần 200 ngày, bạn giữ đều 5 mục tiêu. Gần như ngày nào cũng làm đủ 5 việc: đọc sách, học tiếng Anh, để dành, uống nước, viết nhật ký. Mọi chuyện có vẻ ổn rồi."),
# 4 hai người hàng xóm
(4, "Trong lúc đó, tôi theo dõi thêm hai người hàng xóm. Anh Khoa chỉ đặt đúng 1 mục tiêu: tập thể dục. Chị Mai đặt 3: tập thể dục, đọc sách và để dành tiền."),
(4, "Anh Khoa có cùng luật chơi với bạn, cùng những ngày tệ. Nhưng vì chỉ có một việc, gần như ngày nào anh cũng đủ sức. Ngày 12 tháng 2, tập thể dục thành thói quen của anh."),
(4, "Chị Mai thì vất vả hơn. Tập thể dục là việc khó nhất của chị, nên chị làm sau cùng. Nhưng ba việc vẫn vừa sức, và ngày 17 tháng 2, tập thể dục cũng thành thói quen của chị."),
# 5 cú lật
(5, "Quay lại với bạn. Ngày 27 tháng 9, rồi ngày 28 tháng 9, bạn có hai ngày tệ liên tiếp. Hai ngày không viết nhật ký."),
(5, "Ngày 28 tháng 9, mục tiêu viết nhật ký bị gạch. Sau 256 lần viết."),
(5, "Ba tuần sau, ngày 19 tháng 10, ngày thứ 292, lại một ngày tệ. Hôm đó bạn bỏ học tiếng Anh một buổi. Chỉ một buổi. Và lần này, bạn bỏ luôn."),
(5, "258 buổi học tiếng Anh, thành thói quen từ tháng 3, kết thúc vì một ngày tệ. Một thói quen đã quen tay vẫn có thể mất, chỉ là khó mất hơn."),
# 6 cuối năm
(6, "Ngày 31 tháng 12. Bạn còn giữ được 3 mục tiêu: đọc sách, để dành 50 nghìn, và uống đủ nước. Cả ba đều nằm trong số những việc dễ nhất danh sách."),
(6, "Tập thể dục: 0 buổi. Bớt lướt điện thoại: 0 ngày. Dậy lúc 6 giờ: 1 buổi. Ngủ trước 11 giờ: 2 tối. Bỏ trà sữa: 1 ngày."),
(6, "Còn anh Khoa, người chỉ đặt 1 mục tiêu, tập thể dục 364 buổi trong 365 ngày. Chị Mai, 3 mục tiêu, giữ đủ cả 3, tập 344 buổi."),
(6, "Bạn làm nhiều việc hơn họ, tổng cộng hơn 1.600 lượt trong năm. Nhưng thứ bạn muốn thay đổi nhất thì không thay đổi chút nào."),
# 7 60 lần
(7, "Có thể bạn chỉ xui. Nên tôi chạy lại 60 lần, mỗi lần một năm mới, những ngày tệ khác, nhưng vẫn cùng 10 mục tiêu và cùng bốn luật chơi."),
(7, "Kết quả: không lần nào bạn giữ được quá 4 mục tiêu. Trung vị là 3. Và trung vị, đến ngày thứ 10 bạn đã bỏ một nửa danh sách."),
(7, "Tập thể dục: 0 trên 60 lần giữ được đến cuối năm. 54 trên 60 lần, cả năm bạn không tập buổi nào. Dậy lúc 6 giờ, ngủ trước 11 giờ, bớt lướt điện thoại: cũng 0 trên 60."),
(7, "Ngược lại, để dành 50 nghìn giữ được 60 trên 60 lần, uống đủ nước 55 lần, đọc sách 45 lần. Danh sách 10 mục tiêu luôn tự lọc lại, chỉ còn những việc dễ nhất."),
# 8 cả thị trấn
(8, "Còn cả thị trấn thì sao? Tôi chạy 60 thị trấn, tức 6.000 người cho mỗi mức."),
(8, "Người đặt 1 mục tiêu: 96% giữ được đến cuối năm. Đặt 2 mục tiêu: 61% giữ được cả hai. Đặt 3: chỉ khoảng 1 trên 5 người giữ được cả ba, như chị Mai."),
(8, "Đặt 5 mục tiêu: chỉ khoảng 2 người trên 1.000 giữ đủ. Từ 6 mục tiêu trở lên: không ai trong 6.000 người giữ được hết."),
(8, "Và đây là cú lật: người đặt 10 mục tiêu, trung bình giữ được khoảng 3,2. Người đặt 3 mục tiêu giữ được khoảng 2. Đặt thêm 7 mục tiêu, bạn chỉ giữ thêm được khoảng 1, và đó thường là việc dễ."),
# 9 nếu như
(9, "Vậy nếu bạn muốn tập thể dục thì sao? Khi tập thể dục là mục tiêu duy nhất, bạn giữ được 49 trên 60 lần. Thêm học tiếng Anh vào, chỉ còn 16 trên 60. Thêm dậy sớm nữa, còn 5 trên 60."),
(9, "Nếu vẫn giữ 10 mục tiêu, nhưng mỗi tháng chỉ bắt đầu thêm 1 cái, tập thể dục từ tháng 1, đọc sách từ tháng 2, và cứ thế? Trung vị bạn giữ được 4 đến 5 mục tiêu thay vì 3, và học tiếng Anh sống sót 26 trên 60 lần thay vì 4."),
(9, "Nhưng tập thể dục vẫn chỉ sống sót 3 trên 60 lần, vì khi những việc khác đến, nó vẫn là việc khó nhất và luôn bị để sau cùng."),
# 10 kết
(10, "Tóm lại, thí nghiệm hôm nay cho thấy ba điều. Một: nhiều mục tiêu không có nghĩa là thay đổi nhiều. Hai: khi sức có hạn, những việc khó nhất luôn bị bỏ trước. Ba: việc quan trọng nhất cần được đứng một mình, ít nhất là cho đến khi nó thành thói quen."),
(10, "Đây là mô phỏng giả định trên máy tính với luật chơi đơn giản và các con số do tôi đặt ra, không phải số liệu khảo sát thật về con người. Tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."),
(10, "Ngoài đời, có thể bạn mạnh mẽ hơn mô hình này. Nhưng nếu năm ngoái bạn cũng từng gạch dần danh sách của mình, có lẽ vấn đề không nằm ở bạn, mà ở độ dài của danh sách."),
(10, "Còn bạn, năm nay bạn đặt mấy mục tiêu, và mục tiêu quan trọng nhất là gì? Bình luận cho tôi biết nhé."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)
REP = {"1.000": "một nghìn", "1.600": "một nghìn sáu trăm", "6.000": "sáu nghìn", "3,2": "ba phẩy hai"}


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
