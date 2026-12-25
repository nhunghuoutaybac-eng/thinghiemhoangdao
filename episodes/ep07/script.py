"""Thí nghiệm: Sẽ ra sao nếu bạn kể một bí mật cho đúng 1 người? (seed 18)
Mọi số liệu lấy từ run.json, batch.json, scan.json (episodes/ep07/rumor.py). Chạy để xuất lines.json + spoken.json."""
import json, re

L = [
# 0 mở đầu
(0, "Bạn có một bí mật. Bạn chỉ kể cho đúng một người, người bạn thân nhất, và dặn: tuyệt đối đừng kể với ai."),
(0, "Mười ngày sau, 102 người trong trường đã biết. Hai tuần sau, bí mật có mặt ở tất cả 25 lớp."),
(0, "Và đến cuối cùng, cứ 5 người nghe được thì chỉ có khoảng 1 người nghe đúng sự thật. Chuyện đó xảy ra như thế nào?"),
# 1 luật chơi
(1, "Chào mừng đến với Thí Nghiệm Hoang Đảo, nơi tôi đưa những câu hỏi nếu như vào máy tính để xem chuyện gì thật sự xảy ra. Hôm nay, hòn đảo của chúng ta là một ngôi trường. Và nhân vật chính của thí nghiệm, như mọi lần, là bạn."),
(1, "Trường có 1.000 học sinh, chia làm 25 lớp, mỗi lớp 40 người. Mỗi người có 6 bạn thân trong lớp và 2 người bạn ở lớp khác."),
(1, "Luật chơi rất đơn giản. Ai nghe được bí mật thì có hai lựa chọn: giữ kín, hoặc ngứa miệng. Trong thí nghiệm này, cứ 10 người thì 4 người giữ kín."),
(1, "6 người còn lại sẽ ngứa miệng trong 3 ngày. Mỗi ngày, họ kể cho một người bạn bất kỳ. Sau 3 ngày, họ chán và không kể nữa."),
(1, "Và mỗi lần được kể lại, câu chuyện có 1 phần 10 khả năng bị thêm thắt hoặc nói sai đi một chút. Ông bà ta gọi là tam sao thất bản."),
(1, "Còn bạn, sau khi kể cho người bạn thân, bạn không kể thêm cho ai nữa. Tôi gọi người bạn thân ấy là Vy. Bạn tin Vy nhất, và Vy cũng thật lòng hứa sẽ giữ kín."),
# 2 ngày đầu
(2, "Ngày 0. Bạn kể cho Vy. Vy hứa sẽ không nói với ai."),
(2, "Nhưng Vy thuộc nhóm ngứa miệng. Ngày thứ nhất, đã có 3 người biết. Ngày thứ hai, 5 người. Đến lúc này, bí mật vẫn chưa ra khỏi lớp của bạn."),
(2, "Ngày thứ ba, bí mật lọt sang lớp thứ hai, qua một người có bạn ở lớp khác. Lúc này có 8 người biết, và đã có 1 người nghe phiên bản bị nói sai."),
(2, "Ngày thứ tư, 13 người biết, rải rác ở 5 lớp. Hãy để ý con số này: chỉ trong một ngày, bí mật nhảy từ 2 lớp lên 5 lớp."),
(2, "Đó là sức mạnh của những người bạn ở lớp khác. Mỗi người chỉ có 2 người bạn như vậy, nhưng họ chính là những cây cầu."),
# 3 tuần đầu
(3, "Ngày thứ năm, 19 người. Ngày thứ sáu, 28 người. Ngày thứ bảy, 42 người. Bạn để ý không: mỗi ngày, số người biết tăng gần gấp rưỡi."),
(3, "Ngày thứ tám, 57 người biết, ở 16 trên 25 lớp. Lúc này, cứ 100 người thì chỉ còn 37 người nghe đúng câu chuyện ban đầu."),
(3, "Và rồi ngày thứ chín, một chuyện kỳ lạ xảy ra. Có người chạy đến kể cho bạn nghe chính bí mật của bạn."),
(3, "Tính cả lần bạn kể cho Vy, câu chuyện ấy đã qua 6 lần kể trước khi quay lại tai bạn. Và nó không còn giống như lúc bạn kể cho Vy nữa."),
(3, "Nếu là bạn lúc đó, bạn sẽ đính chính, hay im lặng? Hãy giữ câu trả lời, cuối video tôi sẽ hỏi lại."),
# 4 bùng nổ
(4, "Ngày thứ mười, 102 người biết. Một phần mười ngôi trường. Bí mật đã có mặt ở 21 lớp."),
(4, "Ngày 14, bí mật có mặt ở đủ cả 25 lớp, với 234 người biết. Không còn lớp nào trong trường chưa nghe."),
(4, "Hãy nhìn tốc độ trong mấy ngày giữa. Ngày 11, 131 người. Ngày 12, 161 người. Ngày 13, 195 người. Mỗi ngày có thêm khoảng 30 người mới, tức là gần một lớp học. Ngày 15, con số là 279. Ngày 17, đã 354 người. Ngày 20, 448 người. Lúc này, gần như ở đâu trong trường bạn cũng có thể nghe thấy câu chuyện đó, chỉ là mỗi nơi kể một kiểu."),
(4, "Lúc đông nhất, có tới 69 người cùng đang ngứa miệng trong một ngày. Đó là ngày 16."),
(4, "Ngày 22, con số vượt mốc một nửa: 504 trên 1.000 học sinh đã biết bí mật mà bạn chỉ kể cho đúng một người."),
(4, "Người nghe xa nhất đã nhận bí mật sau 19 lần truyền tay. Người đó có lẽ chưa bao giờ nói chuyện với bạn."),
# 5 tam sao thất bản
(5, "Nhưng điều đáng sợ nhất không phải là số người biết. Mà là họ biết cái gì."),
(5, "Đến cuối thí nghiệm, trong trường tồn tại 123 phiên bản khác nhau của cùng một bí mật."),
(5, "Chỉ 22% người nghe được đúng phiên bản bạn kể cho Vy. 78% còn lại nghe một câu chuyện đã bị thêm thắt, dù chỉ một chút."),
(5, "Không ai trong số họ cố ý nói dối. Ai cũng tin mình đang kể lại đúng điều mình nghe. Mỗi lần kể lại chỉ có 1 phần 10 khả năng bị sai một chút. Nhưng qua 10 hay 15 lần kể, những cái sai nhỏ ấy cộng dồn lại."),
# 6 dừng lại
(6, "Rồi bí mật cũng nguội dần. Ai cũng chỉ ngứa miệng 3 ngày, và người mới nghe ngày càng khó tìm, vì bạn bè xung quanh họ đều đã biết rồi."),
(6, "Ngày 37, không còn ai kể nữa. Câu chuyện từng nóng nhất trường giờ chỉ còn là chuyện cũ. Tổng cộng 630 người đã biết bí mật. 370 người còn lại không bao giờ nghe thấy."),
(6, "Vậy đó là kết thúc tồi tệ nhất? Chưa chắc. Vì đó chỉ là một lần chạy."),
# 7 60 lần
(7, "Tôi chạy lại thí nghiệm này 60 lần, cùng một ngôi trường, cùng một luật chơi. Và kết quả khiến tôi bất ngờ."),
(7, "Ở 27 trên 60 lần, bí mật dừng lại ngay ở Vy. Chỉ có bạn và Vy biết, mãi mãi. Thêm 7 lần nữa, bí mật lan ra nhưng chưa tới 100 người thì tự tắt."),
(7, "Nghĩa là trong hơn một nửa số lần, bí mật của bạn không lan quá 100 người. Tất cả phụ thuộc vào người đầu tiên bạn chọn để kể. Nếu Vy giữ được miệng, câu chuyện kết thúc ngay từ ngày đầu tiên."),
(7, "Nhưng ở 26 lần còn lại, bí mật lan tới ít nhất 100 người. Và trong những lần đó, trung vị là 622 người biết, chưa lần nào dưới 346 người."),
(7, "Còn chuyện bí mật quay lại tai bạn thì sao? Nó xảy ra ở 21 trên 60 lần, trung vị là sau 6 ngày, và sau 4 lần kể."),
(7, "Thế còn nếu bạn kể cho nhiều người hơn thì sao? Tôi thử thêm vài trường hợp, mỗi trường hợp cũng chạy 60 lần. Nếu bạn kể cho 2 người bạn thân thay vì 1, bí mật lan tới ít nhất 100 người trong 40 lần. Nếu kể cho 3 người, con số là 51 trên 60 lần. Mỗi người bạn thêm vào là thêm một tấm vé cho bí mật thoát ra ngoài."),
(7, "Còn nếu bạn kể cho một người bạn ở lớp khác, với hy vọng xa thì đỡ lan? Kết quả gần như không khác: bí mật vẫn lan tới ít nhất 100 người trong 23 trên 60 lần, so với 26 lần khi kể cho bạn cùng lớp. Vì ở ngôi trường này, ai cũng có bạn, và tin đồn luôn tìm được đường đi. Điều quan trọng không phải là kể cho ai ở đâu, mà là kể cho bao nhiêu người, và họ có giữ được miệng hay không."),
# 8 điểm tới hạn
(8, "Và đây là phần thú vị nhất. Tôi thử thay đổi một con số duy nhất: tỉ lệ người giữ kín."),
(8, "Nếu không ai giữ kín, trung vị là 934 trên 1.000 người biết, và cả 60 lần bí mật đều lan ra ít nhất một nửa trường."),
(8, "Nếu cứ 10 người có 2 người giữ kín, bí mật vẫn lan ra ít nhất một nửa trường trong 41 lần."),
(8, "Nếu 4 người giữ kín, như thí nghiệm chính, chỉ còn 24 lần."),
(8, "Nhưng chỉ cần 5 trên 10 người giữ kín, tức là một nửa, thì trong cả 60 lần, bí mật không lần nào lan tới được một nửa trường."),
(8, "Và nếu mỗi người chỉ ngứa miệng 1 ngày thay vì 3 ngày, bí mật cũng không lần nào lan ra được 100 người."),
(8, "Đó gọi là điểm tới hạn. Chỉ một thay đổi nhỏ trong cách mỗi người cư xử, và kết quả đổi từ cả trường biết thành gần như không ai biết."),
(8, "Có thể hiểu thế này. Ở luật chơi chính, 6 trên 10 người ngứa miệng, mỗi người kể 3 lần, nên trung bình mỗi người nghe được sẽ kể tiếp gần 2 lần. Nhưng không phải lần kể nào cũng trúng người chưa biết. Khi một nửa số người giữ kín, mỗi người trung bình chỉ còn đưa bí mật tới chưa tới một người mới, và bí mật cứ thế tắt dần, như một đốm lửa không đủ củi."),
# 9 kết
(9, "Tóm lại, thí nghiệm hôm nay cho thấy ba điều. Một: trong lần chạy chính, chỉ vì một người bạn thân ngứa miệng, 10 ngày sau đã có hơn 100 người biết. Hai: càng nhiều lần truyền tay, sự thật càng méo đi, đến cuối chỉ 22% nghe đúng. Ba: trong 60 lần chạy, hơn một nửa số lần bí mật không lan quá 100 người, và chỉ cần một nửa số người biết giữ được miệng là bí mật không lần nào lan tới nửa trường. Nếu bạn từng nghe một tin đồn về chính mình, giờ thì bạn biết nó có thể đã đi qua bao nhiêu người, và đã đổi khác bao nhiêu lần."),
(9, "Đây là mô phỏng giả định trên máy tính với luật chơi đơn giản, giọng đọc và hình minh họa có dùng AI. Con người thật phức tạp hơn nhiều."),
(9, "Nhưng bài học thì khá rõ: một bí mật an toàn hay không, phụ thuộc vào người đầu tiên bạn kể. Và mỗi lần bạn quyết định không kể lại một câu chuyện, bạn đang giúp nó dừng lại."),
(9, "Còn bạn, nếu nghe chính bí mật của mình quay lại với một phiên bản sai, bạn sẽ đính chính hay im lặng? Bình luận cho tôi biết, và gợi ý câu hỏi sẽ ra sao nếu cho thí nghiệm tiếp theo nhé."),
]

lines = [[s, t] for s, t in L]
json.dump(lines, open("lines.json", "w"), ensure_ascii=False, indent=0)


def speak(t):
    rep = {"1.000": "một nghìn"}  # câu tóm tắt (dòng 47) được đọc bằng một lần gọi riêng, ghép vào voice.mp3
    for a, b in rep.items():
        t = t.replace(a, b)
    t = re.sub(r"(\d+)%", r"\1 phần trăm", t)
    assert not re.search(r"\d[.,]\d", t), t
    return t


spoken = [speak(t) for _, t in L]
json.dump(spoken, open("spoken.json", "w"), ensure_ascii=False, indent=0)
open("narration.txt", "w").write("\n".join(t for _, t in L))
print(len(L), "câu", sum(len(t.split()) for t in spoken), "tiếng", sum(len(t) for t in spoken), "ký tự")
