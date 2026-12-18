import os
import sys
import requests

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
PROJECT_ROOT = os.path.abspath(os.path.join(SKILL_ROOT, "..", "..", ".."))
sys.path.insert(0, SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "tools"))

from manage_registry import load_registry, save_registry, update_markdown_catalog, check_words
from upload_deck import load_env, login

API_BASE = "https://alpha-studio-backend.fly.dev/api"

# ----------------------------------------------------------------------
# 1. Từ Lấy Tiếng Nhật Onomatopoeia (7F8CC259) - Thêm 45 từ để đạt 100
# ----------------------------------------------------------------------
JA_ONO_NEW = [
    ("ぎりぎり", "ぎりぎり", "sát nút / vừa vặn trong gang tấc", "電車の発車時刻にぎりぎり間に合いました。 (Tôi đã kịp giờ tàu chạy vừa vặn trong gang tấc.)"),
    ("ぺらぺら", "ぺらぺら", "nói lưu loát trôi chảy / mỏng manh", "彼女は英語も日本語もぺらぺらと話せます。 (Cô ấy có thể nói cả tiếng Anh lẫn tiếng Nhật một cách lưu loát.)"),
    ("ぐっすり", "ぐっすり", "ngủ say sưa ngon giấc", "疲れていたので朝までぐっすり眠りました。 (Vì mệt quá nên tôi đã ngủ say một mạch đến tận sáng.)"),
    ("ぴったり", "ぴったり", "vừa vặn khít khao / chính xác tuyệt đối", "この靴は私の足のサイズにぴったりです。 (Đôi giày này vừa khít với cỡ chân của tôi.)"),
    ("ばらばら", "ばらばら", "rời rạc / rải rác lộn xộn", "みんなの意見がばらばらでまとまりません。 (Ý kiến của mọi người rời rạc không thống nhất được.)"),
    ("めっきり", "めっきり", "rõ rệt / thấy rõ sự thay đổi", "朝晩はめっきり涼しくなってきました。 (Sáng và tối trời đã trở nên mát mẻ rõ rệt.)"),
    ("すっきり", "すっきり", "khoan khoái / sảng khoái dễ chịu", "シャワーを浴びて気分がすっきりしました。 (Sau khi tắm vòi sen xong tinh thần tôi thấy sảng khoái hẳn.)"),
    ("うっかり", "うっかり", "lơ đễnh / vô ý lỡ làm gì", "うっかり傘を電車の中に忘れてしまいました。 (Tôi đã lơ đễnh để quên chiếc ô trên tàu điện.)"),
    ("しっかり", "しっかり", "vững vàng / chắc chắn kiên định", "ロープをしっかり握って登ってください。 (Hãy nắm chặt dây thừng rồi leo lên nhé.)"),
    ("がっかり", "がっかり", "thất vọng chán nản", "試験の結果が悪くてひどくがっかりしました。 (Kết quả kỳ thi không tốt khiến tôi vô cùng thất vọng.)"),
    ("びっくり", "びっくり", "giật mình kinh ngạc bất ngờ", "突然大きな音がしてびっくりしました。 (Đột nhiên có tiếng động lớn làm tôi giật bắn mình.)"),
    ("のんびり", "のんびり", "thong thả thong dong nhàn nhã", "週末は温泉に入ってのんびり過ごしたいです。 (Cuối tuần tôi muốn đi tắm suối nước nóng và nghỉ ngơi thong thả.)"),
    ("ゆったり", "ゆったり", "rộng rãi thoải mái thư thái", "ゆったりしたソファに座って本を読みました。 (Tôi ngồi trên chiếc ghế sofa rộng rãi thoải mái đọc sách.)"),
    ("ぎっしり", "ぎっしり", "lèn chặt / chật ních kín mít", "箱の中には美味しいお菓子がぎっしり詰まっています。 (Trong hộp chứa chật ních những món bánh kẹo ngon.)"),
    ("あっさり", "あっさり", "thanh đạm nhẹ nhàng / dứt khoát", "夏バテの時はあっさりしたうどんが一番です。 (Khi chán ăn ngày hè thì món mì udon thanh đạm là số một.)"),
    ("こってり", "こってり", "đậm đà béo ngậy (món ăn)", "この豚骨ラーメンのスープはとてもこってりしています。 (Nước dùng của bát ramen xương heo này rất béo ngậy.)"),
    ("からから", "からから", "khô khốc / khát khô cổ họng", "喉がからからなので冷たい水が飲みたいです。 (Cổ họng tôi khô khốc nên muốn uống một cốc nước lạnh.)"),
    ("ぺこぺこ", "ぺこぺこ", "bụng đói cồn cào / khúm núm cúi đầu", "お腹がぺこぺこでもう歩けません。 (Bụng tôi đói cồn cào không thể bước nổi nữa rồi.)"),
    ("いらいら", "いらいら", "sốt ruột bực bội nóng nảy", "バスがなかなか来なくていらいらしました。 (Xe buýt mãi không đến làm tôi thấy rất bực bội.)"),
    ("うろうろ", "うろうろ", "đi đi lại lại / lảng vảng quanh quẩn", "道に迷って同じ場所をうろうろしていました。 (Bị lạc đường nên tôi cứ đi quanh quẩn ở cùng một chỗ.)"),
    ("うとうと", "うとうと", "ngủ gật gù gà gật", "暖かい日差しを浴びて授業中にうとうとしました。 (Dưới ánh nắng ấm áp tôi đã ngủ gật trong giờ học.)"),
    ("そわそわ", "そわそわ", "bồn chồn đứng ngồi không yên", "合格発表の前日はそわそわして落ち着きませんでした。 (Ngày trước khi công bố kết quả đỗ tôi cứ bồn chồn không yên.)"),
    ("はらはら", "はらはら", "thót tim hồi hộp lo sợ", "サーカスの曲芸を見ていてずっとはらはらしました。 (Xem các màn xiếc nhào lộn làm tôi thót tim suốt buổi.)"),
    ("ひやひや", "ひやひや", "rợn người lạnh gáy lo lắng", "車が子供のすぐ横を通り過ぎてひやひやしました。 (Xe hơi lướt qua sát ngay bên cạnh đứa bé làm tôi lạnh cả người.)"),
    ("ぶらぶら", "ぶらぶら", "đi dạo tản bộ lững thững", "休日は近所の公園をぶらぶら散歩します。 (Ngày nghỉ tôi thường đi tản bộ quanh công viên gần nhà.)"),
    ("ぐるぐる", "ぐるぐる", "quay cuồng lòng vòng", "頭がぐるぐる回って目眩がします。 (Đầu óc tôi quay cuồng và cảm thấy chóng mặt.)"),
    ("ごろごろ", "ごろごろ", "lười biếng nằm ườn / sấm chớp ầm ầm", "日曜日は家でごろごろしながら映画を見ます。 (Chủ nhật tôi chỉ thích nằm ườn ở nhà xem phim.)"),
    ("ざあざあ", "ざあざあ", "mưa rơi tầm tã ào ào", "外はざあざあ大雨が降っています。 (Bên ngoài trời đang đổ mưa tầm tã.)"),
    ("しとしと", "しとしと", "mưa bay rả rích nhẹ hạt", "春の雨がしとしとと静かに降っています。 (Cơn mưa xuân đang rơi rả rích một cách êm đềm.)"),
    ("さらさら", "さらさら", "suôn mượt / róc rách trôi nhẹ", "小川がさらさらと心地よい音を立てて流れています。 (Con suối nhỏ chảy róc rách phát ra âm thanh thật êm tai.)"),
    ("つるつる", "つるつる", "trơn láng / trơn tuột bóng nhẵn", "凍った道がつるつる滑って危ないです。 (Con đường đóng băng trơn tuột rất nguy hiểm.)"),
    ("ぬるぬる", "ぬるぬる", "nhơm nhớp trơn trượt / nhầy nhụa", "捕まえた魚がぬるぬるして手から逃げました。 (Con cá vừa bắt được trơn tuột nhầy nhụa nên đã tuột khỏi tay.)"),
    ("ねばねば", "ねばねば", "dính nhớp dẻo dính (như natto)", "納豆はねばねばしていますが体にとても良いです。 (Natto tuy dính nhớp nhưng lại rất tốt cho sức khỏe.)"),
    ("べたべた", "べたべた", "dính dớp nhầy nhụa / dính chặt", "汗でシャツが肌にべたべた張り付きます。 (Mồ hôi làm chiếc áo sơ mi dính dớp vào da.)"),
    ("ぼろぼろ", "ぼろぼろ", "rách nát tơi tả / kiệt quệ rã rời", "長年着古した服がもうぼろぼろになりました。 (Chiếc áo mặc nhiều năm giờ đã rách tả tơi.)"),
    ("めちゃくちゃ", "めちゃくちゃ", "lộn xộn tan hoang / quá mức tưởng tượng", "台風のせいで庭の木がめちゃくちゃに折れました。 (Do bão mà cây cối trong vườn bị gãy đổ tan hoang.)"),
    ("もやもや", "もやもや", "mơ hồ khó hiểu / ấm ức bứt rứt", "理由を聞くまで気持ちがもやもやしていました。 (Cho đến khi nghe rõ lý do, lòng tôi vẫn thấy bứt rứt khó chịu.)"),
    ("わいわい", "わいわい", "náo nhiệt rôm rả đông đúc", "みんなで鍋を囲んでわいわい楽しく食べました。 (Mọi người quây quần bên nồi lẩu ăn uống thật rôm rả.)"),
    ("がやがや", "がやがや", "ồn ào huyên náo lộn xộn", "教室の中ががやがやと騒がしいです。 (Trong lớp học đang ồn ào huyên náo.)"),
    ("ひっそり", "ひっそり", "tĩnh mịch vắng vẻ đìu hiu", "山奥にひっそりと佇む古いお寺を訪ねました。 (Tôi đã đến thăm một ngôi chùa cổ nằm tĩnh mịch sâu trong núi.)"),
    ("どっさり", "どっさり", "nhiều vô kể / chất đống ngập tràn", "畑で採れた新鮮な野菜をどっさりもらいました。 (Tôi được cho cả đống rau tươi ngon vừa thu hoạch từ vườn.)"),
    ("たっぷり", "たっぷり", "đầy ắp tràn trề / thừa thãi", "睡眠をたっぷりとって体調を整えました。 (Tôi đã ngủ một giấc đẫy đà để lấy lại thể lực.)"),
    ("ずらり", "ずらり", "xếp thành hàng dài thẳng tắp", "本棚には専門書がずらりと並んでいます。 (Trên giá sách, các đầu sách chuyên ngành được xếp thành hàng dài ngay ngắn.)"),
    ("すらすら", "すらすら", "trôi chảy thuận lợi trơn tru", "難しい漢字もすらすらと書けるようになりました。 (Tôi đã có thể viết chữ Hán khó một cách trôi chảy.)"),
    ("きらきら", "きらきら", "lấp lánh lung linh tỏa sáng", "夜空に満天の星がきらきらと輝いています。 (Trên bầu trời đêm, ngàn vì sao đang tỏa sáng lấp lánh.)")
]

