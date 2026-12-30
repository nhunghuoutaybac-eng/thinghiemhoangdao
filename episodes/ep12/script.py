"""Thí nghiệm 12: Sẽ ra sao nếu bạn TRÚNG SỐ 10 tỷ? (seed 44)
Mọi số liệu lấy từ run.json, batch.json, stats.json (jackpot.py). Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Nếu sáng mai bạn trúng số 10 tỷ, 10 năm sau bạn sẽ ở đâu? Tôi đã thử điều đó trên máy tính, trong một thị trấn 100 người."),
(0, "Suốt 6 năm, bạn là người giàu nhất thị trấn, không ai đến gần. Nhưng đến năm thứ 8, bạn là người nghèo nhất. Và người giàu nhất lúc đó lại là một người họ hàng từng vay tiền của bạn."),
(0, "Điều bất ngờ hơn: thứ lấy đi nhiều tiền nhất của bạn không phải là làm ăn thua lỗ."),
# 1 luật chơi
(1, "Chào mừng đến với Thí Nghiệm Hoang Đảo, nơi tôi đưa những câu hỏi nếu như vào máy tính để xem chuyện gì thật sự xảy ra. Hôm nay, hòn đảo của chúng ta là một thị trấn nhỏ tưởng tượng, 100 người, và bạn."),
(1, "Ai cũng đi làm, lương từ 7 đến 20 triệu một tháng, tiêu gần hết lương, tiết kiệm được một chút, gửi ngân hàng lãi 0,4% một tháng. Bạn lương 12 triệu, tiêu 10 triệu, và có 80 triệu trong tài khoản."),
(1, "Tháng đầu tiên, bạn trúng số 10 tỷ. Rồi tôi để mô phỏng chạy 120 tháng, tức 10 năm, với ba luật chơi."),
(1, "Luật một: chi tiêu theo thói quen. Càng nhiều tiền, bạn càng muốn tiêu nhiều, mỗi tháng khoảng 1% số tài sản. Thói quen tiêu tăng rất nhanh, nhưng khi phải bớt thì giảm rất chậm."),
(1, "Luật hai: tin trúng số lan đi. Lúc đầu chỉ 8 người họ hàng biết. Mỗi tháng, mỗi người biết chuyện có thể kể cho bạn bè của họ. Ai biết chuyện thì có thể đến hỏi vay. Người thân hỏi thì bạn thường đồng ý, và chỉ khoảng một phần tư số món vay được trả lại."),
(1, "Luật ba: người quen rủ góp vốn làm ăn. Có vụ lãi gấp rưỡi tiền gốc, có vụ hòa vốn, và hơn một nửa là mất trắng."),
(1, "Tôi sẽ theo dõi bạn và hai người họ hàng: anh Tùng, người hay hỏi vay nhất, và chị Lan, một người làm công ăn lương bình thường."),
# 2 năm đầu
(2, "Tháng 1, bạn có hơn 10 tỷ. Người giàu thứ hai trong thị trấn chỉ có khoảng 297 triệu. Bạn giàu gấp hơn 30 lần."),
(2, "Tháng 2, bạn mua xe 1 tỷ. Tháng 5, bạn mua nhà 2 tỷ rưỡi. Tháng 7, khi tài khoản vẫn còn hơn 5 tỷ tiền mặt, bạn nghỉ việc. Với chừng ấy tiền, ai còn đi làm 12 triệu một tháng?"),
(2, "Trước khi trúng số, bạn tiêu 10 triệu một tháng. Tháng 1, con số đó là 38 triệu. Đến tháng 14, bạn tiêu gần 105 triệu một tháng, gấp hơn 10 lần ngày trước. Và bạn không thấy mình hoang phí. Với hàng tỷ trong tài khoản, 100 triệu một tháng có vẻ chẳng là bao."),
# 3 hỏi vay
(3, "Trong khi đó, tin bạn trúng số lan đi. Tháng 1, 8 người biết. Tháng 7, 57 người. Tháng 12, 95 người. Tháng 18, cả thị trấn đều biết."),
(3, "Chỉ trong năm đầu, bạn bị hỏi vay 30 lần. Bạn đồng ý 14 lần và cho đi khoảng 1,4 tỷ."),
(3, "Anh Tùng hỏi vay bạn 4 lần, và bạn đưa anh tổng cộng 477 triệu. Bạn nghĩ: anh em trong nhà, mình có nhiều thế này, giúp được thì giúp."),
(3, "Chị Lan cũng có lần hỏi vay bạn, tổng cộng 179 triệu. Rồi chị vẫn đi làm như cũ, lương gần 18 triệu, mỗi tháng để dành khoảng 15%."),
(3, "Và người hỏi vay nhiều nhất không phải người lạ. 8 người họ hàng nhận của bạn tổng cộng gần 1,8 tỷ. Sau 10 năm, 60 người trong thị trấn từng cầm tiền của bạn."),
(3, "Sau 10 năm, bạn bị hỏi vay 229 lần. Bạn từ chối 144 lần, nhưng vẫn cho đi 85 lần, tổng cộng khoảng 5,7 tỷ. Số tiền được trả lại chỉ khoảng 1,6 tỷ."),
# 4 làm ăn
(4, "Năm thứ 2, bạn bắt đầu góp vốn làm ăn với người quen. Tháng 13, bạn góp 475 triệu. Một năm sau, mất trắng."),
(4, "Tháng 14, bạn góp 637 triệu vào một vụ khác. Lần này trúng lớn: bạn nhận về khoảng 1,6 tỷ."),
(4, "Sau 6 vụ làm ăn, bạn thắng 2 vụ, hòa 2 vụ, mất trắng 2 vụ. Bạn góp tổng cộng khoảng 2,1 tỷ, và nhận về khoảng 2,3 tỷ. Lãi một chút."),
(4, "Nghĩa là trong lần chạy này, làm ăn không phải là thứ làm bạn mất tiền. Vậy 10 tỷ đã đi đâu?"),
# 5 hết tiền mặt
(5, "Cuối năm thứ 2, tài sản của bạn còn khoảng 4,7 tỷ, tính cả nhà và xe. Hơn một nửa đã đi mất, nhưng thói quen thì vẫn còn nguyên: hơn 80 triệu một tháng."),
(5, "Tháng 48, năm thứ 4, tiền mặt của bạn chỉ còn khoảng 111 triệu. Bạn quay lại đi làm, lương lần này chỉ 10 triệu."),
(5, "Bạn đã nghỉ việc hơn 40 tháng, bỏ lỡ khoảng 490 triệu tiền lương. Lúc nghỉ, con số đó nghe thật nhỏ so với 10 tỷ."),
(5, "Tháng 50, bạn bán căn nhà mua 2 tỷ rưỡi, chỉ được khoảng 2,1 tỷ. Bán gấp khi cần tiền thì chỉ được khoảng 85% giá mua."),
(5, "Bạn vẫn là người giàu nhất thị trấn. Nhưng mỗi tháng bạn vẫn tiêu khoảng 60 đến 70 triệu, trong khi chỉ kiếm được 10 triệu."),
# 6 tụt dốc
(6, "Tháng 73, năm thứ 7, là tháng cuối cùng bạn còn đứng đầu thị trấn. Sau đó, bạn tụt nhanh hơn bất cứ ai trong thị trấn."),
(6, "Gần như suốt những năm đó, người giàu thứ hai thị trấn là chị Lan. Năm thứ 2, chị có khoảng 512 triệu. Năm thứ 6, khoảng 817 triệu. Chị không nhanh, nhưng chưa bao giờ đi lùi."),
(6, "Tháng 78, bạn hạng 13. Tháng 86, hạng 55, tụt xuống nửa dưới thị trấn. Tháng 89, bạn bán nốt chiếc xe 1 tỷ, chỉ được 212 triệu."),
(6, "Tháng 94, tài sản của bạn còn khoảng 61 triệu, ít hơn cả 80 triệu ngày chưa trúng số. Tháng 96, năm thứ 8, bạn là người nghèo nhất trong 101 người."),
(6, "Lúc này bạn mới thực sự bớt tiêu. Cuối năm thứ 10, bạn tiêu khoảng 11 triệu rưỡi một tháng, gần như ngày xưa."),
# 7 sau 10 năm
(7, "Vậy 10 tỷ đã đi đâu? Tiêu xài hằng tháng khoảng 6,5 tỷ. Cho vay không đòi lại được khoảng 4,1 tỷ. Bán nhà và xe lỗ khoảng 1,2 tỷ. Còn làm ăn thì lãi khoảng 200 triệu."),
(7, "Sau 10 năm, bạn còn đúng 12 triệu, hạng 101 trên 101 người. Anh Tùng còn khoảng 544 triệu, gấp ba lúc đầu."),
(7, "Còn người giàu nhất thị trấn là chị Lan, với khoảng 1,1 tỷ. Không trúng số, không làm ăn gì lớn. Chỉ đi làm và để dành mỗi tháng, suốt 10 năm."),
(7, "Bạn từng có số tiền gấp 30 lần chị ấy. Thứ làm bạn mất tiền không phải là một quyết định sai lầm lớn, mà là hàng trăm quyết định nhỏ mỗi tháng."),
# 8 60 lần
(8, "Có thể đây chỉ là một lần chạy xui xẻo. Vậy nên tôi chạy lại 60 lần, mỗi lần một thị trấn mới, những người mới, những vụ làm ăn mới, nhưng vẫn cùng giải thưởng 10 tỷ và cùng ba luật chơi."),
(8, "Kết quả: 47 trên 60 lần, bạn về lại ít hơn 80 triệu, tức nghèo hơn cả lúc chưa trúng số, trước khi hết năm thứ 10. Trung vị là ở tháng 95, khoảng năm thứ 8."),
(8, "59 trên 60 lần, bạn mất vị trí giàu nhất thị trấn. 43 trên 60 lần, sau 10 năm bạn là người nghèo nhất."),
(8, "60 trên 60 lần bạn nghỉ việc, và 50 trên 60 lần bạn phải bán căn nhà đã mua."),
(8, "Trung vị 60 lần, bạn tiêu khoảng 6,2 tỷ và cho vay khoảng 4,4 tỷ. Làm ăn thì chỉ 12 trên 60 lần là có lãi."),
# 9 nếu như
(9, "Vậy nếu bạn giữ bí mật, chỉ 2 người thân biết, và họ rất ít khi kể cho ai? Số lần trắng tay giảm từ 47 xuống 19 trên 60. Nhưng tin vẫn lan dần, và thói quen tiêu xài thì không đổi."),
(9, "Nếu bạn trúng 1 tỷ thay vì 10 tỷ? 60 trên 60 lần, bạn tiêu hết, trung vị chỉ sau 34 tháng. Còn nếu trúng 50 tỷ? Vẫn có 12 trên 60 lần trắng tay."),
(9, "Cuối cùng, tôi thử một luật khác: bạn không nghỉ việc, không mua nhà mua xe, mỗi tháng chỉ tiêu thêm đúng bằng tiền lãi, chỉ giúp người thân và không góp vốn làm ăn."),
(9, "Kết quả: 0 trên 60 lần trắng tay. Sau 10 năm, trung vị bạn vẫn còn khoảng 8,6 tỷ, và 60 trên 60 lần vẫn là người giàu nhất thị trấn. Cùng một tờ vé số, chỉ khác cách tiêu."),
# 10 kết
(10, "Tóm lại, thí nghiệm hôm nay cho thấy ba điều. Một: tiền nhiều không giữ được người tiêu nhiều. Hai: thói quen tiêu xài tăng rất nhanh nhưng giảm rất chậm. Ba: những khoản nhỏ lặp lại mỗi tháng có thể lớn hơn mọi vụ thua lỗ."),
(10, "Đây là mô phỏng giả định trên máy tính với luật chơi đơn giản và các con số do tôi đặt ra, không phải số liệu thật về người trúng số và không phải lời khuyên tài chính hay đầu tư. Tên nhân vật do kênh đặt để dễ theo dõi. Giọng đọc và hình minh họa có dùng AI."),
(10, "Ngoài đời, đôi khi người giàu nhất sau 10 năm không phải người có nhiều tiền nhất lúc đầu, mà là người giữ được thói quen tốt lâu nhất."),
(10, "Còn bạn, nếu trúng số 10 tỷ, việc đầu tiên bạn làm là gì? Nghỉ việc, mua nhà, chia cho người thân, hay giữ bí mật với tất cả mọi người? Bình luận cho tôi biết nhé."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)

REP = {"1,4 tỷ": "một phẩy bốn tỷ", "5,7 tỷ": "năm phẩy bảy tỷ", "1,6 tỷ": "một phẩy sáu tỷ", "2,1 tỷ": "hai phẩy một tỷ",
       "2,3 tỷ": "hai phẩy ba tỷ", "4,7 tỷ": "bốn phẩy bảy tỷ", "6,5 tỷ": "sáu phẩy năm tỷ", "4,1 tỷ": "bốn phẩy một tỷ",
       "1,2 tỷ": "một phẩy hai tỷ", "1,1 tỷ": "một phẩy một tỷ", "6,2 tỷ": "sáu phẩy hai tỷ", "4,4 tỷ": "bốn phẩy bốn tỷ",
       "8,6 tỷ": "tám phẩy sáu tỷ", "1,8 tỷ": "một phẩy tám tỷ", "0,4%": "không phẩy bốn phần trăm"}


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
