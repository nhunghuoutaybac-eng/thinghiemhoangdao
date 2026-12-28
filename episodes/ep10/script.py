"""Thí nghiệm 10: Sẽ ra sao nếu bạn may mắn hơn mọi người 1%? (seed 41)
Mọi số liệu lấy từ run.json, batch.json, stats.json (luck.py). Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Nếu ông trời cho bạn may mắn hơn mọi người chỉ một chút thôi, một phần trăm, thì sau một năm bạn sẽ giàu đến mức nào? Tôi đã thử điều đó trên máy tính."),
(0, "Kết quả: bạn thắng 183 ván và chỉ thua 180 ván. Bạn thắng nhiều hơn thua. Vậy mà 100 đồng xu ban đầu của bạn chỉ còn lại 26 đồng."),
(0, "Và bạn không phải người duy nhất. Cuối năm, 73 trên 101 người trong thị trấn nghèo hơn lúc bắt đầu, dù trò chơi hoàn toàn công bằng. Chuyện gì đã xảy ra?"),
# 1 luật chơi
(1, "Chào mừng đến với Thí Nghiệm Hoang Đảo, nơi tôi đưa những câu hỏi nếu như vào máy tính để xem chuyện gì thật sự xảy ra. Hôm nay, hòn đảo của chúng ta là một thị trấn 100 người. Và người thứ 101, như mọi lần, là bạn."),
(1, "Ai cũng bắt đầu giống hệt nhau: 100 đồng xu. Không ai giàu hơn ai, không ai giỏi hơn ai."),
(1, "Mỗi ngày, mọi người được ghép đôi ngẫu nhiên. Mỗi cặp chơi một ván tung đồng xu. Ai thắng thì lấy tiền cược của người kia."),
(1, "Tiền cược mỗi ván là 10% số xu của người nghèo hơn trong cặp. Nếu bạn có 100 đồng và gặp người có 300 đồng, ván đó cược 10 đồng."),
(1, "Với mọi người, cơ hội thắng là đúng 50%, như tung một đồng xu bình thường. Riêng bạn được ưu ái: bạn thắng 51%. Bạn may mắn hơn mọi người đúng một phần trăm."),
(1, "Nghĩa là cứ 100 ván, trung bình người khác thắng 50 ván, còn bạn thắng 51 ván. Không ai biết điều đó, kể cả chính bạn. Câu hỏi là: chỉ chừng ấy thôi, có đủ để bạn trở thành người giàu nhất thị trấn không?"),
(1, "Thị trấn có 101 người, nên mỗi ngày có một người phải ngồi ngoài. Cả năm, bạn chơi 363 ván. Tôi sẽ theo dõi bạn và ba người hàng xóm: Minh, Tùng và Lan. Cả ba đều chỉ có cơ hội 50%, kém may hơn bạn."),
# 2 khởi đầu
(2, "Ngày đầu tiên, bạn thua ván đầu tiên. 90 đồng, hạng 52. Ngày thứ hai, bạn lại thua. 81 đồng, hạng 79."),
(2, "Còn Minh thì thắng liền mấy ván đầu. Ngày thứ 7, Minh đã có 147 đồng, hạng 5 cả thị trấn. Minh trông như người may mắn nhất."),
(2, "Sau một tuần, bạn chỉ thắng 2 trên 7 ván. 73 đồng, hạng 88. May mắn hơn một phần trăm không có nghĩa là thắng mỗi ngày."),
(2, "Ngày 30, sau đúng một tháng, bạn thắng 13 ván và thua 17 ván. Bạn còn 61 đồng, hạng 78. Tùng thì đã có 214 đồng, hạng 3."),
(2, "Còn Minh, người may mắn của tuần đầu tiên, đã rơi xuống 67 đồng, hạng 76. Một tuần may mắn chẳng nói lên được điều gì."),
(2, "Người giàu nhất lúc này là Hải. Từ ngày 14, Hải đứng đầu thị trấn gần như suốt bốn tháng, tổng cộng 84 ngày, và đạt đỉnh 409 đồng vào ngày 118."),
# 3 bạn leo lên
(3, "Nhưng một phần trăm vẫn là một phần trăm. Tháng thứ tư, bạn thắng 16 trên 30 ván. Tháng thứ năm, bạn thắng 19 trên 30 ván."),
(3, "Ngày 120, bạn có 114 đồng, cao hơn mức ban đầu. Ngày 150, 146 đồng, hạng 26. Từng ngày một, bạn vượt qua những người hàng xóm kém may hơn mình."),
(3, "Và ngày 163, bạn có 203 đồng, gấp đôi lúc bắt đầu. Hạng 16 trên 101 người, đỉnh cao nhất của bạn trong cả năm. Có vẻ may mắn cuối cùng đã lên tiếng."),
(3, "Lúc đó, người giàu nhất thị trấn là Tùng, gần 400 đồng. Minh chỉ còn 6 đồng. Còn Lan, ngày 60 còn 98 đồng, ít hơn lúc đầu, giờ đứng hạng 29."),
# 4 sụp đổ
(4, "Rồi mọi thứ đổi chiều. Từ ngày 163 đến ngày 180, bạn chơi 17 ván và chỉ thắng 5 ván. Chỉ trong 17 ngày, 203 đồng còn 103 đồng."),
(4, "Không có gì thay đổi cả. Bạn vẫn có cơ hội thắng 51% mỗi ván, như từ ngày đầu tiên. Chỉ là một chuỗi thua, thứ mà ai tung đồng xu đủ lâu cũng sẽ gặp."),
(4, "Bạn gỡ lại được một chút. Ngày 240, bạn lại có 104 đồng. Nhưng ngày 270 còn 70 đồng. Ngày 300 còn 35 đồng."),
(4, "Ngày 365, bạn có 26 đồng, hạng 62. Cả năm, bạn thắng 183 ván, thua 180 ván. Bạn thắng nhiều hơn thua, và bạn vẫn mất gần ba phần tư số xu."),
# 5 vì sao
(5, "Làm sao có thể thắng nhiều hơn thua mà vẫn nghèo đi? Bí mật nằm ở luật cược 10%."),
(5, "Giả sử bạn có 100 đồng và gặp người giàu hơn. Bạn thắng, 100 thành 110. Ván sau bạn lại gặp người giàu hơn và thua. Lần này 10% là 11 đồng. Bạn còn 99."),
(5, "Thắng một ván, thua một ván, bạn không về lại chỗ cũ. Bạn mất 1 đồng. Mỗi lần thua lấy đi nhiều hơn mỗi lần thắng mang lại."),
(5, "Nếu bạn thắng 5 ván liền rồi thua 5 ván liền, mỗi ván 10% số xu của bạn, thì 100 đồng lên 161 đồng, rồi rơi xuống còn 95 đồng. Thắng bằng thua, nhưng bạn vẫn nghèo đi. Để có lời, bạn phải thắng nhiều hơn thua một khoảng khá xa."),
(5, "Và có một điều nữa: tiền cược tính theo người nghèo hơn. Khi bạn nghèo, mỗi ván bạn đặt cược 10% tất cả những gì bạn có. Nhưng ví dụ một người có 600 đồng gặp người chỉ còn 2 đồng, ván đó chỉ cược 2 hào. Người giàu có thua cũng chẳng sao."),
(5, "Người nghèo liều cả mười phần trăm gia tài mỗi ván. Người giàu chỉ liều một chút xíu. Trò chơi công bằng, nhưng rủi ro thì không chia đều."),
# 6 thị trấn cuối năm
(6, "Cuối năm, người giàu nhất thị trấn là Lan, 684 đồng. Lan chỉ có cơ hội 50%, kém may hơn bạn. Ngày 60 Lan còn ít hơn lúc đầu. Ngày 240 Lan lên hạng 2. Ngày 283 lần đầu lên hạng 1, rồi từ ngày 345 giữ hạng 1 đến hết năm."),
(6, "Hải, người đứng đầu suốt bốn tháng đầu năm, cuối năm còn 274 đồng, hạng 11. Vẫn hơn lúc đầu, nhưng đã có 10 người giàu hơn Hải."),
(6, "Tùng đứng đầu thị trấn tổng cộng 185 ngày, nhiều hơn bất kỳ ai. Ngày 344, Tùng có 655 đồng. Nhưng cuối năm Tùng tụt xuống hạng 2, 570 đồng."),
(6, "Còn Minh, người may mắn của tuần đầu tiên, cuối năm chỉ còn chưa tới 1 đồng. Hạng 101, nghèo nhất thị trấn."),
(6, "Tổng số xu trong thị trấn không bao giờ thay đổi: luôn là 10.100 đồng. Không ai làm ra thêm đồng nào. Tiền chỉ chuyển từ người này sang người khác."),
(6, "Nhưng ngày đầu tiên, 10 người giàu nhất giữ khoảng 11% số xu. Ngày 163, họ giữ 30%. Cuối năm, 45%. Chỉ có 28 người còn từ 100 đồng trở lên, và 5 người còn chưa tới 1 đồng."),
# 7 60 lần
(7, "Nhưng có thể đây chỉ là một lần chạy xui xẻo. Vậy nên tôi chạy lại thí nghiệm 60 lần, mỗi lần một thị trấn mới, những ván xu mới."),
(7, "Kết quả: 35 trên 60 lần, dù may mắn hơn mọi người, bạn kết thúc năm với ít hơn 100 đồng ban đầu. Trung vị bạn còn khoảng 65 đồng."),
(7, "15 trên 60 lần, giống hệt lần chạy vừa rồi: bạn thắng nhiều ván hơn thua, mà vẫn nghèo hơn lúc đầu."),
(7, "Bạn chỉ là người giàu nhất thị trấn 2 trên 60 lần, và lọt top 10 có 9 lần. Trung vị, bạn đứng khoảng hạng 41 trên 101 người."),
(7, "Và ở cả 60 thị trấn, chuyện giống nhau lặp lại: trung vị 69 trên 101 người kết thúc năm với ít hơn 100 đồng. 10 người giàu nhất giữ 43% số xu. 50 người nghèo nhất cộng lại giữ chưa tới 7%."),
# 8 nếu như
(8, "Vậy một phần trăm may mắn có giúp gì không? Có, một chút. Nếu bạn chỉ có cơ hội 50% như mọi người, trung vị bạn đứng hạng 57, và 46 trên 60 lần bạn nghèo hơn lúc đầu."),
(8, "Nhưng nếu bạn may mắn hơn hẳn, thắng 55%, mọi thứ khác đi. Trung vị bạn đứng hạng 7, chỉ 4 trên 60 lần nghèo hơn lúc đầu."),
(8, "Thắng 60%, bạn là người giàu nhất thị trấn 39 trên 60 lần. Một chút may mắn gần như không làm nên chuyện. Phải may mắn hơn rất nhiều mới thắng được luật cược."),
(8, "Còn nếu trò chơi kéo dài 10 năm thay vì 1 năm? Với 51% may mắn, trung vị bạn chỉ còn khoảng 16 đồng. 10 người giàu nhất giữ hơn 92% số xu của cả thị trấn. Và 78 trên 101 người còn chưa tới 10 đồng."),
# 9 kết
(9, "Tóm lại, thí nghiệm hôm nay cho thấy ba điều. Một: may mắn hơn một chút không đủ, vì khi thua bạn mất nhiều hơn khi thắng. Hai: người giàu nhất cuối năm không phải người may mắn nhất. Lan chỉ có cơ hội 50%, như bao người khác."),
(9, "Ba: dù ai cũng bắt đầu bằng nhau và trò chơi công bằng, tiền vẫn dồn về một nhóm nhỏ, vì mỗi ván, người nghèo phải liều một phần lớn hơn trong số những gì mình có."),
(9, "Đây là mô phỏng giả định trên máy tính với luật chơi đơn giản, không phải lời khuyên tài chính hay đầu tư. Giọng đọc và hình minh họa có dùng AI. Cuộc sống thật có làm việc, có tiết kiệm, có giúp đỡ nhau, không chỉ là tung đồng xu."),
(9, "Nhưng có một bài học khá rõ: đừng đặt cược quá nhiều thứ mình có vào một ván, kể cả khi bạn nghĩ mình đang gặp may."),
(9, "Còn bạn, bạn nghĩ thành công đến từ may mắn hay từ nỗ lực? Nếu được chọn, bạn muốn may mắn hơn mọi người 5%, hay bắt đầu với gấp đôi số xu? Bình luận cho tôi biết nhé."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)

REP = {"10.100": "mười nghìn một trăm"}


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
