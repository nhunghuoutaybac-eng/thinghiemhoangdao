"""Thí nghiệm 14: Sẽ ra sao nếu bạn BẤT TỬ? (seed 1). Mọi số liệu lấy từ run.json, stats.json, batch.json (immortal.py)."""
import json, re

L = [
# 0 mở đầu
(0, "Bạn thức dậy và phát hiện mình không còn già đi nữa. Không ốm đau, không chết. Bạn mãi mãi 25 tuổi. Tôi đã đưa bạn vào máy tính và cho bạn sống 500 năm."),
(0, "Năm thứ 67, bạn trở thành người giàu nhất thị trấn. 23 năm sau, bạn gần như nghèo nhất, đứng thứ 100 trên 101 người."),
(0, "Nhưng thứ bạn mất nhiều nhất không phải là tiền. Sau 500 năm, bạn đã tiễn 36 người bạn thân, và có 149 năm không còn một người bạn thân nào bên cạnh."),
# 1 luật chơi
(1, "Chào mừng đến với Thí Nghiệm Hoang Đảo, nơi tôi đưa những câu hỏi nếu như vào máy tính để xem chuyện gì thật sự xảy ra. Hôm nay, hòn đảo của chúng ta là một thị trấn tưởng tượng 100 người bình thường, và một người bất tử là bạn."),
(1, "Luật một: người bình thường đi làm từ 20 đến 65 tuổi. Tôi tính tiền bằng đồng vàng, một đồng vàng là tiền lương một năm của một người bình thường. Mỗi người để dành một phần, từ 5 đến 25%."),
(1, "Người bình thường già đi, và tuổi thọ trung bình khoảng 75. Khi một người qua đời, một người con ở lại thị trấn và nhận một nửa tài sản."),
(1, "Luật hai: tiền để dành được đem đi làm ăn. Trung bình mỗi năm lãi 4%, nhưng có năm lãi to, có năm lỗ nặng. Mỗi năm có 2% khả năng khủng hoảng, cả thị trấn mất một nửa tài sản."),
(1, "Và mỗi người, mỗi năm, có 1% khả năng gặp rủi ro riêng: cháy nhà, làm ăn đổ vỡ, mất trộm. Lần đó mất 80% tài sản."),
(1, "Luật ba: bạn giống hệt người bình thường, lương như nhau, để dành 15%, chịu cùng những rủi ro đó. Chỉ khác một điều: bạn làm việc mãi mãi, và không bao giờ phải chia tài sản cho con."),
(1, "Luật bốn: mỗi năm bạn có cơ hội kết thêm một người bạn thân, tối đa 6 người cùng lúc. Nhưng mỗi lần một người bạn thân qua đời, lòng bạn khép lại một chút: độ mở lòng chỉ còn 80%, và phải rất nhiều năm mới hồi lại được."),
# 2 50 năm đầu
(2, "Vậy 500 năm sẽ mang lại cho bạn điều gì: giàu có, hay cô đơn? Hãy bắt đầu từ năm đầu tiên."),
(2, "Năm 1. Bạn làm quen với Lan, cô hàng xóm 26 tuổi. Chỉ trong 8 năm đầu, bạn có 6 người bạn thân. Cuộc sống bất tử có vẻ thật tuyệt."),
(2, "Năm 18, người bạn thân đầu tiên qua đời, ông 78 tuổi. Rồi năm 25, năm 30, năm 34, năm 36. Những người bạn của bạn lần lượt già đi, còn bạn thì vẫn 25 tuổi."),
(2, "Năm 44, Lan qua đời ở tuổi 69. Bạn đã làm bạn với cô suốt 43 năm. Hai năm sau, người bạn cuối cùng của 8 năm đầu cũng ra đi."),
(2, "Chỉ trong 46 năm, bạn tiễn 9 người bạn thân. Độ mở lòng của bạn rơi từ 100% xuống còn 17%. Bạn vẫn gặp người mới mỗi ngày, nhưng rất khó để thân với ai nữa."),
# 3 giàu nhất
(3, "Trong lúc đó, tiền của bạn cứ lớn dần. Người khác phải chia tài sản mỗi khi qua đời, còn bạn thì không. Năm 44, bạn đã đứng thứ 6 thị trấn."),
(3, "Năm 63, khủng hoảng đầu tiên ập đến, cả thị trấn mất một nửa. Bạn cũng mất một nửa, nhưng vẫn đứng thứ 3."),
(3, "Và năm 67, bạn trở thành người giàu nhất thị trấn. Cũng năm đó, người bạn thân duy nhất còn lại của bạn qua đời."),
(3, "Năm 77, lại một cơn khủng hoảng. Bạn vẫn giữ ngôi đầu. Đến đây, bạn nghĩ rằng chỉ cần có đủ thời gian, bất tử là sẽ giàu."),
# 4 cú lật tiền
(4, "Nhưng hãy nhớ luật hai: mỗi năm có 1% khả năng gặp rủi ro riêng. Với người bất tử, câu hỏi không phải là có gặp hay không, mà là gặp bao nhiêu lần."),
(4, "Năm 88, nhà bạn gặp rủi ro. Tài sản từ 7 phẩy 5 đồng vàng còn 1 phẩy 4. Hai năm sau, năm 90, lại một lần nữa: còn chưa tới nửa đồng vàng."),
(4, "Năm 90, người từng giàu nhất thị trấn đứng thứ 100 trên 101 người."),
(4, "Và xui xẻo chưa dừng lại. Năm 114, năm 121, năm 138, năm 154. Trong 67 năm, bạn gặp rủi ro riêng 6 lần. Mỗi lần vừa gây dựng lại được một chút, nó lại mất."),
(4, "Đây là điều thời gian dài làm với bạn: một chuyện chỉ có 1% khả năng mỗi năm, với người thường có thể cả đời không gặp. Với người sống 500 năm, nó gần như chắc chắn xảy ra, và xảy ra nhiều lần."),
# 5 chút của Lan
(5, "Năm 142, bạn kết bạn với một người đàn ông 41 tuổi. Sau này bạn mới biết, anh là chút của Lan, thế hệ thứ tư của người bạn đầu tiên trong đời bất tử của bạn."),
(5, "17 năm sau, năm 159, anh cũng qua đời. Bạn đã tiễn cả Lan và chút của Lan."),
(5, "Từ năm 107 đến năm 141, bạn trải qua 35 năm liền không có một người bạn thân nào. Đó là khoảng cô đơn dài nhất của bạn trong 500 năm."),
# 6 trở lại đỉnh
(6, "Tiền thì kiên nhẫn hơn con người. Năm 200, bạn đã lên lại hạng 32. Và năm 252, sau 169 năm, bạn lại trở thành người giàu nhất thị trấn."),
(6, "Năm 283, bạn có 126 đồng vàng, gần gấp 10 lần một người bình thường. Lần này, bạn nghĩ mình đã an toàn."),
(6, "Rồi năm 284, thêm một rủi ro: 126 đồng vàng còn 25. Bạn rơi xuống hạng 18."),
(6, "Nhưng đến lúc này, tiền của bạn đã đủ lớn. Từ năm 358, bạn không bao giờ rời vị trí giàu nhất nữa."),
(6, "Năm 500, bạn có 2.740 đồng vàng, gấp khoảng 223 lần một người bình thường trong thị trấn. Cả dòng họ của Lan sau 500 năm chỉ có khoảng 34 đồng vàng."),
# 7 cái giá
(7, "Còn bạn bè? Trong 500 năm, bạn có 37 người bạn thân và tiễn 36 người trong số đó. 100 năm đầu, trung bình bạn có 2 phẩy 6 người bạn thân. 100 năm cuối, chưa tới nửa người."),
(7, "Mỗi người bạn mới đều già đi trước mắt bạn. Hai người bạn thân lâu nhất đều đến từ 8 năm đầu tiên, khi lòng bạn còn mở hoàn toàn: một người 44 năm, và Lan 43 năm."),
(7, "Cộng lại, có 149 năm bạn không có một người bạn thân nào. Bạn là người giàu nhất thị trấn, nhưng phần lớn thời gian, không có ai để kể chuyện đó."),
# 8 60 lần
(8, "Có thể bạn chỉ xui. Nên tôi chạy lại 60 lần, mỗi lần 500 năm với những cơn khủng hoảng và rủi ro khác, nhưng cùng bốn luật chơi."),
(8, "58 trên 60 lần, bạn có lúc trở thành người giàu nhất thị trấn. Trung vị là năm 117. Cuối năm 500, bạn đứng đầu 34 trên 60 lần."),
(8, "Nhưng trung vị, bạn trắng tay 5 lần, tức là mất hơn 80% so với lúc giàu nhất. Lần may nhất chỉ 1 lần, lần xui nhất tới 9 lần. Và 26 trên 60 lần, sau khi đã từng giàu nhất, bạn rơi xuống nửa nghèo của thị trấn."),
(8, "Về bạn bè, trung vị bạn tiễn 44 người bạn thân. 58 trên 60 lần, bạn có ít nhất 50 năm không còn người bạn thân nào. Trung vị là khoảng 100 năm."),
# 9 nếu như
(9, "Vậy bạn có thể làm gì khác không? Nếu bạn chia tài sản ra ba nơi, mỗi rủi ro chỉ lấy đi một phần, số lần trắng tay giảm từ 5 xuống 2. Bạn đứng đầu thị trấn năm 500 trong 54 trên 60 lần, và không lần nào rơi xuống nửa nghèo nữa."),
(9, "Nếu bạn không dám đem tiền đi làm ăn, chỉ cất tiền trong nhà, bạn tránh được khủng hoảng, nhưng cuối cùng chỉ đứng đầu 4 trên 60 lần. Trung vị bạn đứng thứ 19."),
(9, "Nếu bạn để dành 30% thay vì 15%, trung vị năm 51 bạn đã giàu nhất thị trấn, sớm hơn 66 năm. Nhưng số lần trắng tay vẫn là 5."),
(9, "Còn nếu bạn không bao giờ khép lòng, mỗi lần mất bạn vẫn mở lòng như lúc đầu? Bạn có khoảng 130 người bạn thân và phải tiễn khoảng 125 người. Nhưng trung vị, không có năm nào bạn ở một mình."),
# 10 kết
(10, "Tóm lại, thí nghiệm hôm nay cho thấy ba điều. Một: thời gian dài làm những chuyện hiếm trở thành chắc chắn. Hai: bất tử giúp tiền lớn lên, nhưng không che chắn được những lần mất trắng. Ba: thứ khó giữ nhất khi sống mãi là những người ở bên mình."),
(10, "Đây là mô phỏng giả định trên máy tính với luật chơi đơn giản và các con số do tôi đặt ra, không phải dự đoán về người thật. Tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."),
(10, "Trong mô hình này, người bất tử mở lòng nhiều hơn thì phải chia tay nhiều hơn, nhưng cũng gần như không bao giờ phải ở một mình: lâu nhất chỉ 7 năm."),
(10, "Còn bạn, nếu được bất tử, bạn có nhận không? Và bạn sẽ chọn giữ tiền, hay giữ lòng mình luôn mở? Bình luận cho tôi biết nhé."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)
REP = {"2.740": "hai nghìn bảy trăm bốn mươi", "7 phẩy 5": "bảy phẩy năm", "1 phẩy 4": "một phẩy bốn", "2 phẩy 6": "hai phẩy sáu"}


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