# ----------------------------------------------------------------------
# 2. Tiếng Nhật Giao Tiếp Du Lịch (22E90241) - Thêm 25 từ/câu để đạt 100
# ----------------------------------------------------------------------
JA_TRAVEL_NEW = [
    ("免税手続き", "めんぜいてつづき", "thủ tục miễn thuế mua sắm", "免税手続きカウンターはどこにありますか。 (Quầy làm thủ tục miễn thuế ở đâu vậy ạ?)"),
    ("領収書", "りょうしゅうしょ", "hóa đơn thanh toán tài chính", "会社の経費にするので領収書をいただけますか。 (Xin vui lòng xuất hóa đơn để tôi làm thanh toán công tác phí?)"),
    ("別々でお願いします", "べつべつでおねがいします", "xin tính tiền riêng từng người", "お会計は別々でお願いします。 (Làm ơn tính tiền riêng từng người giúp chúng tôi.)"),
    ("大盛り", "おおもり", "suất cơm/mì cỡ lớn (nhiều hơn)", "ラーメンを大盛りで注文してもいいですか。 (Tôi gọi bát mì ramen suất lớn được không ạ?)"),
    ("おすすめは何ですか", "おすすめはなんですか", "món/điểm nổi bật nhất được gợi ý là gì?", "この店で一番のおすすめは何ですか。 (Món ăn được gợi ý nhất ở quán này là gì ạ?)"),
    ("充電器", "じゅうでんき", "cục sạc pin điện thoại", "スマホの充電器を貸していただけますか。 (Bạn có thể cho tôi mượn sạc điện thoại được không?)"),
    ("無料Wi-Fi", "むりょうワイファイ", "mạng Wi-Fi miễn phí", "このカフェには無料Wi-Fiがありますか。 (Quán cà phê này có Wi-Fi miễn phí không ạ?)"),
    ("荷物預かり", "にもつあずかり", "dịch vụ gửi/giữ hành lý", "チェックイン前に荷物預かりをお願いできますか。 (Tôi có thể gửi hành lý trước giờ nhận phòng được không?)"),
    ("コインロッカー", "コインロッカー", "tủ gửi đồ tự động bằng tiền xu", "駅のコインロッカーはどこに空きがありますか。 (Tủ gửi đồ tự động ở ga còn trống ở chỗ nào vậy?)"),
    ("乗り換え", "のりかえ", "sự đổi tuyến tàu / chuyển xe", "新宿駅で山手線に乗り換えてください。 (Xin vui lòng đổi sang tuyến Yamanote tại ga Shinjuku.)"),
    ("各駅停車", "かくえきていしゃ", "tàu chậm dừng ở mọi ga", "この電車は各駅停車なので時間がかかります。 (Chuyến tàu này là tàu chậm đỗ mọi ga nên sẽ mất nhiều thời gian.)"),
    ("特急券", "とっきゅうけん", "vé tàu tốc hành đặc biệt", "新幹線に乗るには乗車券と特急券が必要です。 (Để lên tàu Shinkansen bạn cần cả vé thường và vé tốc hành.)"),
    ("指定席", "していせき", "chỗ ngồi đã đặt trước (ghế chỉ định)", "混雑しているので指定席を予約しました。 (Vì đông khách nên tôi đã đặt chỗ ngồi trước.)"),
    ("自由席", "じゆうせき", "ghế ngồi tự do không đặt trước", "自由席の車両は１号車から３号車までです。 (Các toa ghế ngồi tự do là từ toa 1 đến toa 3.)"),
    ("忘れ物取扱所", "わすれものとりあつかいじょ", "quầy giải quyết đồ thất lạc ở nhà ga", "電車に傘を忘れたので忘れ物取扱所へ行きました。 (Để quên ô trên tàu nên tôi đã đến quầy xử lý đồ thất lạc.)"),
    ("救急車を呼んでください", "きゅうきゅうしゃをよんでください", "làm ơn gọi xe cấp cứu giúp tôi!", "急病人が出たので救急車を呼んでください！ (Có người bị bệnh nặng khẩn cấp, xin hãy gọi xe cấp cứu giúp tôi!)"),
    ("パスポートをなくしました", "パスポートをなくしました", "tôi đã làm mất hộ chiếu rồi", "警察署でパスポートをなくしたと届け出ました。 (Tôi đã đến đồn cảnh sát trình báo việc làm mất hộ chiếu.)"),
    ("薬局はどこですか", "やっきょくはどこですか", "hiệu thuốc tây ở đâu vậy ạ?", "頭痛薬を買いたいのですが薬局はどこですか。 (Tôi muốn mua thuốc đau đầu, hiệu thuốc ở đâu vậy ạ?)"),
    ("両替所", "りょうがえじょ", "quầy thu đổi ngoại tệ", "空港の両替所で日本円に両替しました。 (Tôi đã đổi sang đồng Yên Nhật tại quầy đổi tiền ở sân bay.)"),
    ("写真を撮ってもらえますか", "しゃしんをとってもらえますか", "bạn có thể chụp ảnh giúp tôi được không?", "富士山を背景に写真を撮ってもらえますか。 (Bạn có thể chụp giúp tôi một tấm ảnh lấy hậu cảnh núi Phú Sĩ được không?)"),
    ("試着できますか", "しちゃくできますか", "tôi có thể mặc thử đồ này được không?", "サイズを確かめたいので試着できますか。 (Tôi muốn kiểm tra kích cỡ nên có thể mặc thử đồ được không ạ?)"),
    ("別の色はありますか", "べつのいろはありますか", "có màu khác không ạ?", "このシャツのデザインが好きですが別の色はありますか。 (Tôi thích kiểu áo sơ mi này nhưng có màu khác không ạ?)"),
    ("袋はいりません", "ふくろはいりません", "tôi không cần túi nilon đâu ạ", "エコバッグを持っているので袋はいりません。 (Tôi có mang túi môi trường rồi nên không cần túi nilon đâu ạ.)"),
    ("お湯をください", "おゆをください", "làm ơn cho tôi xin nước nóng", "薬を飲みたいのでお湯をください。 (Tôi muốn uống thuốc nên xin vui lòng cho tôi xin ít nước nóng.)"),
    ("チェックアウトは何時ですか", "チェックアウトはなんじですか", "giờ trả phòng khách sạn là mấy giờ ạ?", "フロントでチェックアウトは何時か確認しました。 (Tôi đã hỏi lễ tân xem giờ trả phòng là mấy giờ.)")
]

