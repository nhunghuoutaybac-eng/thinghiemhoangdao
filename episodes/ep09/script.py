"""Thí nghiệm 09: Sẽ ra sao nếu bạn tốt với tất cả mọi người? (seed 17)
Mọi số liệu lấy từ run.json, batch.json, stats.json (kind.py). Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Người ta hay nói: sống tốt quá thì thiệt. Ai cũng giúp thì sẽ bị lợi dụng. Tôi quyết định thử điều đó trên máy tính."),
(0, "Kết quả: tốt với tất cả mọi người, đến ngày 123 bạn đứng hạng 99 trên 101 người, gần nghèo nhất thị trấn. Còn người ích kỷ nhất thì giàu nhất."),
(0, "Nhưng đến cuối năm, bạn đứng hạng 4. Còn người ích kỷ kia tụt xuống hạng 64. Chuyện gì đã xảy ra?"),
# 1 luật chơi
(1, "Chào mừng đến với Thí Nghiệm Hoang Đảo, nơi tôi đưa những câu hỏi nếu như vào máy tính để xem chuyện gì thật sự xảy ra. Hôm nay, hòn đảo của chúng ta là một thị trấn nhỏ 100 người. Và người thứ 101, như mọi lần, là bạn."),
(1, "Luật chơi rất đơn giản. Mỗi ngày, mỗi người gặp ngẫu nhiên 3 người khác. Mỗi lần gặp, mỗi bên tự chọn: giúp, hoặc không giúp."),
(1, "Giúp người khác thì bạn mất 1 đồng xu, công sức và thời gian của bạn. Nhưng người được giúp nhận 3 đồng. Vì một việc nhỏ với bạn có thể là việc lớn với người khác."),
(1, "Trong thị trấn có ba kiểu người. 30 người tốt bụng: gặp ai cũng giúp. 30 người ích kỷ: không bao giờ giúp ai, chỉ nhận."),
(1, "Và 40 người sòng phẳng: lần đầu gặp thì giúp. Nhưng nếu lần trước bạn không giúp họ, lần này họ cũng không giúp bạn."),
(1, "Thêm hai điều nữa. Một: 5% số lần, một người định giúp nhưng lại quên, hoặc quá bận. Người kia không biết lý do, chỉ nhớ là mình bị từ chối."),
(1, "Hai: cuối mỗi tháng, mỗi người nhìn sang một người khác. Nếu người đó kiếm được nhiều hơn mình, họ có thể bắt chước luôn cách sống của người đó."),
(1, "Còn bạn chọn một con đường và không bao giờ đổi: tốt với tất cả mọi người, kể cả những người không bao giờ giúp lại bạn."),
(1, "Ai cũng bắt đầu với 100 đồng xu. Tôi sẽ theo dõi bạn, và ba người khác: Tuấn, một người ích kỷ. Mai, một người tốt bụng. Và Hòa, cũng tốt bụng như bạn."),
# 2 tháng đầu
(2, "Ngày đầu tiên, bạn giúp 2 người và được 2 người giúp lại. 104 đồng, hạng 44. Một khởi đầu bình thường."),
(2, "Nhưng ngay từ ngày đầu tiên, người giàu nhất thị trấn đã là một người ích kỷ, và suốt ba tháng sau đó vẫn vậy. Ngày 10, trung bình người ích kỷ có 155 đồng, người tốt bụng chỉ có 131 đồng."),
(2, "Lý do rất dễ hiểu. Người ích kỷ nhận giúp đỡ từ người tốt bụng, nhận cả từ người sòng phẳng trong lần gặp đầu tiên, mà chẳng bao giờ mất đồng nào."),
(2, "Ngày 30, sau đúng một tháng, bạn có 201 đồng, hạng 56. Tuấn, người ích kỷ, có 253 đồng, hạng 8."),
(2, "Trong tháng đầu tiên, trung bình mỗi người ích kỷ kiếm được 146 đồng. Người sòng phẳng kiếm 100 đồng. Còn người tốt bụng chỉ kiếm 91 đồng."),
# 3 làn sóng ích kỷ
(3, "Và rồi đến ngày cuối tháng, ngày mọi người nhìn sang nhau. 15 người đổi cách sống. Số người tốt bụng giảm từ 30 xuống 19. Số người ích kỷ tăng từ 30 lên 42."),
(3, "Mai là một trong số đó. Mai thấy người ích kỷ kiếm nhiều hơn mình, nên từ ngày 31, Mai không giúp ai nữa."),
(3, "Ngày 61, số người ích kỷ lên tới 45, nhiều nhất trong cả năm. Gần một nửa thị trấn giờ chỉ nhận mà không cho."),
(3, "Và với bạn, đây là thời gian khó nhất. Bạn vẫn giúp mọi người như cũ, nhưng gần một nửa số người bạn gặp không bao giờ giúp lại. Cả tháng thứ ba, bạn chỉ kiếm được 24 đồng."),
(3, "Ngày 90, Tuấn trở thành người giàu nhất thị trấn, 421 đồng. Còn bạn có 301 đồng, hạng 93. Mai, người vừa chuyển sang ích kỷ, đã leo lên hạng 15."),
(3, "Ngày 123, bạn tụt xuống hạng 99 trên 101 người. Chỉ còn hai người nghèo hơn bạn. Nếu dừng câu chuyện ở đây, câu nói kia đã đúng: sống tốt quá thì thiệt."),
# 4 bước ngoặt
(4, "Nhưng có một chuyện đang xảy ra mà Tuấn không để ý. Người ích kỷ sống nhờ người tốt bụng. Và người tốt bụng thì ngày càng ít đi."),
(4, "Còn người sòng phẳng có trí nhớ. Gặp người ích kỷ lần đầu, họ giúp. Nhưng từ lần thứ hai, họ không giúp nữa. Và người sòng phẳng thì giúp đỡ lẫn nhau."),
(4, "Ngày 97, lần đầu tiên sau ba tháng, người giàu nhất thị trấn không còn là người ích kỷ nữa, mà là một người sòng phẳng."),
(4, "Trong tháng thứ tư, trung bình mỗi người ích kỷ chỉ kiếm được 43 đồng. Người tốt bụng kiếm 55 đồng. Người sòng phẳng kiếm 79 đồng. Lần đầu tiên, sống ích kỷ không còn lời nữa."),
(4, "Và giờ mọi người nhìn sang nhau theo chiều ngược lại. Số người ích kỷ giảm dần: 43 người, rồi 38, rồi 35, rồi 29. Đến ngày 211, chỉ còn 14 người."),
(4, "Mai đổi khá sớm. Ngày 91, chỉ hai tháng sau khi trở thành người ích kỷ, Mai nhận ra mình kiếm ít hơn những người sòng phẳng xung quanh, nên Mai bỏ cách sống ích kỷ và trở thành người sòng phẳng."),
# 5 bạn leo lên
(5, "Còn bạn thì sao? Bạn không đổi gì cả. Bạn vẫn giúp mọi người, ngày này qua ngày khác, như từ ngày đầu tiên. Nhưng thị trấn quanh bạn đã đổi. Giờ phần lớn người bạn gặp đều giúp lại bạn."),
(5, "Ngày 204, bạn vượt qua Tuấn. Ngày 213, bạn lọt vào nửa trên của thị trấn. Ngày 289, bạn vào top 10."),
(5, "Nhưng điều bất ngờ nhất là bạn còn vượt qua cả những người sòng phẳng. Tại sao?"),
(5, "Hãy nhớ luật 5%: đôi khi người ta quên giúp vì bận. Khi hai người sòng phẳng gặp nhau mà một người lỡ quên, người kia sẽ không giúp lại vào lần gặp sau. Rồi người đầu tiên lại không giúp người kia. Một lần quên biến thành một chuỗi từ chối nhau."),
(5, "Còn bạn không bao giờ để bụng. Ai quên giúp bạn một lần, lần sau bạn vẫn giúp. Và người sòng phẳng thấy bạn giúp mình, nên họ lại giúp bạn."),
(5, "Trong tháng cuối cùng, trung bình người tốt bụng kiếm được 121 đồng, người sòng phẳng 88 đồng, người ích kỷ chỉ 84 đồng. Riêng bạn kiếm 143 đồng."),
# 6 cuối năm
(6, "Ngày 365, bạn có 1.291 đồng, hạng 4 trên 101 người. Người giàu nhất thị trấn là Hòa, 1.313 đồng. Hòa là người tốt bụng từ ngày đầu tiên và chưa bao giờ đổi."),
(6, "Ngày 90, Hòa đứng hạng 94, còn nghèo hơn cả bạn. Ngày 180, hạng 53. Ngày 270, hạng 20. Ngày 300, hạng 4. Và cuối năm, Hòa đứng đầu cả thị trấn."),
(6, "Còn Tuấn, người giàu nhất ngày 90, cuối năm chỉ có 881 đồng, hạng 64, thấp hơn mức trung bình của thị trấn. Ngày 271, chính Tuấn cũng bỏ cách sống ích kỷ để chuyển sang tốt bụng, rồi sang sòng phẳng, rồi lại quay về tốt bụng."),
(6, "Mai cuối năm có 910 đồng, hạng 63. Cú chuyển sang ích kỷ giúp Mai lên hạng 15 trong vài tháng, nhưng không giữ được lâu."),
(6, "Cả năm, bạn giúp người khác 1.035 lần và được giúp 742 lần. Bạn bị từ chối 343 lần, trong đó 277 lần là bởi người ích kỷ. Bạn bị lợi dụng rất nhiều, nhưng bạn vẫn đứng hạng 4."),
# 7 60 lần
(7, "Nhưng có thể bạn chỉ may mắn. Vậy nên tôi chạy lại thí nghiệm 60 lần, mỗi lần một thị trấn mới, những người hàng xóm mới."),
(7, "Ở 55 trên 60 lần, sống tốt với tất cả mọi người khiến bạn có lúc rơi vào nhóm 10 người nghèo nhất. 25 lần, bạn từng là người nghèo nhất thị trấn."),
(7, "Nhưng đến cuối năm, 56 trên 60 lần bạn ở nửa trên của thị trấn. Trung vị là khoảng hạng 22. Có điều, bạn chưa lần nào đứng nhất."),
(7, "Rồi tôi thử cho bạn sống ích kỷ, giữ nguyên mọi thứ còn lại. Tháng đầu tiên, trung vị bạn đứng hạng 14, 25 lần lọt top 10. Nghe rất hấp dẫn."),
(7, "Nhưng cuối năm, trung vị bạn rơi xuống hạng 74. 59 trên 60 lần, bạn ở nửa dưới thị trấn. Và 53 trên 60 lần, bạn ích kỷ kiếm được ít hơn chính bạn tốt bụng."),
(7, "Còn nếu bạn sống sòng phẳng? Giữa năm, trung vị bạn đứng khoảng hạng 18, tốt hơn nhiều so với hạng 89 của bạn tốt bụng. Nhưng cuối năm chỉ còn khoảng hạng 28, còn bạn tốt bụng khoảng hạng 22. Cùng một thị trấn, 39 trên 60 lần bạn tốt bụng xếp trên bạn sòng phẳng."),
# 8 kết
(8, "Tóm lại, thí nghiệm hôm nay cho thấy ba điều. Một: sống tốt với tất cả mọi người thật sự có thiệt, nhất là lúc đầu, khi xung quanh có nhiều người chỉ biết nhận. Hai: người ích kỷ thắng nhanh, nhưng họ sống nhờ người tốt. Khi người tốt ít đi, chính họ thiệt nhất. Ba: về lâu dài, người không để bụng những lần bị quên lại là người được giúp nhiều nhất."),
(8, "Đây là mô phỏng giả định trên máy tính với luật chơi đơn giản, giọng đọc và hình minh họa có dùng AI. Con người thật phức tạp hơn nhiều, và lòng tốt không chỉ đo bằng đồng xu."),
(8, "Nhưng bài học thì khá rõ: Hòa không có gì đặc biệt hơn bạn. Hòa chỉ không đổi cách sống trong những tháng tệ nhất, khi ai cũng thấy sống ích kỷ có lời hơn."),
(8, "Còn bạn, ngoài đời bạn là người tốt bụng, sòng phẳng hay ích kỷ? Bình luận cho tôi biết, và gợi ý câu hỏi sẽ ra sao nếu cho thí nghiệm tiếp theo nhé."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)

REP = {"1.291": "một nghìn hai trăm chín mươi mốt", "1.313": "một nghìn ba trăm mười ba", "1.035": "một nghìn không trăm ba mươi lăm"}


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
