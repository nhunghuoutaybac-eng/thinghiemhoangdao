"""Tập mẫu định dạng mới (seed 1): Sẽ ra sao nếu bạn là 1 trong 100 người cuối cùng trên Trái Đất?
Mọi số liệu lấy từ run.json, you.json, you_batch.json (sim/sim.py + episodes/ep06/you.py). Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Một buổi sáng, bạn thức dậy và cả Trái Đất chỉ còn đúng 100 người. Tất cả đều ở trên cùng một hòn đảo, và bạn là một trong số đó."),
(0, "Bạn chỉ có một đứa con. Bạn mất năm 48 tuổi. Có lúc, cả dòng máu của bạn chỉ còn trong đúng một con người."),
(0, "Vậy mà 311 năm sau, tất cả 2.279 người trên đảo đều là con cháu của bạn. Không sót một ai. Chuyện đó xảy ra như thế nào?"),
# 1 luật chơi
(1, "Đây không phải chuyện tôi tự bịa ra. Tôi mô phỏng toàn bộ hòn đảo trên máy tính, từng người một, từng năm một, suốt 1.000 năm. Mọi con số bạn sắp nghe đều do mô phỏng tạo ra."),
(1, "100 người chia làm hai trại. 50 người ở trại phía tây, trong đó có bạn. 50 người còn lại ở trại phía đông, bên kia khu rừng."),
(1, "Ai cũng là người hiện đại: biết đọc, biết viết, hiểu biết rộng, nhưng chưa ai từng săn bắt, đánh cá hay làm ruộng thật sự."),
(1, "Mỗi người cần một suất ăn mỗi năm. Thiếu ăn thì dễ ốm, dễ chết và ít sinh con. Bão, hạn hán và dịch bệnh đến ngẫu nhiên, không ai báo trước."),
(1, "Còn bạn: năm đầu tiên, bạn 22 tuổi. Và câu hỏi của video này rất đơn giản: sau 1.000 năm, trên hòn đảo này còn lại gì của bạn?"),
# 2 những năm đầu
(2, "Ngay năm thứ nhất, bạn tìm được người bạn đời, hơn bạn 11 tuổi. Cũng năm đó, cả hai trại cùng đón em bé đầu tiên."),
(2, "Năm thứ 5, con của bạn chào đời. Một bé gái. Tôi gọi bé là Mầm. Bạn chưa biết, nhưng đây sẽ là đứa con duy nhất của bạn."),
(2, "Những năm đầu rất khó khăn. Năm 9, bão lớn cuốn mất lương thực dự trữ. Năm 15, lại bão. Năm 17, hạn hán. Năm 19, lại một cơn bão nữa."),
(2, "Phải đến năm 10, cả hai trại mới biết đan lưới và làm bẫy cá. Năm 19, trại của bạn mới biết phơi khô và xông khói thực phẩm. Hãy nghĩ mà xem: toàn những người biết dùng máy tính, vậy mà mất 10 năm mới đan được một tấm lưới."),
(2, "Nếu là bạn, bạn sẽ làm gì trước tiên: dựng nhà, tìm nước, hay đi tìm thức ăn? Hãy giữ câu trả lời đó, cuối video tôi sẽ hỏi lại."),
# 3 năm 26
(3, "Năm 20, người bạn đời của bạn qua đời, ở tuổi 53. Năm 26, đến lượt bạn. Bạn ra đi ở tuổi 48."),
(3, "Và đây là khoảnh khắc mong manh nhất của câu chuyện. Cuối năm 26, trên cả hòn đảo 122 người, chỉ còn đúng một người mang dòng máu của bạn: Mầm, 21 tuổi."),
(3, "Nếu Mầm gặp tai nạn, ốm chết hay không có con, thì mọi dấu vết của bạn trên Trái Đất sẽ biến mất. Vĩnh viễn."),
(3, "Trớ trêu thay, cũng năm 26, người hai trại lần đầu chạm mặt nhau trong rừng giữa đảo."),
(3, "Lúc này, mọi chuyện chỉ còn phụ thuộc vào Mầm: cô ấy có sống sót qua những năm đói sắp tới, và có kịp sinh con hay không."),
# 4 nạn đói, xung đột
(4, "Rồi năm 30, hạn hán. Trại phía đông gặp nạn đói đầu tiên, lương thực chỉ đủ 73%."),
(4, "Đói dẫn tới tranh giành. Từ năm 32 đến năm 45, hai trại xung đột vì lương thực 6 lần. Năm 39, đến lượt trại phía tây đói, chỉ đủ 74%."),
(4, "Trại phía đông kiệt sức nhanh hơn. Năm thứ 5 họ có 70 người. Đến năm 40, chỉ còn 33."),
(4, "Đến năm 60, trại phía đông chỉ còn 29 người, trong khi trại của bạn có 65 người. Hai trại xuất phát gần như bằng nhau: 54 và 55 người sau năm đầu tiên."),
(4, "Giữa những năm đó, Mầm lần lượt sinh 6 người con. Nhưng 3 bé mất khi còn nhỏ, lúc 12 tuổi, 5 tuổi và 2 tuổi."),
(4, "Ba người con còn lại lớn lên. Một cô con gái sống tới 66 tuổi. Một cô con gái khác mất năm 36 tuổi. Cậu con trai út mất năm 26 tuổi."),
(4, "Năm 44, cả đảo chỉ còn 81 người, và 4 người trong số đó mang dòng máu của bạn. Dòng máu ấy vẫn đang treo trên sợi chỉ."),
# 5 Mầm
(5, "Năm 61, Mầm qua đời ở tuổi 56. Cả đời, Mầm có 10 đứa cháu. Lúc bà mất, 5 người trên đảo mang dòng máu của bạn."),
(5, "Năm 58, trại phía tây làm được đồ gốm. Năm 91, họ trồng được khoai môn và kê. Năm 101, trại phía đông học theo."),
(5, "Năm 104, người cuối cùng trong 100 người ban đầu qua đời. Từ giờ, không còn ai trên đảo từng nhìn thấy thế giới hiện đại. Lúc đó, đảo có 200 người, và 29 người là con cháu của bạn."),
# 6 lan ra
(6, "Năm 108, đám cưới đầu tiên giữa người gốc trại tây và người gốc trại đông diễn ra. Từ đây, dòng máu của hai trại bắt đầu hòa vào nhau."),
(6, "Năm 139, hai trại hợp nhất thành một cộng đồng. Đảo có 463 người, và 141 người là con cháu của bạn. Gần một phần ba."),
(6, "Năm 146, đảo mới có lại chữ viết, khắc trên gỗ. 100 người biết chữ đổ bộ lên đảo, vậy mà phải gần một thế kỷ rưỡi, chữ viết mới quay trở lại."),
(6, "Năm 166, đảo vượt 1.000 người, 471 người là con cháu của bạn. Năm 189, đảo vượt 2.000 người, và đã có 1.355 người mang dòng máu của bạn."),
(6, "Năm 200, dân số đạt đỉnh 2.614 người. Trong số đó, 1.976 người là con cháu của bạn. Ba phần tư hòn đảo."),
(6, "Trong lúc đó, hòn đảo cũng thay đổi rất nhanh. Năm 161, họ làm thủy lợi và ruộng bậc thang. Năm 172, có lịch mùa vụ. Năm 187, có lò nung gạch. Năm 194, họ bắt đầu trồng lại rừng có kế hoạch."),
# 7 năm 206 - 311
(7, "Nhưng đông người cũng nhiều tranh chấp. Năm 204, rừng bị khai thác chỉ còn chưa tới 15%. Năm 206, cả đảo chỉ đủ 43% lương thực."),
(7, "Cũng năm 206, nội chiến đầu tiên nổ ra giữa các dòng họ vì tranh ruộng đất. 120 người thiệt mạng. Rất có thể, cả hai phe đều là con cháu của bạn."),
(7, "Năm 208, đảo có trường học đầu tiên. Năm 232, họ đóng được thuyền buồm. Năm 258, đoàn thuyền đầu tiên chở 54 người rời đảo đi tìm vùng đất mới."),
(7, "Và rồi năm 311, con số cuối cùng chạm mốc. Đảo có 2.279 người, và cả 2.279 người đều là con cháu của bạn."),
(7, "Nhưng đây mới là chỗ thú vị nhất. Nếu cộng hết lại, bạn chỉ đóng góp chưa tới 1% dòng máu của mỗi người. Ai cũng có một chút của bạn, nhưng chỉ một chút thôi."),
(7, "Lý do rất đơn giản: mỗi người có 2 cha mẹ, 4 ông bà, 8 cụ. Lùi mười mấy đời, mỗi người có hàng nghìn tổ tiên, trên một hòn đảo chỉ có vài nghìn người. Các nhà nghiên cứu phả hệ cũng tìm ra điều tương tự ở loài người thật."),
(7, "Từ năm 311 đến năm 1.000, đảo hứng thêm nhiều cơn bão, hạn hán và 4 cuộc nội chiến nữa. Năm 1.000, đảo còn 2.287 người, và tất cả vẫn là con cháu của bạn."),
# 8 60 lần
(8, "Nhưng đó chỉ là một lần chạy. Có thể bạn đã gặp may? Tôi chạy lại hòn đảo này 60 lần, mỗi lần bạn vẫn là người 22 tuổi ở trại phía tây."),
(8, "Tin tốt trước: trong cả 60 lần, loài người không tuyệt chủng. Năm 1.000, đảo thường có khoảng 2.270 người."),
(8, "Tin xấu: ở 10 lần, bạn không có đứa con nào. Ở 11 lần khác, bạn có con, nhưng dòng máu của bạn tắt dần rồi biến mất hoàn toàn."),
(8, "Có một lần, bạn sống tới 73 tuổi và có 4 người con. Nhưng các con và đứa cháu duy nhất đều không sống sót. Năm 49 bạn qua đời, và từ đó không còn ai trên đảo mang dòng máu của bạn."),
(8, "Còn 39 lần còn lại, năm 1.000, tất cả mọi người trên đảo đều là con cháu của bạn. Trung vị là đến năm 279, không còn ai không mang dòng máu của bạn."),
(8, "Và đây là điều kỳ lạ nhất: trong 60 lần, không có lần nào nằm ở giữa. Hoặc là tất cả mọi người, hoặc là không một ai."),
(8, "Và số con không quyết định tất cả. Có lần bạn có 4 người con mà dòng máu vẫn tắt, như tôi vừa kể. Có lần, như câu chuyện đầu video, bạn chỉ có một con mà con cháu phủ kín cả hòn đảo. Điều quyết định là dòng máu ấy có vượt qua được vài chục năm đầu mong manh hay không."),
(8, "Đây là mô phỏng giả định trên máy tính, giọng đọc và hình minh họa có dùng AI. Nhưng nó cho thấy một điều: mỗi người chúng ta hôm nay đều là kết quả của hàng nghìn tổ tiên đã vượt qua được sợi chỉ mong manh ấy."),
(8, "Còn bạn, nếu là 1 trong 100 người cuối cùng, bạn sẽ làm gì đầu tiên để sống sót? Bình luận cho tôi biết, và gợi ý câu hỏi sẽ ra sao nếu cho tập sau nhé."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)


def speak(t):
    rep = {"2.279": "hai nghìn hai trăm bảy mươi chín", "2.287": "hai nghìn hai trăm tám mươi bảy", "2.614": "hai nghìn sáu trăm mười bốn",
           "2.270": "hai nghìn hai trăm bảy mươi", "1.976": "một nghìn chín trăm bảy mươi sáu", "1.355": "một nghìn ba trăm năm mươi lăm",
           "1.000": "một nghìn", "2.000": "hai nghìn"}
    for a, b in rep.items():
        t = t.replace(a, b)
    t = re.sub(r"(\d+)%", r"\1 phần trăm", t)
    assert not re.search(r"\d[.,]\d", t), t
    return t


spoken = [speak(t) for _, t in L]
json.dump(spoken, open("spoken.json", "w"), ensure_ascii=False, indent=0)
open("narration.txt", "w").write("\n".join(t for _, t in L))
print(len(L), "câu", sum(len(t.split()) for t in spoken), "tiếng", sum(len(t) for t in spoken), "ký tự")