# ----------------------------------------------------------------------
# 3. JLPT N2 Thiết Yếu (6D7DE58A) - Thêm 50 từ để đạt 100
# ----------------------------------------------------------------------
JA_N2_NEW = [
    ("委託", "いたく", "Ủy thác / giao phó quyền hạn [Hán Việt: ỦY THÁC]", "業務の一部を外部の専門業者に委託しました。 (Chúng tôi đã ủy thác một phần công việc cho nhà thầu chuyên môn bên ngoài.)"),
    ("閲覧", "えつらん", "Đọc / duyệt xem tài liệu [Hán Việt: DUYỆT LÃM]", "ウェブサイトで最新の規約を閲覧できます。 (Bạn có thể xem điều khoản mới nhất trên trang web.)"),
    ("寄付", "きふ", "Quyên góp / ủng hộ từ thiện [Hán Việt: KÝ PHÓ]", "被災地へ義援金を寄付しました。 (Tôi đã quyên góp tiền ủng hộ cho vùng bị thiên tai.)"),
    ("救援", "きゅうえん", "Cứu viện / cứu trợ khẩn cấp [Hán Việt: CỨU VIỆN]", "世界各国から救援物資が届けられました。 (Hàng cứu trợ từ khắp nơi trên thế giới đã được chuyển tới.)"),
    ("拒絶", "きょぜつ", "Từ chối / cự tuyệt dứt khoát [Hán Việt: CỰ TUYỆT]", "不当な要求に対してきっぱりと拒絶しました。 (Chúng tôi đã từ chối dứt khoát đối với yêu sách vô lý.)"),
    ("警戒", "けいかい", "Cảnh giác / đề phòng nguy hiểm [Hán Việt: CẢNH GIỚI]", "台風の接近に伴い厳重な警戒が必要です。 (Do bão đang tiến đến gần nên cần phải cảnh giác cao độ.)"),
    ("懸賞", "けんしょう", "Treo thưởng / giải thưởng đố vui [Hán Việt: HUYỀN THƯỞNG]", "雑誌の懸賞に応募して自転車が当たりました。 (Tôi gửi bài dự thi đố vui có thưởng trên tạp chí và trúng chiếc xe đạp.)"),
    ("控除", "こうじょ", "Khấu trừ chi phí / giảm trừ thuế [Hán Việt: KHỐNG TRỪ]", "医療費控除を申請して税金の還付を受けました。 (Tôi đã nộp đơn xin giảm trừ chi phí y tế và được hoàn lại tiền thuế.)"),
    ("拘束", "こうそく", "Ràng buộc / trói buộc thời gian [Hán Việt: CÂU THÚC]", "長時間の拘束を伴う労働環境を見直すべきです。 (Cần xem xét lại môi trường làm việc gây ràng buộc thời gian quá dài.)"),
    ("採択", "さいたく", "Thông qua / chấp nhận đề án [Hán Việt: THẢI TRẠCH]", "国連総会で新しい環境保護決議が採択されました。 (Nghị quyết mới về bảo vệ môi trường đã được thông qua tại Đại hội đồng LHQ.)"),
    ("示唆", "しさ", "Gợi ý / ám chỉ hàm ý [Hán Việt: THỊ TA]", "この研究結果は今後の治療方針を示唆しています。 (Kết quả nghiên cứu này gợi ý phương hướng điều trị trong tương lai.)"),
    ("承諾", "しょうだく", "Đồng thuận / chấp thuận lời đề nghị [Hán Việt: THỪA NẶC]", "先方の役員会から業務提携の承諾を得ました。 (Chúng tôi đã nhận được sự chấp thuận hợp tác kinh doanh từ ban giám đốc đối tác.)"),
    ("譲歩", "じょうほ", "Nhượng bộ / lùi một bước [Hán Việt: NHƯỢNG BỘ]", "双方が譲歩し合って平和的な合意に達しました。 (Hai bên đã cùng nhau nhượng bộ để đạt được thỏa thuận hòa bình.)"),
    ("侵害", "しんがい", "Xâm hại / xâm phạm quyền lợi [Hán Việt: XÂM HẠI]", "プライバシーを侵害する行為は固く禁じられています。 (Hành vi xâm phạm quyền riêng tư bị nghiêm cấm tuyệt đối.)"),
    ("遂行", "すいこう", "Hoàn thành / thực hiện xong nhiệm vụ [Hán Việt: TOẠI HÀNH]", "いかなる困難があっても任務を最後まで遂行します。 (Dù có khó khăn thế nào tôi cũng sẽ thực hiện đến cùng nhiệm vụ.)"),
    ("接触", "せっしょく", "Tiếp xúc / chạm trán giao thiệp [Hán Việt: TIẾP XÚC]", "異なる文化の人々と接触することで視野が広がります。 (Tiếp xúc với người từ các nền văn hóa khác nhau giúp mở rộng tầm nhìn.)"),
    ("妥当", "だとう", "Hợp lý / thỏa đáng đúng mực [Hán Việt: THỎA ĐƯƠNG]", "現在の状況を考えるとこの判断は極めて妥当です。 (Xét tình hình hiện tại thì quyết định này là cực kỳ thỏa đáng.)"),
    ("蓄約", "ちくせき", "Tích trữ năng lượng / dự trữ [Hán Việt: SÚC DƯỢC]", "将来の不況に備えて資金の蓄約を進めています。 (Chúng tôi đang xúc tiến việc dự trữ vốn để phòng ngừa khủng hoảng tương lai.)"),
    ("抽出", "ちゅうしゅつ", "Trích xuất / lấy mẫu phân tích [Hán Việt: TRỪU XUẤT]", "膨大なデータから重要な傾向を抽出しました。 (Chúng tôi đã trích xuất các xu hướng quan trọng từ lượng dữ liệu khổng lồ.)"),
    ("沈黙", "ちんもく", "Trầm mặc / im lặng không nói [Hán Việt: TRẦM MẶC]", "重苦しい沈黙を破って彼が口を開きました。 (Anh ấy đã mở lời phá tan bầu không khí im lặng nặng nề.)"),
    ("提携", "ていけい", "Liên kết / hợp tác liên minh [Hán Việt: ĐỀ HUỀ]", "海外の有力なテクノロジー企業と業務提携を結びました。 (Chúng tôi đã ký kết hợp tác kinh doanh với công ty công nghệ lớn ở nước ngoài.)"),
    ("抵触", "ていしょく", "Vi phạm / đụng chạm xung đột pháp luật [Hán Việt: ĐỂ XÚC]", "その行為は労働基準法の規定に抵触する恐れがあります。 (Hành vi đó có nguy cơ vi phạm các quy định của Luật Tiêu chuẩn Lao động.)"),
    ("添付", "てんぷ", "Đính kèm tệp tin / tài liệu [Hán Việt: THIÊM PHÓ]", "メールに契約書のドラフトを添付して送信しました。 (Tôi đã đính kèm bản dự thảo hợp đồng vào email và gửi đi.)"),
    ("破棄", "はき", "Hủy bỏ / xé bỏ hợp đồng [Hán Việt: PHÁ KHÍ]", "一方的な合意破棄に対して損害賠償を請求しました。 (Chúng tôi đã yêu cầu bồi thường thiệt hại đối với việc đơn phương hủy bỏ thỏa thuận.)"),
    ("波及", "はきゅう", "Lan tỏa / tác động ảnh hưởng dây chuyền [Hán Việt: BA CẬP]", "金融危機の波及効果が実体経済にも及びました。 (Hiệu ứng lan tỏa của cuộc khủng hoảng tài chính đã lan sang cả nền kinh tế thực.)"),
    ("発足", "ほっそく", "Thành lập / chính thức đi vào hoạt động [Hán Việt: PHÁT TÚC]", "環境問題に取り組む新しいプロジェクトチームが発足しました。 (Đội dự án mới chuyên giải quyết vấn đề môi trường đã chính thức thành lập.)"),
    ("免除", "めんじょ", "Miễn trừ nghĩa vụ / học phí [Hán Việt: MIỄN TRỪ]", "優秀な成績を収めた学生は授業料が全額免除されます。 (Những sinh viên đạt thành tích xuất sắc sẽ được miễn toàn bộ học phí.)"),
    ("融資", "ゆうし", "Cấp vốn / cho vay đầu tư [Hán Việt: DUNG TƯ]", "銀行から新規事業のための融資を取り付けました。 (Chúng tôi đã thu xếp được khoản vay vốn từ ngân hàng cho dự án kinh doanh mới.)"),
    ("露骨", "ろこつ", "Thẳng thừng / lộ liễu không che giấu [Hán Việt: LỘ CỐT]", "露骨な嫌悪感を表す態度は社会人として不適切です。 (Thái độ thể hiện sự chán ghét lộ liễu là không đúng mực với người đi làm.)"),
    ("婉曲", "えんきょく", "Uyển chuyển / vòng vo nhẹ nhàng [Hán Việt: UYỂN KHÚC]", "相手を傷つけないように婉曲な表現で断りました。 (Tôi đã từ chối bằng cách diễn đạt uyển chuyển để không làm tổn thương đối phương.)"),
    ("安易", "あんい", "Dễ dãi / đơn giản thiếu suy nghĩ [Hán Việt: AN DỊCH]", "安易な妥協は後で大きな問題を引き起こします。 (Sự thỏa hiệp dễ dãi sẽ gây ra những rắc rối lớn về sau.)"),
    ("円滑", "えんかつ", "Trôi chảy / thuận lợi suôn sẻ [Hán Việt: VIÊN HOẠT]", "会議の円滑な進行を心がけて司会を務めました。 (Tôi đã chủ trì cuộc họp với mục tiêu đảm bảo tiến trình diễn ra trôi chảy.)"),
    ("過密", "かみつ", "Quá dày đặc / đông đúc nghẹt thở [Hán Việt: QUÁ MẬT]", "過密なスケジュールのため十分な休息が取れません。 (Vì lịch trình quá dày đặc nên tôi không thể nghỉ ngơi đầy đủ.)"),
    ("肝心", "かんじん", "Cốt lõi / điều quan trọng nhất [Hán Việt: CAN TÂM]", "いくら計画が立派でも実行しなければ肝心な成果は出ません。 (Kế hoạch có hay đến đâu mà không hành động thì cũng chẳng có kết quả cốt lõi.)"),
    ("几帳面", "きちょうめん", "Ngăn nắp / cẩn thận tỉ mỉ [Hán Việt: KỶ TRƯỚNG DIỆN]", "彼女は几帳面な性格で部屋の隅々まで整理しています。 (Cô ấy có tính cẩn thận ngăn nắp, dọn dẹp từng ngóc ngách căn phòng.)"),
    ("窮屈", "きゅうくつ", "Chật chội bó sát / gò bó tù túng [Hán Việt: CÙNG KHUẤT]", "ルールに縛られすぎると窮屈に感じてしまいます。 (Bị ràng buộc quá nhiều bởi quy tắc khiến người ta cảm thấy gò bó.)"),
    ("巧妙", "こうみょう", "Khéo léo / tinh xảo ma mãnh [Hán Việt: XẢO DIỆU]", "詐欺の手口が年々巧妙になってきています。 (Thủ đoạn lừa đảo qua từng năm ngày càng trở nên tinh vi ma mãnh.)"),
    ("克明", "こくめい", "Rõ ràng chi tiết / từng ly từng tí [Hán Việt: KHẮC MINH]", "当時の様子が日記に克明に記録されていました。 (Tình hình thời đó đã được ghi chép lại một cách tỉ mỉ chi tiết trong nhật ký.)"),
    ("斬新", "ざんしん", "Mới lạ / mang tính cách tân đột phá [Hán Việt: TRẢM TÂN]", "その斬新なアイデアが審査員から高く評価されました。 (Ý tưởng mới lạ mang tính đột phá đó được ban giám khảo đánh giá rất cao.)"),
    ("柔軟", "じゅうなん", "Linh hoạt / mềm dẻo thích ứng [Hán Việt: NHU NHUYỄN]", "状況の変化に応じて柔軟に対応することが大切です。 (Điều quan trọng là phải ứng phó linh hoạt theo sự biến đổi của hoàn cảnh.)"),
    ("素朴", "そぼく", "Mộc mạc / chất phác giản dị [Hán Việt: TỐ PHÁC]", "田舎の人々の素朴な温かさに深く感動しました。 (Tôi vô cùng xúc động trước sự ấm áp mộc mạc chất phác của người dân vùng quê.)"),
    ("妥協", "だきょう", "Thỏa hiệp nhượng bộ [Hán Việt: THỎA HIỆP]", "品質に関しては決して妥協しない方針を貫いています。 (Chúng tôi kiên định phương châm tuyệt đối không bao giờ thỏa hiệp về chất lượng.)"),
    ("綿密", "めんみつ", "Kỹ lưỡng / tỉ mỉ chu đáo [Hán Việt: MIÊN MẬT]", "綿密な調査を重ねた上で新規出店を決定しました。 (Sau khi tiến hành điều tra kỹ lưỡng tỉ mỉ, chúng tôi mới quyết định mở cửa hàng mới.)"),
    ("有益", "ゆうえき", "Hữu ích / có lợi ích thiết thực [Hán Việt: HỮU ÍCH]", "セミナーで業務に役立つ有益な情報を得ることができました。 (Tại buổi hội thảo, tôi đã thu được nhiều thông tin hữu ích cho công việc.)"),
    ("冷静", "れいせい", "Bình tĩnh / điềm tĩnh thấu đáo [Hán Việt: LÃNH TĨNH]", "予期せぬトラブルにも冷静に対処しなければなりません。 (Ngay cả với những rắc rối bất ngờ, chúng ta cũng phải bình tĩnh xử lý.)"),
    ("画期的", "かっきてき", "Mang tính bước ngoặt thời đại [Hán Việt: HỌA KỲ ĐÍCH]", "その新薬の開発は医学界において画期的な出来事でした。 (Việc phát triển loại thuốc mới đó là một sự kiện mang tính bước ngoặt trong y học.)"),
    ("抜本的", "ばっぽんてき", "Triệt để từ gốc rễ [Hán Việt: BẠT BỔN ĐÍCH]", "財政難を克服するために抜本的な構造改革を断行しました。 (Để vượt qua khó khăn tài chính, chúng tôi đã tiến hành cải cách cơ cấu triệt để.)"),
    ("劇的", "げきてき", "Đầy kịch tính / chuyển biến ngoạn mục [Hán Việt: KỊCH ĐÍCH]", "試合終了間際に劇的な逆転勝利を収めました。 (Ngay trước khi trận đấu kết thúc, đội bóng đã giành chiến thắng lội ngược dòng đầy kịch tính.)"),
    ("圧倒的", "あっとうてき", "Áp đảo / vượt trội tuyệt đối [Hán Việt: ÁP ĐẢO ĐÍCH]", "現職の市長が圧倒的な支持を集めて再選されました。 (Thị trưởng đương nhiệm đã tái đắc cử với sự ủng hộ áp đảo.)"),
    ("根本的", "こんぽんてき", "Căn bản / thuộc về bản chất cốt lõi [Hán Việt: CĂN BỔN ĐÍCH]", "この問題には根本的な解決策がまだ見つかっていません。 (Vẫn chưa tìm ra giải pháp căn bản cho vấn đề mang tính bản chất này.)")
]

# ----------------------------------------------------------------------
# 4. JLPT N4 Trọng Tâm (10041FEF) - Thêm 50 từ để đạt 100
# ----------------------------------------------------------------------
JA_N4_NEW = [
    ("案内", "あんない", "Hướng dẫn / dẫn đường chỉ lối [Hán Việt: ÁN NỘI]", "観光客に京都の有名な観光地を案内しました。 (Tôi đã hướng dẫn cho du khách các địa điểm du lịch nổi tiếng ở Kyoto.)"),
    ("遠慮", "えんりょ", "Khách sáo / e dè ngần ngại [Hán Việt: VIỄN LỰ]", "どうぞ遠慮しないでたくさん召し上がってください。 (Xin đừng khách sáo, bạn hãy dùng thật nhiều món nhé.)"),
    ("故障", "こしょう", "Hỏng hóc / trục trặc kỹ thuật [Hán Việt: CỐ CHƯỚNG]", "エレベーターが故障して動かなくなりました。 (Thang máy bị hỏng nên không hoạt động được nữa.)"),
    ("習慣", "しゅうかん", "Thói quen / phong tục tập quán [Hán Việt: TẬP QUÁN]", "日本には靴を脱いで家に上がる習慣があります。 (Ở Nhật Bản có phong tục cởi giày trước khi bước vào nhà.)"),
    ("準備", "じゅんび", "Chuẩn bị / sửa soạn trước [Hán Việt: CHUẨN BỊ]", "明日のプレゼンテーションの準備を念入りにしました。 (Tôi đã chuẩn bị rất kỹ lưỡng cho buổi thuyết trình ngày mai.)"),
    ("招待", "しょうたい", "Mời / chiêu đãi trân trọng [Hán Việt: CHIÊU ĐÃI]", "親しい友人を自宅の誕生会に招待しました。 (Tôi đã mời những người bạn thân đến dự tiệc sinh nhật tại nhà.)"),
    ("相談", "そうだん", "Thảo luận / bàn bạc xin ý kiến [Hán Việt: TƯƠNG ĐÀM]", "進路について信頼できる先生に相談しました。 (Tôi đã bàn bạc xin ý kiến thầy giáo đáng tin cậy về định hướng tương lai.)"),
    ("注意", "ちゅうい", "Chú ý / nhắc nhở cẩn thận [Hán Việt: CHÚ Ý]", "滑りやすいので足元に十分注意して歩いてください。 (Đường trơn nên xin hãy hết sức chú ý dưới chân khi bước đi.)"),
    ("都合", "つごう", "Sự thuận tiện / điều kiện thời gian [Hán Việt: ĐÔ HỢP]", "明日の午後はご都合はいかがでしょうか。 (Chiều mai có thuận tiện cho thời gian của bạn không ạ?)"),
    ("予定", "よてい", "Dự định / kế hoạch định trước [Hán Việt: DƯ ĐỊNH]", "来週の週末は家族と旅行に行く予定です。 (Cuối tuần tới tôi có dự định đi du lịch cùng gia đình.)"),
    ("連絡", "れんらく", "Liên lạc / thông báo tin tức [Hán Việt: LIÊN LẠC]", "変更があったらすぐに電話で連絡してください。 (Nếu có sự thay đổi, xin hãy liên lạc ngay bằng điện thoại.)"),
    ("理由", "りゆう", "Lý do / nguyên cớ [Hán Việt: LÝ DO]", "学校を休んだ理由を担任の先生に説明しました。 (Tôi đã giải thích lý do nghỉ học cho giáo viên chủ nhiệm.)"),
    ("利用", "りよう", "Sử dụng / tận dụng tiện ích [Hán Việt: LỢI DỤNG]", "図書館の自習室は誰でも自由に利用できます。 (Phòng tự học của thư viện ai cũng có thể tự do sử dụng.)"),
    ("約束", "やくそく", "Lời hứa / cuộc hẹn ước [Hán Việt: ƯỚC THÚC]", "友達と駅前のカフェで会う約束をしました。 (Tôi có cuộc hẹn gặp bạn tại quán cà phê trước ga.)"),
    ("目的", "もくてき", "Mục đích / mục tiêu hướng tới [Hán Việt: MỤC ĐÍCH]", "日本へ留学する目的は先端技術を学ぶことです。 (Mục đích tôi du học Nhật Bản là để học hỏi công nghệ tiên tiến.)"),
    ("経験", "けいけん", "Kinh nghiệm / trải nghiệm thực tế [Hán Việt: KINH NGHIỆM]", "若い頃のアルバイト経験が今の仕事に役立っています。 (Kinh nghiệm làm thêm thời trẻ rất hữu ích cho công việc hiện tại của tôi.)"),
    ("意見", "いけん", "Ý kiến / quan điểm cá nhân [Hán Việt: Ý KIẾN]", "会議では自分の意見をはっきり述べることが大切です。 (Trong cuộc họp, điều quan trọng là trình bày rõ ràng ý kiến của mình.)"),
    ("反対", "はんたい", "Phản đối / ngược lại [Hán Việt: PHẢN ĐỐI]", "提案に対して賛成か反対か多数決を取りました。 (Chúng tôi đã lấy biểu quyết đa số xem tán thành hay phản đối đề xuất.)"),
    ("賛成", "さんせい", "Tán thành / đồng ý ủng hộ [Hán Việt: TÁN THÀNH]", "彼の素晴らしい提案に満場一致で賛成しました。 (Mọi người đã nhất trí tán thành đề xuất tuyệt vời của anh ấy.)"),
    ("安全", "あんぜん", "An toàn / yên ổn bảo đảm [Hán Việt: AN TOÀN]", "ヘルメットを着用して安全に作業を行ってください。 (Hãy đội mũ bảo hiểm để thực hiện công việc một cách an toàn.)"),
    ("危険", "きけん", "Nguy hiểm / rủi ro độc hại [Hán Việt: NGUY HIỂM]", "夜間に一人で暗い夜道を歩くのは危険です。 (Đi bộ một mình trên đường tối vào ban đêm là rất nguy hiểm.)"),
    ("複雑", "ふくざつ", "Phức tạp / rắc rối khó hiểu [Hán Việt: PHỨC TẠP]", "この機械の操作方法は少し複雑で分かりにくいです。 (Cách vận hành cỗ máy này hơi phức tạp và khó hiểu.)"),
    ("簡単", "かんたん", "Đơn giản / dễ dàng nhanh chóng [Hán Việt: GIẢN ĐƠN]", "電子レンジを使えば簡単に温かい料理が作れます。 (Dùng lò vi sóng có thể làm món ăn nóng sốt một cách dễ dàng.)"),
    ("親切", "しんせつ", "Tốt bụng / nhiệt tình chu đáo [Hán Việt: THÂN THIẾT]", "道に迷った時、近所の親切な人が教えてくれました。 (Khi bị lạc đường, một người tốt bụng gần đó đã chỉ đường cho tôi.)"),
    ("丁寧", "ていねい", "Lịch sự / cẩn thận chu tất [Hán Việt: ĐINH NINH]", "手紙はきれいな字で丁寧に書かれていました。 (Bức thư được viết bằng nét chữ nắn nót rất cẩn thận lịch sự.)"),
    ("盛ん", "さかん", "Phát triển thịnh vượng / sôi nổi [Hán Việt: THỊNH]", "この町では昔から織物産業が盛んです。 (Ở thị trấn này từ xưa ngành dệt may đã phát triển rất hưng thịnh.)"),
    ("必要", "ひつよう", "Cần thiết / thiết yếu [Hán Việt: TẤT YẾU]", "ビザの申請にはいくつかの証明書類が必要です。 (Để xin thị thực cần có một số giấy tờ chứng minh thiết yếu.)"),
    ("不便", "ふべん", "Bất tiện / không thuận lợi [Hán Việt: BẤT TIỆN]", "駅まで徒歩で３０分もかかるので生活が不便です。 (Đi bộ ra ga mất tới 30 phút nên sinh hoạt rất bất tiện.)"),
    ("無理", "むり", "Quá sức / vô lý không thể làm [Hán Việt: VÔ LÝ]", "風邪をひいている時は無理をしないで休んでください。 (Khi đang bị cảm thì xin đừng cố quá sức mà hãy nghỉ ngơi.)"),
    ("十分", "じゅうぶん", "Đầy đủ / thỏa đáng dư dả [Hán Việt: THẬP PHÂN]", "明日早いので今夜は十分な睡眠を取る必要があります。 (Mai phải dậy sớm nên tối nay cần ngủ đủ giấc.)"),
    ("大抵", "たいてい", "Thông thường / đại để hầu như [Hán Việt: ĐẠI ĐỂ]", "休日は大抵家でゆっくり読書をしています。 (Ngày nghỉ thông thường tôi thảnh thơi đọc sách ở nhà.)"),
    ("随分", "ずいぶん", "Khá là / tương đối nhiều ngạc nhiên [Hán Việt: TÙY PHÂN]", "しばらく会わないうちに随分背が伸びましたね。 (Một thời gian không gặp mà cháu đã cao lên trông thấy nhỉ.)"),
    ("是非", "ぜひ", "Nhất định / tha thiết mong muốn [Hán Việt: THỊ PHI]", "日本へお越しの際は是非私の家にも遊びに来てください。 (Khi sang Nhật, nhất định bạn hãy ghé nhà tôi chơi nhé.)"),
    ("必ず", "かならず", "Chắc chắn / nhất định không quên [Hán Việt: TẤT]", "借りた本は期日までに必ず返却してください。 (Sách mượn thì nhất định phải trả trước ngày hẹn nhé.)"),
    ("絶対に", "ぜったいに", "Tuyệt đối / dứt khoát không bao giờ [Hán Việt: TUYỆT ĐỐI]", "この秘密は誰にも絶対に話さないでください。 (Bí mật này bạn tuyệt đối đừng nói cho ai biết nhé.)"),
    ("特に", "とくに", "Đặc biệt là / nhất là [Hán Việt: ĐẶC]", "日本料理の中でも特に寿司と天ぷらが大好きです。 (Trong các món ăn Nhật, tôi đặc biệt rất thích sushi và tempura.)"),
    ("急に", "きゅうに", "Đột ngột / bất ngờ nhanh chóng [Hán Việt: CẤP]", "急に予定が変更になって慌てました。 (Kế hoạch đột ngột thay đổi khiến tôi luống cuống.)"),
    ("やっと", "やっと", "Cuối cùng thì / trầy trật mãi mới xong", "長時間の勉強の末、やっと難関試験に合格しました。 (Sau thời gian dài học tập miệt mài, cuối cùng tôi đã thi đỗ kỳ thi cam go.)"),
    ("とうとう", "とうとう", "Cuối cùng thì / rốt cuộc đã xảy ra", "大切にしていた古い時計がとうとう壊れてしまいました。 (Chiếc đồng hồ cổ tôi nâng niu cuối cùng cũng đã hỏng mất.)"),
    ("たまに", "たまに", "Thỉnh thoảng / đôi khi hiếm khi", "普段は自炊ですがたまに外食することもあります。 (Bình thường tôi tự nấu ăn nhưng thỉnh thoảng cũng đi ăn tiệm.)"),
    ("ほとんど", "ほとんど", "Hầu như / gần như toàn bộ", "宿題はもうほとんど終わったので遊びに行けます。 (Bài tập về nhà hầu như đã làm xong nên tôi có thể đi chơi rồi.)"),
    ("はっきり", "はっきり", "Rõ ràng / minh bạch dứt khoát", "遠くの山並みが青空にはっきりと見えます。 (Dãy núi xa xăm hiện lên rất rõ ràng trên nền trời xanh.)"),
    ("すっかり", "すっかり", "Hoàn toàn / sạch bách hết cả", "薬を飲んだおかげで風邪がすっかり治りました。 (Nhờ uống thuốc mà bệnh cảm của tôi đã khỏi hoàn toàn.)"),
    ("しっかり", "しっかり", "Chắc chắn / nghiêm túc tỉnh táo", "試験の前日はしっかりご飯を食べて早く寝ましょう。 (Ngày trước khi thi hãy ăn uống đầy đủ và ngủ sớm nhé.)"),
    ("びっくり", "びっくり", "Kinh ngạc / sửng sốt bất ngờ", "友達がサプライズパーティーを開いてくれてびっくりしました。 (Tôi đã rất sửng sốt ngạc nhiên khi bạn bè tổ chức tiệc bất ngờ cho mình.)"),
    ("がっかり", "がっかり", "Thất vọng / xìu lòng chán ngấy", "楽しみにしていた遠足が雨で中止になりがっかりしました。 (Chuyến dã ngoại mong đợi bị hủy do trời mưa khiến tôi thất vọng.)"),
    ("やっぱり", "やっぱり", "Quả nhiên là / đúng như dự đoán", "色々迷ったけれどやっぱりこの青いセーターを買います。 (Dù đắn đo mãi nhưng quả nhiên tôi vẫn quyết định mua chiếc áo len xanh này.)"),
    ("あんまり", "あんまり", "Không lắm / chẳng mấy khi (phủ định)", "昨夜はあんまりよく眠れなくて少し眠いです。 (Đêm qua tôi không ngủ ngon lắm nên giờ thấy hơi buồn ngủ.)"),
    ("しばらく", "しばらく", "Một lát / một khoảng thời gian ngắn", "ここでしばらくお待ちいただけますでしょうか。 (Xin vui lòng đợi ở đây trong chốc lát được không ạ?)"),
    ("そろそろ", "そろそろ", "Sắp sửa / chuẩn bị đến giờ rồi", "電車の時間が近づいてきたのでそろそろ出かけましょう。 (Giờ tàu chạy sắp đến rồi, chúng mình chuẩn bị đi thôi.)")
]

DECK_EXPANSIONS_JA = [
    {
        "id": "7F8CC259",
        "name": "Từ Lấy Tiếng Nhật Giao Tiếp - Onomatopoeia",
        "new_cards": JA_ONO_NEW
    },
    {
        "id": "22E90241",
        "name": "Tiếng Nhật Giao Tiếp Du Lịch Thần Tốc",
        "new_cards": JA_TRAVEL_NEW
    },
    {
        "id": "6D7DE58A",
        "name": "Từ Vựng JLPT N2 Thiết Yếu - Động Từ & Danh Từ Nâng Cao",
        "new_cards": JA_N2_NEW
    },
    {
        "id": "10041FEF",
        "name": "Từ Vựng JLPT N4 Trọng Tâm - Đời Sống & Giao Tiếp",
        "new_cards": JA_N4_NEW
    }
]

def main():
    env = load_env()
    token, _, _ = login(env.get('PUBLISHER_EMAIL'), env.get('PUBLISHER_PASSWORD'), API_BASE)
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    registry = load_registry()

    for item in DECK_EXPANSIONS_JA:
        deck_id = item["id"]
        deck_name = item["name"]
        new_cards_raw = item["new_cards"]
        
        print(f"\n[*] Đang mở rộng deck tiếng Nhật: '{deck_name}' ({deck_id})...")
        res = requests.get(f"{API_BASE}/vocab/public-decks/{deck_id}/flashcards")
        if res.status_code != 200:
            print(f"[!] Lỗi fetch cards: {res.status_code}")
            continue
            
        current_cards = res.json().get('data', [])
        existing_fronts = set(c.get('front', '').strip().lower() for c in current_cards)
        
        final_cards = list(current_cards)
        for front, phonetic, back, ex in new_cards_raw:
            if len(final_cards) >= 100:
                break
            if front.strip().lower() in existing_fronts:
                continue
            existing_fronts.add(front.strip().lower())
            final_cards.append({
                'front': front.strip(),
                'front_phonetic': phonetic.strip(),
                'back': back.strip(),
                'example': ex.strip(),
                'notes': '',
                'tags': [],
                'share_image': True
            })
            
        # Gửi PATCH cập nhật backend
        patch_res = requests.patch(f"{API_BASE}/vocab/public-decks/{deck_id}", json={'flashcards': final_cards}, headers=headers)
        if patch_res.status_code == 200:
            print(f"[+] Đã cập nhật deck {deck_id} lên {len(final_cards)} thẻ trên Backend!")
        else:
            print(f"[!] Lỗi PATCH deck {deck_id}: {patch_res.status_code}")
            continue
            
        # Update registry
        all_fronts = [c.get('front', '').strip() for c in final_cards]
        for d in registry.get('decks', []):
            if d.get('id') == deck_id or d.get('name') == deck_name:
                d['card_count'] = len(final_cards)
                d['cards_sample'] = all_fronts
                break
                
        lang_idx = registry.get('vocabulary_index', {}).setdefault('ja', {})
        for w in all_fronts:
            if w not in lang_idx:
                lang_idx[w] = []
            if deck_name not in lang_idx[w]:
                lang_idx[w].append(deck_name)

    save_registry(registry)
    update_markdown_catalog(registry)
    print("\n[🎉 HOÀN TẤT MỞ RỘNG TOÀN BỘ CÁC DECK TIẾNG NHẬT LÊN 100 THẺ]")

if __name__ == "__main__":
    main()
