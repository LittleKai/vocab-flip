#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_batch3_ja_zh_11_15.py - Sinh 5 bộ thẻ (Decks 11-15: 3 bộ ja -> vi, 2 bộ zh -> vi)
Đảm bảo đúng số lượng thẻ (90, 100, 90, 100, 100), không trùng lặp với deck-registry.json
và không trùng lặp chéo giữa 5 bộ thẻ.
"""

import os
import json

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
TMP_DIR = os.path.join(SKILL_ROOT, "tmp")
COVERS_DIR = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-ai-deck-builder\tmp\covers"
REGISTRY_PATH = os.path.join(SKILL_ROOT, "references", "deck-registry.json")

os.makedirs(TMP_DIR, exist_ok=True)
os.makedirs(COVERS_DIR, exist_ok=True)


def make_cards(raw_list, default_tags):
    cards = []
    for item in raw_list:
        front, phonetic, back, ex = item[0], item[1], item[2], item[3]
        tags = item[4] if len(item) > 4 else default_tags
        cards.append({
            "front": front,
            "front_phonetic": phonetic,
            "back": back,
            "examples": [ex],
            "tags": tags,
        })
    return cards


# ==============================================================================
# DECK 11: Tiếng Nhật Thương Mại BJT & Kính Ngữ (Keigo) Công Sở (90 cards)
# ==============================================================================
deck_11_raw = [
    # Subtopic 1: Tôn kính ngữ (Sonkeigo) & Khiêm nhường ngữ (Kenjougo) (24)
    ("いらっしゃる", "いらっしゃる", "Đến, đi, ở (Tôn kính ngữ của 行く・来る・いる) [Động từ nhóm 1]", "社長は本日、午後３時まで社内にいらっしゃいます。 (Giám đốc hôm nay sẽ có mặt ở trong công ty đến 3 giờ chiều.)", ["keigo", "sonkeigo"]),
    ("おっしゃる", "おっしゃる", "Nói, phát biểu (Tôn kính ngữ của 言う) [Động từ nhóm 1]", "部長がおっしゃった通りに企画書を修正いたしました。 (Tôi đã chỉnh sửa bản kế hoạch đúng như lời Trưởng phòng đã nói.)", ["keigo", "sonkeigo"]),
    ("召し上がる", "めしあがる", "Ăn, uống (Tôn kính ngữ của 食べる・飲む) [Hán Việt: TRIỆU THƯỢNG - Động từ nhóm 1]", "どうぞ温かいうちにたくさん召し上がってください。 (Xin mời ngài dùng thật nhiều khi món ăn còn đang nóng.)", ["keigo", "sonkeigo"]),
    ("ご覧になる", "ごらんになる", "Xem, nhìn (Tôn kính ngữ của 見る) [Hán Việt: LÃM - Cụm động từ]", "昨日お送りした資料はすでにご覧になりましたでしょうか。 (Tài liệu tôi gửi hôm qua không rõ ngài đã xem qua chưa ạ?)", ["keigo", "sonkeigo"]),
    ("ご存知", "ごぞんじ", "Biết, nắm rõ (Tôn kính ngữ của 知っている) [Hán Việt: TỒN TRI - Danh từ]", "来月の人事異動についてすでにご存知ですか。 (Anh/chị đã biết thông tin về đợt điều chuyển nhân sự tháng tới chưa ạ?)", ["keigo", "sonkeigo"]),
    ("なさる", "なさる", "Làm, thực hiện (Tôn kính ngữ của する) [Động từ nhóm 1]", "出発の時間は何時になさいますか。 (Ngài định chọn thời gian xuất phát vào lúc mấy giờ ạ?)", ["keigo", "sonkeigo"]),
    ("くださる", "くださる", "Cho, tặng (Tôn kính ngữ của くれる) [Động từ nhóm 1]", "お忙しい中、貴重なアドバイスをくださり感謝いたします。 (Xin cảm ơn ngài đã dành lời khuyên quý báu giữa lúc bận rộn.)", ["keigo", "sonkeigo"]),
    ("お見えになる", "おみえになる", "Đến nơi, xuất hiện (Tôn kính ngữ của 来る) [Hán Việt: KIẾN - Cụm động từ]", "取引先の佐藤様が受付にお見えになりました。 (Ngài Sato bên đối tác đã đến tại quầy lễ tân rồi ạ.)", ["keigo", "sonkeigo"]),
    ("お越しになる", "おこしになる", "Đi đến, ghé thăm (Tôn kính ngữ của 来る・行く) [Hán Việt: VIỆT - Cụm động từ]", "足元の悪い中、弊社までお越しになり誠にありがとうございます。 (Xin chân thành cảm ơn ngài đã cất công đến công ty chúng tôi giữa thời tiết xấu thế này.)", ["keigo", "sonkeigo"]),
    ("伺う", "うかがう", "Đến thăm, hỏi, nghe (Khiêm nhường ngữ của 行く・聞く) [Hán Việt: TỰ - Động từ nhóm 1]", "明日の午前１０時に御社へ伺います。 (10 giờ sáng mai tôi xin phép đến thăm quý công ty.)", ["keigo", "kenjougo"]),
    ("参る", "まいる", "Đi, đến (Khiêm nhường ngữ của 行く・来る) [Hán Việt: THAM - Động từ nhóm 1]", "担当者と一緒にすぐそちらへ参ります。 (Tôi sẽ cùng người phụ trách đến chỗ ngài ngay lập tức.)", ["keigo", "kenjougo"]),
    ("申す", "もうす", "Nói, xưng tên (Khiêm nhường ngữ của 言う) [Hán Việt: THÂN - Động từ nhóm 1]", "私、営業部のグエンと申します。 (Tôi xin tự giới thiệu, tôi tên là Nguyễn thuộc phòng Kinh doanh.)", ["keigo", "kenjougo"]),
    ("申し上げる", "もうしあげる", "Thưa, trình bày (Khiêm nhường ngữ của 言う) [Hán Việt: THÂN THƯỢNG - Động từ nhóm 2]", "日頃の感謝を心より申し上げます。 (Tôi xin bày tỏ lòng biết ơn chân thành từ đáy lòng vì sự giúp đỡ thường nhật.)", ["keigo", "kenjougo"]),
    ("いたす", "いたす", "Làm, thực hiện (Khiêm nhường ngữ của する) [Hán Việt: TRÍ - Động từ nhóm 1]", "詳細な日程につきましては、後ほどご案内いたします。 (Về lịch trình chi tiết, tôi xin phép hướng dẫn ngài sau ạ.)", ["keigo", "kenjougo"]),
    ("いただく", "いただく", "Nhận, ăn, uống (Khiêm nhường ngữ của もらう・食べる) [Hán Việt: ĐỈNH - Động từ nhóm 1]", "ご承認いただき、誠にありがとうございます。 (Xin chân thành cảm ơn ngài đã phê duyệt cho chúng tôi.)", ["keigo", "kenjougo"]),
    ("拝見する", "はいけんする", "Xem qua, đọc (Khiêm nhường ngữ của 見る・読む) [Hán Việt: BÁI KIẾN - Động từ nhóm 3]", "お送りいただいた企画書を早速拝見いたしました。 (Tôi đã xem ngay bản kế hoạch mà ngài gửi tới.)", ["keigo", "kenjougo"]),
    ("承知する", "しょうちする", "Hiểu rõ, tiếp nhận yêu cầu (Khiêm nhường ngữ của 知る・わかる) [Hán Việt: THỪA TRI - Động từ nhóm 3]", "納期変更の件、確かに承知いたしました。 (Về việc thay đổi thời hạn giao hàng, tôi đã nắm rõ rồi ạ.)", ["keigo", "kenjougo"]),
    ("かしこまる", "かしこまる", "Vâng lệnh, tiếp nhận yêu cầu một cách trang trọng [Hán Việt: ÚY - Động từ nhóm 1]", "１０名様でのご予約ですね、かしこまりました。 (Ngài đặt chỗ cho 10 người phải không ạ, tôi xin tiếp nhận yêu cầu.)", ["keigo", "kenjougo"]),
    ("存じる", "ぞんじる", "Nghĩ, biết (Khiêm nhường ngữ của 思う・知る) [Hán Việt: TỒN - Động từ nhóm 2]", "ご期待に添えるよう全力を尽くす所存でございますと存じます。 (Tôi nghĩ rằng chúng tôi sẽ dốc toàn lực để đáp ứng kỳ vọng của ngài.)", ["keigo", "kenjougo"]),
    ("お目にかかる", "おめにかかる", "Gặp gỡ (Khiêm nhường ngữ của 会う) [Hán Việt: MỤC - Cụm động từ]", "来週の展示会で皆様にお目にかかれるのを楽しみにしております。 (Tôi rất mong chờ được gặp gỡ quý vị tại buổi triển lãm tuần tới.)", ["keigo", "kenjougo"]),
    ("差し上げる", "さしあげる", "Biếu, tặng, gửi (Khiêm nhường ngữ của あげる) [Hán Việt: SAI THƯỢNG - Động từ nhóm 2]", "後ほど確認のメールを差し上げます。 (Lát nữa tôi xin phép gửi email xác nhận cho ngài.)", ["keigo", "kenjougo"]),
    ("頂戴する", "ちょうだいする", "Xin nhận, lĩnh nhận (Khiêm nhường ngữ của もらう) [Hán Việt: ĐỈNH ĐÁI - Động từ nhóm 3]", "お名刺を１枚頂戴してもよろしいでしょうか。 (Tôi xin phép nhận một tấm danh thiếp của ngài có được không ạ?)", ["keigo", "kenjougo"]),
    ("拝聴する", "はいちょうする", "Lắng nghe bài phát biểu (Khiêm nhường ngữ của 聞く) [Hán Việt: BÁI THÍNH - Động từ nhóm 3]", "会長の興味深いご講演を熱心に拝聴いたしました。 (Tôi đã chăm chú lắng nghe bài diễn thuyết đầy thú vị của Chủ tịch.)", ["keigo", "kenjougo"]),
    ("承る", "うけたまわる", "Tiếp nhận, vâng lệnh, nghe (Khiêm nhường ngữ của 引き受ける・聞く) [Hán Việt: THỪA - Động từ nhóm 1]", "ご注文の内容は私、田中が確かに承りました。 (Nội dung đơn đặt hàng của quý khách đã được tôi là Tanaka tiếp nhận đầy đủ.)", ["keigo", "kenjougo"]),

    # Subtopic 2: Văn hóa chào hỏi (Aisatsu) & Viết Email thương mại (22)
    ("貴社", "きしゃ", "Quý công ty (Dùng trong văn viết và email thương mại) [Hán Việt: QUÝ XÃ - Danh từ]", "貴社のますますのご発展を心よりお祈り申し上げます。 (Tôi xin chân thành chúc quý công ty ngày càng phát triển thịnh vượng.)", ["bjt", "email"]),
    ("御社", "おんしゃ", "Quý công ty (Dùng trong văn nói, phỏng vấn và đàm phán) [Hán Việt: NGỰ XÃ - Danh từ]", "御社の製品開発に対する姿勢に深く感銘を受けました。 (Tôi vô cùng ấn tượng trước thái độ nghiên cứu phát triển sản phẩm của quý công ty.)", ["bjt", "office"]),
    ("弊社", "へいしゃ", "Công ty chúng tôi (Khiêm nhường ngữ khi giao dịch với đối tác) [Hán Việt: TỆ XÃ - Danh từ]", "弊社の新しいサービスについてご説明させていただきます。 (Tôi xin phép được giải thích về dịch vụ mới của công ty chúng tôi.)", ["bjt", "office"]),
    ("当社", "とうしゃ", "Công ty chúng tôi (Cách xưng hô trang trọng trung tính) [Hán Việt: ĐƯƠNG XÃ - Danh từ]", "当社の品質管理基準は業界でもトップクラスです。 (Tiêu chuẩn quản lý chất lượng của công ty chúng tôi thuộc hàng đầu trong ngành.)", ["bjt", "office"]),
    ("お疲れ様です", "おつかれさまです", "Anh/chị đã vất vả rồi (Câu chào chuẩn mực nơi công sở) [Hán Việt: BÌ DẠNG - Cụm giao tiếp]", "お疲れ様です、午後の会議の資料を共有いたします。 (Chào anh/chị, tôi xin chia sẻ tài liệu cho cuộc họp chiều nay.)", ["bjt", "aisatsu"]),
    ("お世話になっております", "おせわになっております", "Cảm ơn vì luôn giúp đỡ chúng tôi (Câu mở đầu email/điện thoại thương mại) [Hán Việt: THẾ THOẠI - Cụm giao tiếp]", "いつも大変お世話になっております、アルファ社のリンです。 (Cảm ơn quý vị vì đã luôn quan tâm giúp đỡ, tôi là Linh từ công ty Alpha.)", ["bjt", "aisatsu"]),
    ("ご苦労様です", "ごくろうさまです", "Cảm ơn vì đã làm việc vất vả (Câu cấp trên nói với cấp dưới) [Hán Việt: KHỔ LAO DẠNG - Cụm giao tiếp]", "長時間の出張、本当にご苦労様でした。 (Chuyến công tác dài ngày vừa qua, cậu thực sự đã vất vả rồi.)", ["bjt", "aisatsu"]),
    ("お先に失礼します", "おさきにしつれいします", "Tôi xin phép về trước (Câu chào khi tan làm trước đồng nghiệp) [Hán Việt: TIÊN THẤT LỄ - Cụm giao tiếp]", "本日の業務が終わりましたので、お先に失礼します。 (Công việc hôm nay đã hoàn tất nên tôi xin phép về trước ạ.)", ["bjt", "aisatsu"]),
    ("ご無沙汰しております", "ごぶさたしております", "Đã lâu không liên lạc với ngài (Lời chào hỏi sau thời gian dài) [Hán Việt: VÔ SA THẢI - Cụm giao tiếp]", "大変ご無沙汰しておりますが、お変わりございませんか。 (Đã lâu không liên lạc với ngài, không rõ dạo này ngài vẫn khỏe chứ ạ?)", ["bjt", "aisatsu"]),
    ("取り急ぎ", "とりいそぎ", "Trước mắt, phản hồi nhanh (Dùng ở cuối email báo tin ngắn gọn) [Hán Việt: THỦ CẤP - Phó từ]", "取り急ぎ、資料受領のご連絡まで申し上げます。 (Trước mắt tôi xin gửi thông báo nhanh rằng đã nhận được tài liệu.)", ["bjt", "email"]),
    ("敬具", "けいぐ", "Kính thư (Từ kết thúc thư thương mại tương ứng với 拝啓) [Hán Việt: KÍNH CỤ - Danh từ]", "まずは書中をもちまして御礼申し上げます。敬具 (Trước hết tôi xin gửi lời cảm ơn qua thư này. Kính thư.)", ["bjt", "email"]),
    ("拝啓", "はいけい", "Kính gửi (Từ mở đầu thư tín thương mại trang trọng) [Hán Việt: BÁI KHẢI - Danh từ]", "拝啓、新緑の候、貴社におかれましては益々ご清栄のこととお慶び申し上げます。 (Kính gửi quý công ty, nhân tiết trời đầu hạ xanh tươi, xin chúc mừng quý công ty ngày càng thịnh vượng.)", ["bjt", "email"]),
    ("各位", "かくい", "Kính gửi các vị / Toàn thể quý vị [Hán Việt: CÁC VỊ - Danh từ]", "関係者各位へ来週のシステムメンテナンスについて通知します。 (Tôi xin thông báo tới toàn thể các vị liên quan về đợt bảo trì hệ thống tuần sau.)", ["bjt", "email"]),
    ("ご査収", "ごさしゅう", "Xin hãy kiểm tra và nhận lấy (Dùng khi gửi tài liệu/đính kèm) [Hán Việt: TRA THU - Danh từ]", "見積書を添付いたしますので、ご査収のほどよろしくお願いいたします。 (Tôi xin đính kèm bảng báo giá, kính mong ngài kiểm tra và xác nhận.)", ["bjt", "email"]),
    ("ご自愛", "ごじあい", "Xin hãy giữ gìn sức khỏe (Lời chúc cuối thư thương mại) [Hán Việt: TỰ ÁI - Danh từ]", "寒さ厳しき折、どうぞご自愛くださいませ。 (Giữa tiết trời giá lạnh khắc nghiệt này, kính mong ngài hãy giữ gìn sức khỏe.)", ["bjt", "email"]),
    ("略儀ながら", "りゃくぎながら", "Tuy có phần giản lược (Khi gửi email thay vì gặp mặt trực tiếp) [Hán Việt: LƯỢC NGHI - Cụm từ]", "略儀ながら、まずはメールにてお礼申し上げます。 (Tuy có phần giản lược, trước hết tôi xin phép được gửi lời cảm ơn qua email.)", ["bjt", "email"]),
    ("追って", "おって", "Sau đó, sẽ thông báo bổ sung sau [Hán Việt: TRUY - Phó từ]", "会場の詳細につきましては、追ってご連絡いたします。 (Về chi tiết hội trường, tôi xin phép liên lạc thông báo sau.)", ["bjt", "email"]),
    ("念のため", "ねんのため", "Để chắc chắn, cẩn tắc vô áy náy [Hán Việt: NIỆM - Cụm phó từ]", "念のため、明日の集合時間をもう一度確認させてください。 (Để cho chắc chắn, xin cho phép tôi xác nhận lại một lần nữa thời gian tập trung ngày mai.)", ["bjt", "email"]),
    ("悪しからず", "あしからず", "Mong quý vị thông cảm và đừng hiểu lầm [Cụm phó từ]", "ご希望に添いかねますこと、悪しからずご了承ください。 (Việc không thể đáp ứng nguyện vọng của ngài, kính mong ngài lượng thứ và thông cảm.)", ["bjt", "email"]),
    ("幸甚", "こうじん", "Vô cùng vinh hạnh và may mắn [Hán Việt: HẠNH THẬM - Danh từ]", "ご多忙中恐れ入りますが、ご返信いただければ幸甚に存じます。 (Xin lỗi vì làm phiền lúc ngài bận rộn, nhưng nếu nhận được hồi âm của ngài thì chúng tôi vô cùng vinh hạnh.)", ["bjt", "email"]),
    ("ご清栄", "ごせいえい", "Sự thịnh vượng và phát đạt của quý đối tác [Hán Việt: THANH VINH - Danh từ]", "貴社におかれましては、ますますご清栄のこととお慶び申し上げます。 (Chúng tôi vô cùng vui mừng khi thấy quý công ty ngày càng phát đạt thịnh vượng.)", ["bjt", "email"]),
    ("ご健勝", "ごけんしょう", "Sự dồi dào sức khỏe và bình an của quý vị [Hán Việt: KIỆN THẮNG - Danh từ]", "皆様のご健勝とご多幸を心よりお祈りいたします。 (Tôi xin chân thành cầu chúc toàn thể quý vị luôn dồi dào sức khỏe và nhiều hạnh phúc.)", ["bjt", "email"]),

    # Subtopic 3: Từ đệm lịch sự (Kushon Kotoba) & Tiếp khách (22)
    ("恐れ入りますが", "おそれいりますが", "Xin thứ lỗi vì làm phiền nhưng... (Từ đệm mở đầu lời nhờ vả) [Hán Việt: KHỦNG NHẬP - Cụm từ đệm]", "恐れ入りますが、お名前と電話番号をもう一度お伺いできますか。 (Xin thứ lỗi vì làm phiền, nhưng tôi có thể hỏi lại tên và số điện thoại của ngài được không ạ?)", ["keigo", "cushion-words"]),
    ("恐縮ですが", "きょうしゅくですが", "Rất lấy làm ngại quá nhưng... (Từ đệm lịch sự khi nhờ vả hoặc từ chối) [Hán Việt: KHỦNG SÚC - Cụm từ đệm]", "大変恐縮ですが、今回の件は見送らせていただきます。 (Thật lấy làm ngại quá, nhưng về việc lần này chúng tôi xin phép được tạm gác lại.)", ["keigo", "cushion-words"]),
    ("差し支えなければ", "さしつかえなければ", "Nếu không có gì bất tiện thì... [Hán Việt: SAI CHI - Cụm từ đệm]", "もし差し支えなければ、理由をお聞かせいただけますでしょうか。 (Nếu không có gì bất tiện, ngài có thể cho chúng tôi biết lý do được không ạ?)", ["keigo", "cushion-words"]),
    ("お手数をおかけしますが", "おてすうをおかけしますが", "Xin lỗi vì làm mất công của ngài nhưng... [Hán Việt: THỦ SỐ - Cụm từ đệm]", "お手数をおかけしますが、こちらの書類にご署名をお願いいたします。 (Xin lỗi vì làm phiền ngài, nhưng mong ngài vui lòng ký tên vào tài liệu này ạ.)", ["keigo", "cushion-words"]),
    ("申し上げにくいのですが", "もうしあげにくいのですが", "Thật khó mở lời thưa chuyện này nhưng... [Hán Việt: THÂN THƯỢNG - Cụm từ đệm]", "大変申し上げにくいのですが、在庫がすべて切れております。 (Thật khó mở lời thưa chuyện này, nhưng hiện tại toàn bộ hàng trong kho đã hết sạch ạ.)", ["keigo", "cushion-words"]),
    ("ご多忙中", "ごたぼうちゅう", "Giữa lúc ngài đang vô cùng bận rộn [Hán Việt: ĐA MANG TRUNG - Danh từ]", "ご多忙中にもかかわらず、会議にご出席いただきありがとうございます。 (Dù đang vô cùng bận rộn nhưng ngài vẫn tham dự cuộc họp, chúng tôi xin chân thành cảm ơn.)", ["keigo", "cushion-words"]),
    ("お心遣い", "おこころづかい", "Sự quan tâm chu đáo của ngài [Hán Việt: TÂM KHIỂN - Danh từ]", "温かいお心遣いに感謝申し上げます。 (Tôi xin chân thành cảm ơn sự quan tâm ấm áp và chu đáo của ngài.)", ["keigo", "hospitality"]),
    ("お気遣い", "おきづかい", "Sự bận tâm, lo lắng chu đáo [Hán Việt: KHÍ KHIỂN - Danh từ]", "どうぞお気遣いなく、お楽になさってください。 (Xin ngài đừng bận tâm khách sáo, hãy cứ thoải mái ạ.)", ["keigo", "hospitality"]),
    ("あいにく", "あいにく", "Thật không may, đáng tiếc là (Dùng khi từ chối khéo) [Phó từ]", "あいにく部長の山田はただいま外出しております。 (Thật không may là Trưởng phòng Yamada của chúng tôi hiện đang ra ngoài rồi ạ.)", ["keigo", "cushion-words"]),
    ("ご期待に添えず", "ごきたいにそえず", "Không thể đáp ứng được kỳ vọng của quý vị [Hán Việt: KỲ ĐÃI THIÊM - Cụm từ]", "誠に残念ながら、今回はご期待に添えず申し訳ございません。 (Thực sự rất đáng tiếc, lần này không thể đáp ứng được kỳ vọng của ngài, chúng tôi thành thật xin lỗi.)", ["keigo", "cushion-words"]),
    ("いたしかねます", "いたしかねます", "Chúng tôi e là không thể thực hiện được (Cách từ chối lịch sự) [Hán Việt: TRÍ - Cụm động từ]", "これ以上の値引きはいたしかねますので、何卒ご理解ください。 (Chúng tôi e là không thể giảm giá thêm được nữa, kính mong ngài thông cảm.)", ["keigo", "cushion-words"]),
    ("わかりかねます", "わかりかねます", "Tôi e là không nắm rõ vấn đề này (Thay cho わかりません) [Cụm động từ]", "私ではわかりかねますので、担当者に確認して折り返します。 (Tôi e là mình không nắm rõ việc này, để tôi xác nhận với người phụ trách rồi gọi lại cho ngài.)", ["keigo", "cushion-words"]),
    ("ご足労", "ごそくろう", "Sự cất công đi lại của quý khách [Hán Việt: TÚC LAO - Danh từ]", "本日は遠方よりご足労いただき、誠にありがとうございます。 (Hôm nay ngài đã cất công đi từ nơi xa đến, chúng tôi xin chân thành cảm ơn.)", ["keigo", "hospitality"]),
    ("応接室", "おうせつしつ", "Phòng tiếp khách tại công ty [Hán Việt: ỨNG TIẾP THẤT - Danh từ]", "お客様を３階の応接室へご案内してください。 (Xin hãy hướng dẫn khách hàng lên phòng tiếp khách ở tầng 3.)", ["bjt", "hospitality"]),
    ("上座", "かみざ", "Chỗ ngồi danh dự dành cho khách quý hoặc cấp trên [Hán Việt: THƯỢNG TỌA - Danh từ]", "入り口から最も遠い奥の席が上座にあたります。 (Ghế ở phía sâu bên trong xa cửa ra vào nhất chính là chỗ ngồi danh dự.)", ["bjt", "hospitality"]),
    ("下座", "しもざ", "Chỗ ngồi phía dưới dành cho chủ nhà hoặc cấp dưới [Hán Việt: HẠ TỌA - Danh từ]", "新入社員はドアに一番近い下座に座るのがマナーです。 (Nhân viên mới ngồi ở ghế phía dưới gần cửa ra vào nhất là quy tắc ứng xử chuẩn mực.)", ["bjt", "hospitality"]),
    ("名刺交換", "めいしこうかん", "Trao đổi danh thiếp theo nghi thức thương mại [Hán Việt: DANH THÍCH GIAO HOÁN - Danh từ]", "商談の前に、立ったまま両手で丁寧に名刺交換を行います。 (Trước buổi đàm phán, hai bên đứng trao đổi danh thiếp cẩn thận bằng hai tay.)", ["bjt", "hospitality"]),
    ("手土産", "てみやげ", "Quà biếu mang theo khi đến thăm đối tác [Hán Việt: THỦ THỔ SẢN - Danh từ]", "挨拶回りの際に、地元の銘菓を手土産として持参しました。 (Khi đi chào hỏi đối tác, tôi đã mang theo bánh ngọt đặc sản địa phương làm quà biếu.)", ["bjt", "hospitality"]),
    ("お見送り", "おみおくり", "Tiễn khách ra về (Đến tận thang máy hoặc cổng) [Hán Việt: KIẾN TỐNG - Danh từ]", "商談が終わった後は、エレベーターの前までお見送りをします。 (Sau khi buổi đàm phán kết thúc, chúng ta sẽ tiễn khách ra tận trước cửa thang máy.)", ["bjt", "hospitality"]),
    ("お出迎え", "おでむかえ", "Đón tiếp khách hàng tại sảnh hoặc sân bay [Hán Việt: XUẤT NGHÊNH - Danh từ]", "重要なお客様のお出迎えのため、１０分前にロビーで待機します。 (Để đón tiếp vị khách quan trọng, tôi đứng chờ sẵn ở sảnh trước 10 phút.)", ["bjt", "hospitality"]),
    ("不手際", "ふてぎわ", "Sự thiếu sót, xử lý vụng về từ phía mình [Hán Việt: BẤT THỦ TẾ - Danh từ]", "私どもの不手際によりご迷惑をおかけし、深くお詫び申し上げます。 (Do sự thiếu sót của chúng tôi mà đã gây phiền hà cho ngài, tôi xin cúi đầu tạ lỗi.)", ["bjt", "cushion-words"]),
    ("ご容赦", "ごようしゃ", "Sự lượng thứ, tha thứ cho thiếu sót [Hán Việt: DUNG XÁ - Danh từ]", "行き届かない点も多々あるかと存じますが、何卒ご容赦ください。 (Chắc hẳn vẫn còn nhiều điểm chưa chu toàn, kính mong quý vị rộng lòng lượng thứ.)", ["bjt", "cushion-words"]),

    # Subtopic 4: Họp hành, Báo cáo & Đàm phán hợp đồng (22)
    ("稟議書", "りんぎしょ", "Tờ trình xin phê duyệt nội bộ trong công ty Nhật [Hán Việt: BẨM NGHỊ THƯ - Danh từ]", "新規設備の導入に向けて、現在稟議書を回覧しております。 (Để đưa thiết bị mới vào sử dụng, hiện tại chúng tôi đang luân chuyển tờ trình xin phê duyệt.)", ["bjt", "office"]),
    ("決裁", "けっさい", "Phê duyệt quyết định cuối cùng của cấp có thẩm quyền [Hán Việt: QUYẾT TÀI - Danh từ]", "この予算案は取締役会の決裁を得る必要があります。 (Phương án ngân sách này cần phải nhận được sự phê duyệt của Hội đồng quản trị.)", ["bjt", "office"]),
    ("承認", "しょうにん", "Chấp thuận, phê chuẩn chính thức [Hán Việt: THỪA NHẬN - Danh từ]", "課長から出張旅費の精算について承認をもらいました。 (Tôi đã nhận được sự phê chuẩn của Trưởng bộ phận về việc quyết toán công tác phí.)", ["bjt", "office"]),
    ("議事録", "ぎじろく", "Biên bản cuộc họp [Hán Việt: NGHỊ SỰ LỤC - Danh từ]", "会議終了後、速やかに議事録を作成して参加者全員に共有してください。 (Sau khi cuộc họp kết thúc, hãy nhanh chóng lập biên bản cuộc họp và chia sẻ cho toàn bộ người tham gia.)", ["bjt", "office"]),
    ("議題", "ぎだい", "Chủ đề thảo luận, chương trình nghị sự [Hán Việt: NGHỊ ĐỀ - Danh từ]", "本日の定例会議の主な議題は来期の販売戦略です。 (Chủ đề thảo luận chính của cuộc họp định kỳ hôm nay là chiến lược bán hàng kỳ tới.)", ["bjt", "office"]),
    ("見積書", "みつもりしょ", "Bảng báo giá chi tiết [Hán Việt: KIẾN TÍCH THƯ - Danh từ]", "３社から相見積もりを取って、見積書の内容を比較検討しました。 (Chúng tôi đã lấy báo giá cạnh tranh từ 3 công ty và so sánh xem xét nội dung các bảng báo giá.)", ["bjt", "business"]),
    ("発注書", "はっちゅうしょ", "Đơn đặt hàng gửi cho nhà cung cấp [Hán Việt: PHÁT CHÚ THƯ - Danh từ]", "条件が合意に達しましたので、本日中に発注書を発行いたします。 (Vì các điều kiện đã đạt được thỏa thuận nên chúng tôi sẽ phát hành đơn đặt hàng ngay trong hôm nay.)", ["bjt", "business"]),
    ("納品書", "のうひんしょ", "Phiếu giao hàng [Hán Việt: NẠP PHẨM THƯ - Danh từ]", "届いた商品の数量が納品書と一致しているか確認しました。 (Tôi đã kiểm tra xem số lượng hàng hóa giao đến có khớp với phiếu giao hàng hay không.)", ["bjt", "business"]),
    ("請求書", "せいきゅうしょ", "Hóa đơn yêu cầu thanh toán [Hán Việt: THỈNH CẦU THƯ - Danh từ]", "月末締め翌月末払いで請求書を郵送いたします。 (Chúng tôi sẽ gửi hóa đơn thanh toán qua bưu điện theo hình thức chốt sổ cuối tháng và thanh toán vào cuối tháng kế tiếp.)", ["bjt", "business"]),
    ("取引先", "とりひきさき", "Đối tác kinh doanh, khách hàng giao dịch [Hán Việt: THỦ DẪN TIÊN - Danh từ]", "長年の信頼関係がある取引先と新規契約を結びました。 (Chúng tôi đã ký hợp đồng mới với đối tác kinh doanh có mối quan hệ tin cậy lâu năm.)", ["bjt", "business"]),
    ("納期", "のうき", "Thời hạn bàn giao hàng hóa hoặc sản phẩm [Hán Việt: NẠP KỲ - Danh từ]", "いかなる事情があっても、お客様との納期は厳守しなければなりません。 (Dù có bất kỳ lý do gì đi nữa cũng phải tuân thủ nghiêm ngặt thời hạn giao hàng với khách.)", ["bjt", "business"]),
    ("打ち合わせ", "うちあわせ", "Cuộc họp bàn bạc công việc, trao đổi trước [Hán Việt: ĐẢ HỢP - Danh từ]", "プレゼンの前にチーム内で最終的な打ち合わせを行いました。 (Trước buổi thuyết trình, chúng tôi đã tổ chức cuộc họp trao đổi chốt lần cuối trong nhóm.)", ["bjt", "office"]),
    ("根回し", "ねまわし", "Vận động hành lang, trao đổi lấy sự đồng thuận trước cuộc họp [Hán Việt: CĂN HỒI - Danh từ]", "重要な企画を通すために、各部署の責任者へ事前に根回しをしておきました。 (Để thông qua dự án quan trọng, tôi đã trao đổi lấy sự đồng thuận trước với người phụ trách các bộ phận.)", ["bjt", "office"]),
    ("報連相", "ほうれんそう", "Nguyên tắc Báo cáo - Liên lạc - Thảo luận trong công sở Nhật [Hán Việt: BÁO LIÊN TƯƠNG - Danh từ]", "トラブルが発生した際こそ、迅速な報連相が求められます。 (Chính vào lúc phát sinh sự cố thì nguyên tắc Báo cáo - Liên lạc - Thảo luận nhanh chóng càng được đòi hỏi cao.)", ["bjt", "office"]),
    ("進捗", "しんちょく", "Tiến độ thực hiện công việc [Hán Việt: TIẾN TRỆ - Danh từ]", "プロジェクトの現在の進捗状況についてご報告いたします。 (Tôi xin phép báo cáo về tình hình tiến độ hiện tại của dự án.)", ["bjt", "office"]),
    ("締結", "ていけつ", "Ký kết hợp đồng hoặc hiệp định chính thức [Hán Việt: ĐẾ KẾT - Danh từ]", "両社間で秘密保持契約を正式に締結いたしました。 (Hai công ty đã chính thức ký kết hợp đồng bảo mật thông tin.)", ["bjt", "business"]),
    ("折り合い", "おりあい", "Sự thỏa thuận, điểm dung hòa lợi ích giữa hai bên [Hán Việt: CHIẾT HỢP - Danh từ]", "価格条件についてようやく先方と折り合いがつきました。 (Về điều kiện giá cả, cuối cùng chúng tôi cũng đã tìm được tiếng nói chung với phía đối tác.)", ["bjt", "business"]),
    ("検討", "けんとう", "Xem xét, thảo luận nghiên cứu kỹ lưỡng [Hán Việt: KIỂM THẢO - Danh từ]", "ご提案いただいた内容につきまして、社内で前向きに検討いたします。 (Về nội dung ngài đã đề xuất, chúng tôi sẽ xem xét một cách tích cực trong nội bộ công ty.)", ["bjt", "business"]),
    ("差し戻し", "さしもどし", "Trả lại hồ sơ để yêu cầu chỉnh sửa hoặc làm lại [Hán Việt: SAI LỆ - Danh từ]", "書類に記入漏れがあったため、経理部から差し戻しされました。 (Do có chỗ điền thiếu trong hồ sơ nên đã bị phòng Kế toán trả lại yêu cầu bổ sung.)", ["bjt", "office"]),
    ("引き継ぎ", "ひきつぎ", "Bàn giao công việc cho người kế nhiệm [Hán Việt: DẪN KẾ - Danh từ]", "異動の前に後任者への業務の引き継ぎを完了させました。 (Trước khi chuyển công tác, tôi đã hoàn tất việc bàn giao nghiệp vụ cho người kế nhiệm.)", ["bjt", "office"]),
    ("順調", "じゅんちょう", "Thuận lợi, suôn sẻ theo đúng kế hoạch [Hán Việt: THUẬN ĐIỀU - Tính từ đuôi な]", "新店舗の開店準備は計画通り順調に進んでおります。 (Công tác chuẩn bị khai trương cửa hàng mới đang tiến triển thuận lợi đúng theo kế hoạch.)", ["bjt", "office"]),
    ("質疑応答", "しつぎおうとう", "Phần hỏi đáp và giải đáp thắc mắc trong cuộc họp hoặc thuyết trình [Hán Việt: CHẤT NGHI ỨNG ĐÁP - Danh từ]", "プレゼンテーションの最後に１５分間の質疑応答の時間を設けております。 (Ở cuối buổi thuyết trình, chúng tôi có dành ra 15 phút cho phần hỏi đáp.)", ["bjt", "office"]),
]

# ==============================================================================
# DECK 12: Tiếng Nhật CNTT & Kỹ Sư Cầu Nối (BrSE / Kỳ Thi IT Passport) (100 cards)
# ==============================================================================
deck_12_raw = [
    # Subtopic 1: Đặc tả yêu cầu & Thiết kế hệ thống (Youken Teigi / Sekkei) (25)
    ("要件定義", "ようけんていぎ", "Định nghĩa yêu cầu (Giai đoạn xác định yêu cầu nghiệp vụ của hệ thống) [Hán Việt: YẾU KIỆN ĐỊNH NGHĨA - Danh từ]", "顧客とのヒアリングを重ねてシステムの要件定義を確定させました。 (Chúng tôi đã nhiều lần phỏng vấn khách hàng để chốt định nghĩa yêu cầu của hệ thống.)", ["brse", "sekkei"]),
    ("基本設計", "きほんせっけい", "Thiết kế cơ bản (Thiết kế giao diện và chức năng nhìn từ phía người dùng) [Hán Việt: CƠ BẢN THIẾT KẾ - Danh từ]", "基本設計のフェーズでは画面レイアウトや帳票の仕様を決定します。 (Ở giai đoạn thiết kế cơ bản, chúng ta quyết định bố cục màn hình và đặc tả biểu mẫu.)", ["brse", "sekkei"]),
    ("詳細設計", "しょうさいせっけい", "Thiết kế chi tiết (Thiết kế cấu trúc bên trong phục vụ lập trình viên) [Hán Việt: TƯỜNG TẾ THIẾT KẾ - Danh từ]", "プログラマーが迷わず実装できるように詳細設計書を記述します。 (Chúng tôi viết tài liệu thiết kế chi tiết để lập trình viên có thể code mà không bị bối rối.)", ["brse", "sekkei"]),
    ("仕様書", "しようしょ", "Tài liệu đặc tả kỹ thuật [Hán Việt: SĨ DẠNG THƯ - Danh từ]", "最新の仕様書に従って新機能のプログラムを作成してください。 (Hãy viết chương trình cho tính năng mới dựa theo tài liệu đặc tả mới nhất.)", ["brse", "sekkei"]),
    ("画面遷移図", "がめんせんいず", "Sơ đồ chuyển đổi màn hình [Hán Việt: HỌA DIỆN THIÊN DI ĐỒ - Danh từ]", "ボタンを押した後の動きは画面遷移図を参照して確認してください。 (Thao tác chuyển tiếp sau khi bấm nút xin hãy tham khảo sơ đồ chuyển đổi màn hình để xác nhận.)", ["brse", "sekkei"]),
    ("業務フロー", "ぎょうむふろー", "Luồng quy trình nghiệp vụ [Hán Việt: NGHIỆP VỤ - Danh từ]", "システム化を行う前に、まず現在の業務フローを整理しました。 (Trước khi tin học hóa, đầu tiên chúng tôi đã hệ thống lại luồng quy trình nghiệp vụ hiện tại.)", ["brse", "sekkei"]),
    ("機能要件", "きのうようけん", "Yêu cầu chức năng của hệ thống [Hán Việt: CƠ NĂNG YẾU KIỆN - Danh từ]", "検索機能や決済処理などはシステムの重要な機能要件です。 (Chức năng tìm kiếm và xử lý thanh toán là những yêu cầu chức năng quan trọng của hệ thống.)", ["it-passport", "sekkei"]),
    ("非機能要件", "ひきのうようけん", "Yêu cầu phi chức năng (Hiệu năng, bảo mật, khả năng mở rộng) [Hán Việt: PHI CƠ NĂNG YẾU KIỆN - Danh từ]", "同時アクセス数やセキュリティ基準などの非機能要件を定義しました。 (Chúng tôi đã định nghĩa các yêu cầu phi chức năng như số lượng truy cập đồng thời và tiêu chuẩn bảo mật.)", ["it-passport", "sekkei"]),
    ("外部設計", "がいぶせっけい", "Thiết kế ngoài (Thiết kế giao diện và tương tác hướng tới người dùng) [Hán Việt: NGOẠI BỘ THIẾT KẾ - Danh từ]", "外部設計ではユーザーから見える画面や操作方法を中心に設計します。 (Trong thiết kế ngoài, chúng tôi tập trung thiết kế màn hình hiển thị và cách thao tác mà người dùng nhìn thấy.)", ["it-passport", "sekkei"]),
    ("内部設計", "ないぶせっけい", "Thiết kế trong (Thiết kế cấu trúc dữ liệu và thuật toán bên trong) [Hán Việt: NỘI BỘ THIẾT KẾ - Danh từ]", "内部設計ではデータベースの物理設計やモジュール分割を行います。 (Trong thiết kế trong, chúng tôi thực hiện thiết kế vật lý cơ sở dữ liệu và chia nhỏ các mô-đun.)", ["it-passport", "sekkei"]),
    ("現行システム", "げんこうしすてむ", "Hệ thống hiện hành đang vận hành [Hán Việt: HIỆN HÀNH - Danh từ]", "現行システムの課題を分析し、次期システムの改善案を提案しました。 (Chúng tôi đã phân tích các vấn đề của hệ thống hiện hành và đề xuất phương án cải tiến cho hệ thống thế hệ mới.)", ["brse", "sekkei"]),
    ("要望", "ようぼう", "Nguyện vọng, mong muốn từ phía khách hàng [Hán Việt: YẾU VỌNG - Danh từ]", "クライアントからの強い要望により、CSV出力機能を追加しました。 (Do nguyện vọng tha thiết từ phía khách hàng, chúng tôi đã bổ sung tính năng xuất file CSV.)", ["brse", "sekkei"]),
    ("帳票", "ちょうひょう", "Biểu mẫu, chứng từ, báo cáo xuất ra từ hệ thống [Hán Việt: TRƯỚNG PHIẾU - Danh từ]", "月次売上レポートの帳票レイアウトをPDF形式で出力します。 (Hệ thống xuất bố cục biểu mẫu báo cáo doanh thu hàng tháng dưới định dạng PDF.)", ["brse", "sekkei"]),
    ("項目", "こうもく", "Hạng mục, trường dữ liệu trên màn hình hoặc tài liệu [Hán Việt: HẠNG MỤC - Danh từ]", "会員登録画面に入力項目を２つ追加する修正が入りました。 (Có yêu cầu chỉnh sửa thêm 2 trường nhập liệu vào màn hình đăng ký thành viên.)", ["brse", "sekkei"]),
    ("入力チェック", "にゅうりょくちぇっく", "Kiểm tra tính hợp lệ của dữ liệu đầu vào (Validation) [Hán Việt: NHẬP LỰC - Danh từ]", "メールアドレスの形式が正しいかフロントエンドで入力チェックを行います。 (Hệ thống thực hiện kiểm tra dữ liệu đầu vào ở phía frontend xem định dạng địa chỉ email có hợp lệ không.)", ["brse", "sekkei"]),
    ("初期表示", "しょきひょうじ", "Hiển thị mặc định ban đầu khi mở màn hình [Hán Việt: SƠ KỲ HIỂN THỊ - Danh từ]", "画面の初期表示では、当日の日付が自動的にセットされます。 (Ở trạng thái hiển thị mặc định ban đầu của màn hình, ngày hiện tại sẽ được thiết lập tự động.)", ["brse", "sekkei"]),
    ("必須項目", "ひっすこうもく", "Trường thông tin bắt buộc phải nhập [Hán Việt: TẤT TU HẠNG MỤC - Danh từ]", "必須項目が未入力の場合はエラーメッセージを表示してください。 (Trường hợp mục bắt buộc chưa được nhập, xin hãy hiển thị thông báo lỗi.)", ["brse", "sekkei"]),
    ("拡張性", "かくちょうせい", "Khả năng mở rộng của hệ thống (Scalability) [Hán Việt: KHUẾCH TRƯƠNG TÍNH - Danh từ]", "将来のユーザー増加を見据えて拡張性の高いアーキテクチャを採用しました。 (Hướng tới sự gia tăng người dùng trong tương lai, chúng tôi đã áp dụng kiến trúc có khả năng mở rộng cao.)", ["it-passport", "sekkei"]),
    ("保守性", "ほしゅせい", "Khả năng bảo trì của phần mềm (Maintainability) [Hán Việt: BẢO THỦ TÍNH - Danh từ]", "コードの可読性を高めることで、システムの保守性が向上します。 (Bằng việc nâng cao tính dễ đọc của mã nguồn, khả năng bảo trì của hệ thống sẽ được cải thiện.)", ["it-passport", "sekkei"]),
    ("互換性", "ごかんせい", "Tính tương thích giữa các hệ thống hoặc trình duyệt [Hán Việt: HỖ HOÁN TÍNH - Danh từ]", "旧バージョンのデータとの互換性を保つように設計されています。 (Hệ thống được thiết kế để đảm bảo tính tương thích với dữ liệu của phiên bản cũ.)", ["it-passport", "sekkei"]),
    ("可用性", "かようせい", "Tính sẵn sàng hoạt động liên tục của hệ thống (Availability) [Hán Việt: KHẢ DỤNG TÍNH - Danh từ]", "サーバーを二重化することでシステム全体の可用性を高めました。 (Nhờ thiết lập máy chủ dự phòng kép, chúng tôi đã nâng cao tính sẵn sàng của toàn hệ thống.)", ["it-passport", "sekkei"]),
    ("信頼性", "しんらいせい", "Độ tin cậy và ổn định của hệ thống (Reliability) [Hán Việt: TÍN LẠI TÍNH - Danh từ]", "金融機関のシステムには極めて高い信頼性が求められます。 (Hệ thống của các tổ chức tài chính đòi hỏi độ tin cậy ở mức cực kỳ cao.)", ["it-passport", "sekkei"]),
    ("処理速度", "しょりそくど", "Tốc độ xử lý tác vụ của hệ thống [Hán Việt: XỬ LÝ TỐC ĐỘ - Danh từ]", "インデックスを追加した結果、検索クエリの処理速度が劇的に改善しました。 (Kết quả của việc thêm chỉ mục là tốc độ xử lý câu truy vấn tìm kiếm đã cải thiện ngoạn mục.)", ["it-passport", "sekkei"]),
    ("構成図", "こうせいず", "Sơ đồ cấu hình kiến trúc hệ thống [Hán Việt: CẤU THÀNH ĐỒ - Danh từ]", "クラウド環境のネットワーク構成図を最新の状態に更新しました。 (Tôi đã cập nhật sơ đồ cấu hình mạng trên môi trường đám mây sang trạng thái mới nhất.)", ["brse", "sekkei"]),
    ("整合性", "せいごうせい", "Tính nhất quán, toàn vẹn của dữ liệu hoặc tài liệu [Hán Việt: CHỈNH HỢP TÍNH - Danh từ]", "仕様書とソースコードの間に整合性が取れているか確認します。 (Chúng tôi kiểm tra xem có đảm bảo tính nhất quán giữa tài liệu đặc tả và mã nguồn hay không.)", ["brse", "sekkei"]),

    # Subtopic 2: Lập trình, Kiểm thử & Triển khai (Jissou / Tesuto / Ikou) (25)
    ("実装", "じっそう", "Hiện thực hóa, lập trình tính năng (Implementation / Coding) [Hán Việt: THỰC TRANG - Danh từ]", "ログイン画面の認証ロジックの実装が完了しました。 (Việc lập trình logic xác thực cho màn hình đăng nhập đã hoàn tất.)", ["brse", "software"]),
    ("単体テスト", "たんたいてすと", "Kiểm thử đơn vị (Unit Test) [Hán Việt: ĐƠN THỂ - Danh từ]", "各モジュールが仕様通りに動くか単体テストを実施しました。 (Chúng tôi đã thực hiện kiểm thử đơn vị để xem từng mô-đun có chạy đúng đặc tả hay không.)", ["brse", "software"]),
    ("結合テスト", "けつごうてすと", "Kiểm thử tích hợp (Integration Test) [Hán Việt: KẾT HỢP - Danh từ]", "外部APIとの連携が正しく行われるか結合テストで確認します。 (Chúng tôi xác nhận thông qua kiểm thử tích hợp xem việc liên kết với API bên ngoài có hoạt động chính xác không.)", ["brse", "software"]),
    ("総合テスト", "そうごうてすと", "Kiểm thử tổng thể hệ thống (System Test) [Hán Việt: TỔNG HỢP - Danh từ]", "本番と同じ条件で業務シナリオが通るか総合テストを行います。 (Chúng tôi tiến hành kiểm thử tổng thể để xem các kịch bản nghiệp vụ có chạy thông suốt dưới điều kiện giống hệt môi trường thật không.)", ["brse", "software"]),
    ("受入テスト", "うけいれてすと", "Kiểm thử chấp nhận người dùng (UAT - User Acceptance Test) [Hán Việt: THỤ NHẬP - Danh từ]", "来週から顧客側による最終的な受入テストが開始されます。 (Từ tuần sau, giai đoạn kiểm thử chấp nhận cuối cùng từ phía khách hàng sẽ được bắt đầu.)", ["brse", "software"]),
    ("不具合", "ふぐあい", "Lỗi phần mềm, sự cố bất thường (Bug / Defect) [Hán Việt: BẤT CỤ HỢP - Danh từ]", "テスト中に決済処理で重大な不具合が発見されました。 (Trong quá trình kiểm thử đã phát hiện ra một lỗi nghiêm trọng ở khâu xử lý thanh toán.)", ["brse", "software"]),
    ("再現", "さいげん", "Tái hiện lại lỗi để tìm nguyên nhân [Hán Việt: TÁI HIỆN - Danh từ]", "報告されたバグが特定のブラウザでのみ再現することが分かりました。 (Chúng tôi đã phát hiện ra lỗi được báo cáo chỉ tái hiện trên một trình duyệt nhất định.)", ["brse", "software"]),
    ("改修", "かいしゅう", "Chỉnh sửa, nâng cấp cải tiến chương trình [Hán Việt: CẢI TU - Danh từ]", "法改正に伴い、既存の給与計算システムを改修する必要があります。 (Cùng với việc sửa đổi luật, cần phải nâng cấp chỉnh sửa hệ thống tính lương hiện có.)", ["brse", "software"]),
    ("修正", "しゅうせい", "Sửa lỗi trong mã nguồn hoặc tài liệu [Hán Việt: TU CHÍNH - Danh từ]", "レビューで指摘された箇所を修正して再度プルリクエストを出しました。 (Tôi đã sửa lại những chỗ được góp ý trong lúc review và gửi lại Pull Request.)", ["brse", "software"]),
    ("ソースコード", "そーすこーど", "Mã nguồn chương trình (Source code) [Danh từ]", "チームメンバー全員でソースコードの品質レビューを行っています。 (Toàn bộ thành viên trong nhóm đang thực hiện đánh giá chất lượng mã nguồn.)", ["brse", "software"]),
    ("変数", "へんすう", "Biến số trong lập trình (Variable) [Hán Việt: BIẾN SỐ - Danh từ]", "役割がひと目で分かるように、変数には意味のある名前を付けてください。 (Hãy đặt tên có ý nghĩa cho các biến số để chỉ cần nhìn qua là hiểu ngay vai trò của chúng.)", ["it-passport", "software"]),
    ("関数", "かんすう", "Hàm xử lý trong lập trình (Function) [Hán Việt: HÀM SỐ - Danh từ]", "共通の処理は別の関数に切り出して再利用できるようにしました。 (Tôi đã tách các xử lý dùng chung ra thành hàm riêng để có thể tái sử dụng.)", ["it-passport", "software"]),
    ("引数", "ひきすう", "Tham số truyền vào hàm (Argument / Parameter) [Hán Việt: DẪN SỐ - Danh từ]", "この関数はユーザーIDを第一引数として受け取ります。 (Hàm này nhận ID người dùng làm tham số đầu vào thứ nhất.)", ["it-passport", "software"]),
    ("戻り値", "もどりち", "Giá trị trả về của hàm (Return value) [Hán Việt: LỆ TRỊ - Danh từ]", "処理が正常に終了した場合、戻り値として真偽値のTrueを返します。 (Trường hợp xử lý kết thúc bình thường, hàm sẽ trả về giá trị boolean True.)", ["it-passport", "software"]),
    ("例外処理", "れいがいしょり", "Xử lý ngoại lệ khi chạy chương trình (Exception handling) [Hán Việt: LỆ NGOẠI XỬ LÝ - Danh từ]", "ネットワーク切断時にアプリが落ちないよう適切な例外処理を実装しました。 (Tôi đã lập trình xử lý ngoại lệ thích hợp để ứng dụng không bị sập khi mất kết nối mạng.)", ["it-passport", "software"]),
    ("排他制御", "はいたせいぎょ", "Kiểm soát loại trừ tương tranh dữ liệu (Exclusive control / Lock) [Hán Việt: BÀI THA CHẾ NGỰ - Danh từ]", "複数のユーザーが同時に同じ在庫データを更新しないよう排他制御を行います。 (Hệ thống thực hiện kiểm soát loại trừ để nhiều người dùng không cập nhật cùng một dữ liệu tồn kho vào cùng một thời điểm.)", ["it-passport", "software"]),
    ("非同期処理", "ひどうきしょり", "Xử lý bất đồng bộ (Asynchronous processing) [Hán Việt: PHI ĐỒNG KỲ XỬ LÝ - Danh từ]", "大容量ファイルのアップロードは画面が固まらないように非同期処理で行います。 (Việc tải lên tệp dung lượng lớn được thực hiện bằng xử lý bất đồng bộ để màn hình không bị đơ.)", ["it-passport", "software"]),
    ("バッチ処理", "ばっちしょり", "Xử lý hàng loạt theo lịch định kỳ (Batch processing) [Hán Việt: XỬ LÝ - Danh từ]", "毎日深夜２時に売上データを集計するバッチ処理が自動実行されます。 (Tiến trình xử lý hàng loạt tổng hợp dữ liệu doanh thu được tự động thực thi vào 2 giờ sáng mỗi ngày.)", ["it-passport", "software"]),
    ("本番環境", "ほんばんかんきょう", "Môi trường thực tế đang chạy dịch vụ (Production environment) [Hán Việt: BẢN PHIÊN HOÀN CẢNH - Danh từ]", "十分な検証を行ってから新機能を本番環境へデプロイします。 (Sau khi kiểm chứng đầy đủ, chúng tôi mới triển khai tính năng mới lên môi trường thực tế.)", ["brse", "software"]),
    ("検証環境", "けんしょうかんきょう", "Môi trường kiểm thử, xác minh (Staging / Testing environment) [Hán Việt: KIỂM CHỨNG HOÀN CẢNH - Danh từ]", "まずは検証環境に反映して、お客様に動作を確認していただきます。 (Trước hết chúng tôi cập nhật lên môi trường kiểm thử để khách hàng xác nhận hoạt động.)", ["brse", "software"]),
    ("開発環境", "かいはつかんきょう", "Môi trường phát triển dành cho lập trình viên (Development environment) [Hán Việt: KHAI PHÁT HOÀN CẢNH - Danh từ]", "新入社員のパソコンにローカル開発環境を構築しました。 (Tôi đã cài đặt môi trường phát triển cục bộ trên máy tính của nhân viên mới.)", ["brse", "software"]),
    ("データ移行", "でーたいこう", "Chuyển đổi dữ liệu từ hệ thống cũ sang hệ thống mới (Data migration) [Hán Việt: DI HÀNH - Danh từ]", "システム切り替えの週末に旧データベースからデータ移行を実施します。 (Vào cuối tuần chuyển giao hệ thống, chúng tôi sẽ thực hiện chuyển đổi dữ liệu từ cơ sở dữ liệu cũ.)", ["brse", "software"]),
    ("切り戻し", "きりもどし", "Khôi phục hệ thống về phiên bản trước khi triển khai lỗi (Rollback) [Hán Việt: THIẾT LỆ - Danh từ]", "リリース後に重大な障害が発生したため、直ちに切り戻しを行いました。 (Do phát sinh sự cố nghiêm trọng sau khi phát hành nên chúng tôi đã lập tức khôi phục hệ thống về phiên bản trước.)", ["brse", "software"]),
    ("稼働", "かどう", "Vận hành hệ thống thực tế (Go-live / Operation) [Hán Việt: GIÁ ĐỘNG - Danh từ]", "新基幹システムは来月１日より正式に本番稼働を開始します。 (Hệ thống cốt lõi mới sẽ chính thức bắt đầu vận hành thực tế từ ngày mùng 1 tháng sau.)", ["brse", "software"]),
    ("保守運用", "ほしゅうんよう", "Bảo trì và vận hành hệ thống sau khi bàn giao [Hán Việt: BẢO THỦ VẬN DỤNG - Danh từ]", "リリース後もシステムが安定して動くよう保守運用チームが監視を続けます。 (Sau khi phát hành, đội ngũ bảo trì vận hành vẫn tiếp tục giám sát để hệ thống hoạt động ổn định.)", ["brse", "software"]),

    # Subtopic 3: Quản lý dự án, Tiến độ & Hou-Ren-Sou (25)
    ("工数", "こうすう", "Công số, thời gian nhân sự cần để hoàn thành công việc (Man-hour / Man-month) [Hán Việt: CÔNG SỐ - Danh từ]", "この機能を追加するには約５人日の開発工数が必要です。 (Để bổ sung tính năng này cần khoảng 5 ngày công phát triển.)", ["brse", "pm"]),
    ("見積もり", "みつもり", "Ước lượng chi phí và thời gian thực hiện (Estimation) [Hán Việt: KIẾN TÍCH - Danh từ]", "各タスクの難易度を洗い出して開発期間の見積もりを行いました。 (Chúng tôi đã rà soát độ khó của từng tác vụ và thực hiện ước lượng thời gian phát triển.)", ["brse", "pm"]),
    ("進捗管理", "しんちょくかんり", "Quản lý tiến độ dự án [Hán Việt: TIẾN TRỆ QUẢN LÝ - Danh từ]", "毎朝のデイリースクラムでメンバーのタスクの進捗管理を行っています。 (Chúng tôi thực hiện quản lý tiến độ công việc của các thành viên qua buổi họp Daily Scrum mỗi sáng.)", ["brse", "pm"]),
    ("課題管理表", "かだいかんりひょう", "Bảng quản lý các vấn đề phát sinh và Q&A trong dự án (Issue list) [Hán Việt: KHÓA ĐỀ QUẢN LÝ BIỂU - Danh từ]", "仕様に関する疑問点は課題管理表に記入して顧客へ質問します。 (Những điểm thắc mắc về đặc tả được ghi vào bảng quản lý vấn đề để hỏi khách hàng.)", ["brse", "pm"]),
    ("遅延", "ちえん", "Chậm trễ tiến độ so với kế hoạch [Hán Việt: TRÌ DIÊN - Danh từ]", "仕様決定の遅れにより、開発スケジュールに３日間の遅延が生じています。 (Do việc chốt đặc tả bị muộn nên lịch trình phát triển đang bị chậm trễ 3 ngày.)", ["brse", "pm"]),
    ("前倒し", "まえだおし", "Đẩy sớm tiến độ hoàn thành trước thời hạn dự kiến [Hán Việt: TIỀN ĐẢO - Danh từ]", "テスト期間を十分に確保するため、実装フェーズを前倒しで完了させました。 (Để đảm bảo đủ thời gian kiểm thử, chúng tôi đã đẩy sớm tiến độ và hoàn thành giai đoạn lập trình trước hạn.)", ["brse", "pm"]),
    ("仕様変更", "しようへんこう", "Thay đổi đặc tả yêu cầu giữa chừng [Hán Việt: SĨ DẠNG BIẾN CANH - Danh từ]", "開発途中での急な仕様変更は工数と納期に大きく影響します。 (Việc thay đổi đặc tả đột ngột giữa quá trình phát triển sẽ ảnh hưởng lớn đến công số và thời hạn bàn giao.)", ["brse", "pm"]),
    ("影響範囲", "えいきょうはんい", "Phạm vi ảnh hưởng khi sửa lỗi hoặc thay đổi thiết kế [Hán Việt: ẢNH HƯỞNG PHẠM VI - Danh từ]", "データベースのカラムを変更する前に、他機能への影響範囲を調査してください。 (Trước khi thay đổi cột trong cơ sở dữ liệu, hãy điều tra phạm vi ảnh hưởng tới các chức năng khác.)", ["brse", "pm"]),
    ("原因究明", "げんいんきゅうめい", "Điều tra làm rõ nguyên nhân gốc rễ của sự cố [Hán Việt: NGUYÊN NHÂN CỨU MINH - Danh từ]", "サーバーダウンのログを解析し、徹底的な原因究明を行いました。 (Chúng tôi đã phân tích nhật ký lỗi sập máy chủ và điều tra làm rõ nguyên nhân một cách triệt để.)", ["brse", "pm"]),
    ("再発防止策", "さいはつぼうしさく", "Biện pháp phòng ngừa sự cố tái diễn [Hán Việt: TÁI PHÁT PHÒNG CHỈ SÁCH - Danh từ]", "同じミスを繰り返さないよう、具体的な再発防止策を策定しました。 (Để không lặp lại cùng một sai sót, chúng tôi đã xây dựng biện pháp phòng ngừa tái diễn cụ thể.)", ["brse", "pm"]),
    ("暫定対応", "ざんていたいおう", "Xử lý tạm thời để khắc phục sự cố trước mắt (Workaround) [Hán Việt: TẠM ĐỊNH ĐỐI ỨNG - Danh từ]", "まずはサービスを復旧させるため、サーバー再起動による暫定対応を行いました。 (Trước hết để khôi phục dịch vụ, chúng tôi đã thực hiện xử lý tạm thời bằng cách khởi động lại máy chủ.)", ["brse", "pm"]),
    ("恒久対応", "こうきゅうたいおう", "Xử lý triệt để tận gốc nguyên nhân lỗi (Permanent fix) [Hán Việt: HẰNG CỬU ĐỐI ỨNG - Danh từ]", "根本的なバグを修正する恒久対応パッチを来週リリースします。 (Tuần tới chúng tôi sẽ phát hành bản vá xử lý triệt để nhằm sửa tận gốc lỗi phần mềm.)", ["brse", "pm"]),
    ("成果物", "せいかぶつ", "Sản phẩm bàn giao của dự án (Deliverables) [Hán Việt: THÀNH QUẢ VẬT - Danh từ]", "設計書やソースコード、テスト結果報告書などすべての成果物を納品しました。 (Chúng tôi đã bàn giao toàn bộ sản phẩm của dự án bao gồm tài liệu thiết kế, mã nguồn và báo cáo kết quả kiểm thử.)", ["brse", "pm"]),
    ("検収", "けんしゅう", "Nghiệm thu sản phẩm bàn giao từ phía khách hàng [Hán Việt: KIỂM THU - Danh từ]", "顧客による検収が完了し、プロジェクトは無事にクローズしました。 (Việc nghiệm thu từ phía khách hàng đã hoàn tất và dự án đã khép lại suôn sẻ.)", ["brse", "pm"]),
    ("上流工程", "じょうりゅうこうてい", "Công đoạn thượng nguồn (Định nghĩa yêu cầu, thiết kế cơ bản) [Hán Việt: THƯỢNG LƯU CÔNG TRÌNH - Danh từ]", "ブリッジSEは顧客と直接対話して上流工程をまとめる重要な役割を担います。 (Kỹ sư cầu nối đảm nhận vai trò quan trọng là trực tiếp đối thoại với khách hàng để tổng hợp công đoạn thượng nguồn.)", ["brse", "pm"]),
    ("下流工程", "かりゅうこうてい", "Công đoạn hạ nguồn (Lập trình, kiểm thử) [Hán Việt: HẠ LƯU CÔNG TRÌNH - Danh từ]", "設計書が固まった後、オフショア開発チームが下流工程を担当します。 (Sau khi tài liệu thiết kế đã chốt, đội ngũ phát triển offshore sẽ phụ trách công đoạn hạ nguồn.)", ["brse", "pm"]),
    ("要員", "よういん", "Nhân sự tham gia dự án (Resource / Member) [Hán Việt: YẾU VIÊN - Danh từ]", "来月から始まる大型案件に向けて、開発要員を５名増員しました。 (Hướng tới dự án lớn bắt đầu từ tháng sau, chúng tôi đã tăng cường thêm 5 nhân sự phát triển.)", ["brse", "pm"]),
    ("稼働率", "かどうりつ", "Tỷ lệ hoạt động của hệ thống hoặc hiệu suất công việc của nhân sự [Hán Việt: GIÁ ĐỘNG SUẤT - Danh từ]", "システムの年間稼働率９９．９％以上を維持することを目標としています。 (Chúng tôi đặt mục tiêu duy trì tỷ lệ hoạt động hàng năm của hệ thống đạt trên 99,9%.)", ["it-passport", "pm"]),
    ("歩留まり", "ぶどまり", "Tỷ lệ sản phẩm đạt chuẩn không lỗi [Hán Việt: BỘ LƯU - Danh từ]", "自動テストツールを導入したことで、開発の歩留まりが大幅に改善しました。 (Nhờ đưa công cụ kiểm thử tự động vào sử dụng, tỷ lệ đầu ra đạt chuẩn trong phát triển đã cải thiện đáng kể.)", ["it-passport", "pm"]),
    ("優先順位", "ゆうせんじゅんい", "Thứ tự ưu tiên thực hiện công việc (Priority) [Hán Việt: ƯU TIÊN THUẬN VỊ - Danh từ]", "限られた時間の中で、ビジネス価値の高い機能から優先順位をつけて開発します。 (Trong quỹ thời gian hạn hẹp, chúng tôi sắp xếp thứ tự ưu tiên phát triển từ những tính năng có giá trị kinh doanh cao.)", ["brse", "pm"]),
    ("認識合わせ", "にんしきあわせ", "Đồng bộ cách hiểu giữa các bên để tránh lệch yêu cầu [Hán Việt: NHẬN THỨC HỢP - Danh từ]", "着手の前に、仕様の解釈についてチーム全員で認識合わせを行いました。 (Trước khi bắt tay vào làm, toàn bộ nhóm đã tiến hành đồng bộ cách hiểu về diễn giải đặc tả.)", ["brse", "pm"]),
    ("手戻り", "てもどり", "Phải làm lại công việc từ đầu do hiểu sai đặc tả (Rework) [Hán Việt: THỦ LỆ - Danh từ]", "こまめに中間確認を行うことで、大きな手戻りを防ぐことができます。 (Bằng việc thường xuyên xác nhận giữa chừng, chúng ta có thể ngăn ngừa việc phải làm lại từ đầu.)", ["brse", "pm"]),
    ("抜け漏れ", "ぬけもれ", "Thiếu sót, bỏ quên trường hợp trong thiết kế hoặc kiểm thử (Omission) [Hán Việt: BẠT LẬU - Danh từ]", "テストケースに抜け漏れがないか、複数人でクロスチェックを行いました。 (Để các trường hợp kiểm thử không bị thiếu sót, nhiều người đã cùng kiểm tra chéo với nhau.)", ["brse", "pm"]),
    ("属人化", "ぞくじんか", "Tình trạng công việc phụ thuộc vào một cá nhân duy nhất [Hán Việt: THUỘC NHÂN HÓA - Danh từ]", "業務の手順をドキュメント化して、特定の担当者への属人化を解消しました。 (Chúng tôi đã tài liệu hóa quy trình công việc để xóa bỏ tình trạng phụ thuộc vào một cá nhân nhất định.)", ["it-passport", "pm"]),
    ("標準化", "ひょうじゅんか", "Chuẩn hóa quy trình và quy tắc viết mã nguồn [Hán Việt: TIÊU CHUẨN HÓA - Danh từ]", "コーディング規約を定めて開発プロセスの標準化を進めています。 (Chúng tôi đang đặt ra quy ước viết code và thúc đẩy việc chuẩn hóa quy trình phát triển.)", ["it-passport", "pm"]),

    # Subtopic 4: Cơ sở dữ liệu, Mạng & Bảo mật thông tin (Jouhou Security) (25)
    ("情報セキュリティ", "じょうほうせきゅりてぃ", "Bảo mật thông tin (Information Security) [Hán Việt: TÌNH BÁO - Danh từ]", "全社員を対象に情報セキュリティに関する研修を毎年実施しています。 (Hàng năm công ty đều tổ chức đào tạo về bảo mật thông tin cho toàn thể nhân viên.)", ["it-passport", "tech"]),
    ("機密性", "きみつせい", "Tính bảo mật (Chỉ người có quyền mới truy cập được dữ liệu - Confidentiality) [Hán Việt: CƠ MẬT TÍNH - Danh từ]", "アクセス制御を徹底することで、重要データの機密性を確保します。 (Bằng việc kiểm soát truy cập triệt để, chúng tôi đảm bảo tính bảo mật của dữ liệu quan trọng.)", ["it-passport", "tech"]),
    ("完全性", "かんぜんせい", "Tính toàn vẹn dữ liệu không bị sửa đổi trái phép (Integrity) [Hán Việt: HOÀN TOÀN TÍNH - Danh từ]", "デジタル署名を利用することで、通信データの完全性を証明できます。 (Nhờ sử dụng chữ ký số, có thể chứng minh được tính toàn vẹn của dữ liệu truyền thông.)", ["it-passport", "tech"]),
    ("脆弱性", "ぜいじゃくせい", "Lỗ hổng bảo mật trong phần mềm hoặc hệ thống (Vulnerability) [Hán Việt: THỤY NHƯỢC TÍNH - Danh từ]", "OSのセキュリティパッチを適用してシステムの脆弱性を解消しました。 (Chúng tôi đã cập nhật bản vá bảo mật hệ điều hành để khắc phục lỗ hổng bảo mật của hệ thống.)", ["it-passport", "tech"]),
    ("暗号化", "あんごうか", "Mã hóa dữ liệu (Encryption) [Hán Việt: ÁM HIỆU HÓA - Danh từ]", "顧客のパスワードはデータベースに保存する前に必ず暗号化します。 (Mật khẩu của khách hàng nhất định phải được mã hóa trước khi lưu vào cơ sở dữ liệu.)", ["it-passport", "tech"]),
    ("復号", "ふくごう", "Giải mã dữ liệu đã mã hóa (Decryption) [Hán Việt: PHỤC HIỆU - Danh từ]", "受信者は秘密鍵を使って暗号化されたメッセージを復号します。 (Người nhận sử dụng khóa bí mật để giải mã thông điệp đã được mã hóa.)", ["it-passport", "tech"]),
    ("認証", "にんしょう", "Xác thực danh tính người dùng (Authentication) [Hán Việt: NHẬN CHỨNG - Danh từ]", "生体認証を導入してオフィスへの入退室管理を強化しました。 (Chúng tôi đã áp dụng xác thực sinh trắc học để tăng cường quản lý ra vào văn phòng.)", ["it-passport", "tech"]),
    ("権限", "けんげん", "Quyền hạn truy cập và thao tác trên hệ thống (Authorization / Permission) [Hán Việt: QUYỀN HẠN - Danh từ]", "一般ユーザーには管理画面へのアクセス権限が付与されていません。 (Người dùng thông thường không được cấp quyền hạn truy cập vào màn hình quản trị.)", ["it-passport", "tech"]),
    ("個人情報保護", "こじんじょうほうほご", "Bảo vệ thông tin cá nhân [Hán Việt: CÁ NHÂN TÌNH BÁO BẢO HỘ - Danh từ]", "個人情報保護の観点から、テスト環境ではダミーデータを使用します。 (Trên quan điểm bảo vệ thông tin cá nhân, chúng tôi sử dụng dữ liệu giả lập ở môi trường kiểm thử.)", ["it-passport", "tech"]),
    ("情報漏洩", "じょうほうろうえい", "Rò rỉ thông tin mật ra bên ngoài (Data breach / Leak) [Hán Việt: TÌNH BÁO LẬU TIẾT - Danh từ]", "ウイルス感染による顧客データの情報漏洩を未然に防ぎます。 (Chúng tôi ngăn chặn từ trước nguy cơ rò rỉ dữ liệu khách hàng do nhiễm vi-rút.)", ["it-passport", "tech"]),
    ("不正アクセス", "ふせいあくせす", "Truy cập trái phép vào hệ thống mạng [Hán Việt: BẤT CHÍNH - Danh từ]", "ファイアウォールを設置して外部からの不正アクセスを遮断しています。 (Chúng tôi thiết lập tường lửa để chặn đứng các truy cập trái phép từ bên ngoài.)", ["it-passport", "tech"]),
    ("二要素認証", "にようそにんしょう", "Xác thực hai yếu tố (Two-Factor Authentication - 2FA) [Hán Việt: NHỊ YẾU TỐ NHẬN CHỨNG - Danh từ]", "パスワードに加えてSMSコードを入力する二要素認証を有効にしました。 (Tôi đã kích hoạt xác thực hai yếu tố yêu cầu nhập thêm mã SMS bên cạnh mật khẩu.)", ["it-passport", "tech"]),
    ("主キー", "しゅきー", "Khóa chính trong bảng cơ sở dữ liệu (Primary Key) [Hán Việt: CHỦ - Danh từ]", "テーブル内の各レコードを一意に識別するために主キーを設定します。 (Chúng ta thiết lập khóa chính để định danh duy nhất từng bản ghi trong bảng.)", ["it-passport", "tech"]),
    ("外部キー", "がいぶきー", "Khóa ngoại liên kết giữa các bảng (Foreign Key) [Hán Việt: NGOẠI BỘ - Danh từ]", "注文テーブルと顧客テーブルを外部キーで関連付けました。 (Tôi đã liên kết bảng đơn hàng và bảng khách hàng với nhau bằng khóa ngoại.)", ["it-passport", "tech"]),
    ("正規化", "せいきか", "Chuẩn hóa cơ sở dữ liệu để tránh dư thừa (Normalization) [Hán Việt: CHÍNH QUY HÓA - Danh từ]", "データの重複や更新時の不整合を防ぐためにテーブルの正規化を行います。 (Chúng tôi thực hiện chuẩn hóa bảng để ngăn ngừa trùng lặp dữ liệu và bất nhất khi cập nhật.)", ["it-passport", "tech"]),
    ("検索条件", "けんさくじょうけん", "Điều kiện truy vấn tìm kiếm dữ liệu [Hán Việt: KIỂM SÁCH ĐIỀU KIỆN - Danh từ]", "複数の検索条件を組み合わせて目的の顧客データを抽出します。 (Hệ thống kết hợp nhiều điều kiện tìm kiếm để trích xuất dữ liệu khách hàng mục tiêu.)", ["brse", "tech"]),
    ("昇順", "しょうじゅん", "Sắp xếp theo thứ tự tăng dần (Ascending order) [Hán Việt: THĂNG THUẬN - Danh từ]", "検索結果を登録日時の古いものから昇順で一覧表示します。 (Hiển thị danh sách kết quả tìm kiếm theo thứ tự tăng dần từ ngày đăng ký cũ nhất.)", ["it-passport", "tech"]),
    ("降順", "こうじゅん", "Sắp xếp theo thứ tự giảm dần (Descending order) [Hán Việt: GIÁNG THUẬN - Danh từ]", "売上金額の高いものから降順でランキングを出力しました。 (Hệ thống đã xuất bảng xếp hạng theo thứ tự giảm dần từ mức doanh thu cao nhất.)", ["it-passport", "tech"]),
    ("負荷分散", "ふかぶんさん", "Cân bằng tải cho hệ thống máy chủ (Load balancing) [Hán Việt: PHỤ HÀ PHÂN TÁN - Danh từ]", "ロードバランサーを導入して複数のWebサーバーへ負荷分散を行っています。 (Chúng tôi đã đưa bộ cân bằng tải vào sử dụng để phân tán tải cho nhiều máy chủ Web.)", ["it-passport", "tech"]),
    ("冗長化", "じょうちょうか", "Dự phòng hóa hệ thống để tránh gián đoạn khi có sự cố (Redundancy) [Hán Việt: NHŨNG TRƯỜNG HÓA - Danh từ]", "障害発生時にもサービスを継続できるようネットワーク機器を冗長化しました。 (Chúng tôi đã dự phòng hóa thiết bị mạng để vẫn có thể duy trì dịch vụ ngay cả khi xảy ra sự cố.)", ["it-passport", "tech"]),
    ("帯域幅", "たいいきはば", "Băng thông truyền tải mạng (Bandwidth) [Hán Việt: ĐỚI VỰC PHÚC - Danh từ]", "高画質な動画配信には十分なネットワークの帯域幅が必要です。 (Việc phát trực tuyến video độ phân giải cao đòi hỏi băng thông mạng phải đủ lớn.)", ["it-passport", "tech"]),
    ("応答時間", "おうとうじかん", "Thời gian phản hồi của máy chủ (Response time) [Hán Việt: ỨNG ĐÁP THỜI GIAN - Danh từ]", "キャッシュ機能を活用してAPIの応答時間を１秒以内に短縮しました。 (Chúng tôi đã tận dụng tính năng bộ nhớ đệm để rút ngắn thời gian phản hồi của API xuống dưới 1 giây.)", ["it-passport", "tech"]),
    ("仮想化", "かそうか", "Ảo hóa phần cứng máy chủ (Virtualization) [Hán Việt: GIẢ TƯỞNG HÓA - Danh từ]", "サーバーの仮想化技術により、物理機器の台数とコストを削減できました。 (Nhờ công nghệ ảo hóa máy chủ, chúng tôi đã cắt giảm được số lượng thiết bị vật lý và chi phí.)", ["it-passport", "tech"]),
    ("記憶装置", "きおくそうち", "Thiết bị lưu trữ dữ liệu bộ nhớ (Storage device) [Hán Việt: KÝ ỨC TRANG TRÍ - Danh từ]", "読み書きが高速なSSDを補助記憶装置として採用しています。 (Chúng tôi sử dụng ổ cứng SSD có tốc độ đọc ghi cao làm thiết bị lưu trữ phụ trợ.)", ["it-passport", "tech"]),
    ("演算処理", "えんざんしょり", "Xử lý tính toán của bộ vi xử lý [Hán Việt: DIỄN TOÁN XỬ LÝ - Danh từ]", "GPUを活用することでAIモデルの複雑な演算処理を高速化しました。 (Bằng việc tận dụng GPU, chúng tôi đã tăng tốc xử lý tính toán phức tạp của mô hình AI.)", ["it-passport", "tech"]),
]

# ==============================================================================
# DECK 13: Từ Vựng Kỳ Thi Kỹ Năng Đặc Định (Tokutei Ginou) - Nhà Hàng & Chế Biến Thực Phẩm (90 cards)
# ==============================================================================
deck_13_raw = [
    # Subtopic 1: Quản lý vệ sinh an toàn thực phẩm & Ngộ độc (HACCP) (23)
    ("食中毒", "しょくちゅうどく", "Ngộ độc thực phẩm [Hán Việt: THỰC TRÚNG ĐỘC - Danh từ]", "食中毒を予防するための三原則は、菌をつけない・増やさない・やっつけるです。 (Ba nguyên tắc phòng ngừa ngộ độc thực phẩm là: không để nhiễm khuẩn, không để sinh sôi và tiêu diệt vi khuẩn.)", ["tokutei-ginou", "haccp"]),
    ("衛生管理", "えいせいかんり", "Quản lý vệ sinh an toàn thực phẩm [Hán Việt: VỆ SINH QUẢN LÝ - Danh từ]", "毎日の作業前に手洗いと健康状態のチェックを行い、衛生管理を徹底します。 (Trước khi làm việc mỗi ngày đều rửa tay và kiểm tra tình trạng sức khỏe để quản lý vệ sinh triệt để.)", ["tokutei-ginou", "haccp"]),
    ("殺菌", "さっきん", "Tiệt trùng, diệt khuẩn bằng nhiệt hoặc hóa chất [Hán Việt: SÁT KHUẨN - Danh từ]", "調理器具は熱湯や塩素系薬剤を使って十分に殺菌してください。 (Dụng cụ chế biến xin hãy tiệt trùng kỹ lưỡng bằng nước sôi hoặc dung dịch gốc clo.)", ["tokutei-ginou", "haccp"]),
    ("消毒", "しょうどく", "Khử trùng bằng cồn hoặc dung dịch sát khuẩn [Hán Việt: TIÊU ĐỘC - Danh từ]", "石けんで手を洗った後、アルコールを吹きかけて手指を消毒します。 (Sau khi rửa tay bằng xà phòng, xịt cồn để khử trùng bàn tay và ngón tay.)", ["tokutei-ginou", "haccp"]),
    ("交差汚染", "こうさおせん", "Ô nhiễm chéo giữa thực phẩm sống và chín [Hán Việt: GIAO SAI Ô NHIỄM - Danh từ]", "生の肉と調理済み食品の接触による交差汚染を防止しなければなりません。 (Phải ngăn chặn tình trạng ô nhiễm chéo do tiếp xúc giữa thịt sống và thực phẩm đã nấu chín.)", ["tokutei-ginou", "haccp"]),
    ("二次汚染", "にじおせん", "Ô nhiễm thứ cấp qua tay người hoặc dụng cụ bẩn [Hán Việt: NHỊ THỨ Ô NHIỄM - Danh từ]", "汚れたまな板や包丁を介して食材が二次汚染される危険があります。 (Có nguy cơ nguyên liệu bị ô nhiễm thứ cấp thông qua thớt hoặc dao làm bếp bị bẩn.)", ["tokutei-ginou", "haccp"]),
    ("中心温度", "ちゅうしんおんど", "Nhiệt độ tâm của thực phẩm khi gia nhiệt [Hán Việt: TRUNG TÂM ÔN ĐỘ - Danh từ]", "ハンバーグは中心温度が７５度で１分間以上加熱されたか確認します。 (Đối với thịt viên áp chảo, cần xác nhận xem nhiệt độ tâm đã được gia nhiệt ở mức 75 độ trong hơn 1 phút hay chưa.)", ["tokutei-ginou", "haccp"]),
    ("賞味期限", "しょうみきげん", "Hạn thưởng thức (Mốc thời gian thực phẩm giữ được vị ngon nhất) [Hán Việt: THƯỞNG VỊ KỲ HẠN - Danh từ]", "スナック菓子や缶詰など傷みにくい食品には賞味期限が表示されています。 (Các thực phẩm khó hỏng như bim bim hay đồ hộp đều được ghi hạn thưởng thức.)", ["tokutei-ginou", "haccp"]),
    ("消費期限", "しょうひきげん", "Hạn sử dụng (Mốc thời gian phải dùng hết để đảm bảo an toàn) [Hán Việt: TIÊU PHÍ KỲ HẠN - Danh từ]", "お弁当や生肉など傷みやすい食品は消費期限を過ぎたら廃棄します。 (Các thực phẩm dễ hỏng như cơm hộp hay thịt sống nếu quá hạn sử dụng thì phải tiêu hủy.)", ["tokutei-ginou", "haccp"]),
    ("ノロウイルス", "のろういるす", "Vi-rút Norovirus gây viêm dạ dày ruột cấp tính (Thường có trong hàu sống) [Danh từ]", "二枚貝の生食や感染者の手指からノロウイルスが広がることがあります。 (Vi-rút Norovirus có thể lây lan từ việc ăn sống động vật có vỏ hai mảnh hoặc từ tay người nhiễm bệnh.)", ["tokutei-ginou", "haccp"]),
    ("腸炎ビブリオ", "ちょうえんびぶりお", "Vi khuẩn Vibrio parahaemolyticus trong hải sản sống [Hán Việt: TRƯỜNG VIÊM - Danh từ]", "腸炎ビブリオは真水に弱いため、魚介類を水道水でよく洗うことが有効です。 (Vì vi khuẩn Vibrio parahaemolyticus yếu trong nước ngọt nên việc rửa kỹ hải sản bằng nước máy rất có hiệu quả.)", ["tokutei-ginou", "haccp"]),
    ("サルモネラ属菌", "さるもねらぞくきん", "Vi khuẩn Salmonella thường có trong trứng gà và thịt gia cầm [Hán Việt: THUỘC KHUẨN - Danh từ]", "サルモネラ属菌による食中毒を防ぐため、卵は割ったらすぐに調理します。 (Để phòng ngộ độc do vi khuẩn Salmonella, trứng sau khi đập ra phải được chế biến ngay.)", ["tokutei-ginou", "haccp"]),
    ("カンピロバクター", "かんぴろばくたー", "Vi khuẩn Campylobacter gây ngộ độc trong thịt gà chưa chín kỹ [Danh từ]", "鶏肉の加熱不足はカンピロバクター食中毒の主な原因となります。 (Thịt gà nấu chưa chín kỹ là nguyên nhân chính gây ngộ độc thực phẩm do khuẩn Campylobacter.)", ["tokutei-ginou", "haccp"]),
    ("黄色ブドウ球菌", "おうしょくぶどうきゅうきん", "Tụ cầu vàng trên vết thương tay của người chế biến [Hán Việt: HOÀNG SẮC CẦU KHUẨN - Danh từ]", "手に傷がある人は黄色ブドウ球菌を食品に移さないよう必ず手袋を着用します。 (Người có vết thương ở tay bắt buộc phải đeo găng tay để không làm lây tụ cầu vàng sang thực phẩm.)", ["tokutei-ginou", "haccp"]),
    ("ボツリヌス菌", "ぼつりぬすきん", "Vi khuẩn Clostridium botulinum phát triển trong môi trường thiếu oxy [Hán Việt: KHUẨN - Danh từ]", "真空パックや缶詰が膨張している場合、ボツリヌス菌の増殖が疑われます。 (Trường hợp túi hút chân không hoặc đồ hộp bị phồng lên, cần nghi ngờ sự sinh sôi của vi khuẩn Botulinum.)", ["tokutei-ginou", "haccp"]),
    ("アニサキス", "あにさきす", "Ký sinh trùng Anisakis trong cá biển sống (Cá thu, cá hồi, mực) [Danh từ]", "アニサキスはマイナス２０度で２４時間以上冷凍すると死滅します。 (Ký sinh trùng Anisakis sẽ bị tiêu diệt khi cấp đông ở nhiệt độ âm 20 độ trong hơn 24 giờ.)", ["tokutei-ginou", "haccp"]),
    ("次亜塩素酸ナトリウム", "じあえんそさんなとりうむ", "Dung dịch Natri hypoclorit dùng tẩy trùng dụng cụ và rau củ [Hán Việt: THỨ Á DIÊM TỐ TOAN - Danh từ]", "生野菜の殺菌には規定濃度に薄めた次亜塩素酸ナトリウム溶液を使用します。 (Để diệt khuẩn rau sống, người ta sử dụng dung dịch Natri hypoclorit pha loãng theo nồng độ quy định.)", ["tokutei-ginou", "haccp"]),
    ("重要管理点", "じゅうようかんりてん", "Điểm kiểm soát tới hạn trong quy trình HACCP (CCP) [Hán Việt: TRỌNG YẾU QUẢN LÝ ĐIỂM - Danh từ]", "加熱工程や金属探知工程はHACCPにおける重要管理点に設定されます。 (Công đoạn gia nhiệt và công đoạn dò kim loại được thiết lập làm điểm kiểm soát tới hạn trong HACCP.)", ["tokutei-ginou", "haccp"]),
    ("危害要因", "きがいよういん", "Yếu tố gây hại cho sức khỏe trong thực phẩm (Vi sinh, hóa học, vật lý) [Hán Việt: NGUY HẠI YẾU NHÂN - Danh từ]", "原材料の受け入れから出荷までの全工程で危害要因を分析します。 (Chúng tôi phân tích các yếu tố gây hại trong toàn bộ công đoạn từ khi nhập nguyên liệu đến khi xuất hàng.)", ["tokutei-ginou", "haccp"]),
    ("冷蔵保管", "れいぞうほかん", "Bảo quản mát trong tủ lạnh (Dưới 10 độ C) [Hán Việt: LÃNH TÀNG BẢO QUẢN - Danh từ]", "要冷蔵の食材は納入後すみやかに１０度以下で冷蔵保管してください。 (Các nguyên liệu cần làm mát sau khi nhập về phải nhanh chóng được bảo quản lạnh ở nhiệt độ dưới 10 độ C.)", ["tokutei-ginou", "haccp"]),
    ("冷凍保管", "れいとうほかん", "Bảo quản đông lạnh (Dưới âm 15 độ C) [Hán Việt: LÃNH ĐÔNG BẢO QUẢN - Danh từ]", "冷凍食品はマイナス１５度以下に保たれた冷凍庫で冷凍保管します。 (Thực phẩm đông lạnh được bảo quản đông trong tủ cấp đông duy trì ở mức dưới âm 15 độ C.)", ["tokutei-ginou", "haccp"]),
    ("常温保管", "じょうおんほかん", "Bảo quản ở nhiệt độ phòng thoáng mát [Hán Việt: THƯỜNG ÔN BẢO QUẢN - Danh từ]", "未開封の調味料や乾物は直射日光を避けて常温保管します。 (Gia vị chưa mở nắp và đồ khô được bảo quản ở nhiệt độ phòng, tránh ánh nắng trực tiếp.)", ["tokutei-ginou", "haccp"]),
    ("先入れ先出し", "さきいれさきだし", "Nguyên tắc Nhập trước - Xuất trước (FIFO) trong kho thực phẩm [Hán Việt: TIÊN NHẬP TIÊN XUẤT - Danh từ]", "在庫管理では古い食材から順番に使う先入れ先出しを徹底します。 (Trong quản lý kho, chúng tôi quán triệt nguyên tắc nhập trước xuất trước để dùng nguyên liệu cũ theo thứ tự.)", ["tokutei-ginou", "haccp"]),

    # Subtopic 2: Nguyên liệu, Dụng cụ bếp & Phương pháp chế biến (23)
    ("下処理", "したしょり", "Sơ chế nguyên liệu trước khi nấu [Hán Việt: HẠ XỬ LÝ - Danh từ]", "野菜の泥を洗い落とし、魚のうろこや内臓を取る下処理を行います。 (Chúng tôi thực hiện sơ chế rửa sạch bùn đất trên rau củ và đánh vảy, làm ruột cá.)", ["tokutei-ginou", "culinary"]),
    ("解凍", "かいとう", "Rã đông thực phẩm đông lạnh [Hán Việt: GIẢI ĐÔNG - Danh từ]", "冷凍肉はドリップが出ないよう冷蔵庫内でゆっくり解凍するのが理想的です。 (Thịt đông lạnh lý tưởng nhất là được rã đông từ từ trong ngăn mát tủ lạnh để không bị chảy nước ngọt.)", ["tokutei-ginou", "culinary"]),
    ("加熱調理", "かねつちょうり", "Chế biến bằng nhiệt (Nấu chín thực phẩm) [Hán Việt: GIA NHIỆT ĐIỀU LÝ - Danh từ]", "十分な加熱調理を行うことで、食材内部の細菌を死滅させます。 (Bằng việc thực hiện chế biến gia nhiệt đầy đủ, vi khuẩn bên trong nguyên liệu sẽ bị tiêu diệt.)", ["tokutei-ginou", "culinary"]),
    ("まな板", "まないた", "Thớt thái thực phẩm (Thường phân màu theo nhóm nguyên liệu) [Hán Việt: BẢN - Danh từ]", "肉用、魚用、野菜用で色分けされたまな板を使い分けています。 (Chúng tôi phân loại sử dụng thớt được chia màu riêng cho thịt, cá và rau củ.)", ["tokutei-ginou", "culinary"]),
    ("包丁", "ほうちょう", "Dao làm bếp [Hán Việt: BAO ĐINH - Danh từ]", "作業終了後は包丁を洗浄・消毒し、専用の保管庫に施錠して保管します。 (Sau khi kết thúc công việc, dao làm bếp được rửa sạch, khử trùng và khóa cất trong tủ bảo quản chuyên dụng.)", ["tokutei-ginou", "culinary"]),
    ("計量カップ", "けいりょうかっぷ", "Cốc đong định lượng chất lỏng và gia vị [Hán Việt: KẾ LƯỢNG - Danh từ]", "味のばらつきを防ぐため、計量カップを使って正確に調味料を測ります。 (Để tránh hương vị bị lệch nhau, chúng tôi dùng cốc đong để đong gia vị chính xác.)", ["tokutei-ginou", "culinary"]),
    ("中心温度計", "ちゅうしんおんどけい", "Nhiệt kế đo tâm thực phẩm [Hán Việt: TRUNG TÂM ÔN ĐỘ KẾ - Danh từ]", "揚げ物が上がった直後に中心温度計を刺して温度を記録します。 (Ngay sau khi vớt đồ chiên ra, nhân viên cắm nhiệt kế đo tâm thực phẩm vào để ghi chép nhiệt độ.)", ["tokutei-ginou", "culinary"]),
    ("スチームコンベクションオーブン", "すちーむこんべくしょんおーぶん", "Lò hấp nướng đối lưu đa năng trong bếp công nghiệp [Danh từ]", "スチームコンベクションオーブンを使えば、焼く・蒸す・煮るを大量に同時調理できます。 (Nếu sử dụng lò hấp nướng đối lưu đa năng, có thể chế biến đồng thời số lượng lớn các món nướng, hấp và hầm.)", ["tokutei-ginou", "culinary"]),
    ("フライヤー", "ふらいやー", "Chảo chiên nhúng công nghiệp [Danh từ]", "フライヤーの油の温度を１８０度に設定してコロッケを揚げます。 (Tôi cài đặt nhiệt độ dầu của chảo chiên công nghiệp ở mức 180 độ để chiên bánh Korokke.)", ["tokutei-ginou", "culinary"]),
    ("洗浄機", "せんじょうき", "Máy rửa bát đĩa công nghiệp [Hán Việt: TẨY TỊNH CƠ - Danh từ]", "下洗いした食器をラックに並べて食器洗浄機に入れます。 (Xếp bát đĩa đã tráng sơ vào khay rồi đưa vào máy rửa bát công nghiệp.)", ["tokutei-ginou", "culinary"]),
    ("炊飯器", "すいはんき", "Nồi nấu cơm công nghiệp [Hán Việt: XUY PHẠN KHÍ - Danh từ]", "業務用の大型ガス炊飯器で一度に５升のご飯を炊き上げます。 (Nấu chín một mẻ 5 đấu gạo bằng nồi cơm gas công nghiệp cỡ lớn.)", ["tokutei-ginou", "culinary"]),
    ("千切り", "せんぎり", "Thái sợi nhỏ đều nhau [Hán Việt: THIÊN THIẾT - Danh từ]", "付け合わせのキャベツを細い千切りにして水にさらします。 (Thái bắp cải ăn kèm thành sợi nhỏ đều nhau rồi ngâm qua nước mát.)", ["tokutei-ginou", "culinary"]),
    ("みじん切り", "みじんぎり", "Băm nhỏ nguyên liệu (Như hành tây, tỏi) [Hán Việt: VI TRẦN THIẾT - Danh từ]", "ハンバーグの種に混ぜるため、玉ねぎを細かいみじん切りにしました。 (Để trộn vào nhân thịt viên, tôi đã băm thật nhỏ hành tây.)", ["tokutei-ginou", "culinary"]),
    ("乱切り", "らんぎり", "Thái vát xoay tròn thành miếng vừa ăn [Hán Việt: LOẠN THIẾT - Danh từ]", "煮物用のニンジンやごぼうを火が通りやすいよう乱切りにします。 (Thái vát xoay tròn cà rốt và củ ngưu bàng dùng cho món kho để nguyên liệu nhanh chín đều.)", ["tokutei-ginou", "culinary"]),
    ("輪切り", "わぎり", "Thái khoanh tròn [Hán Việt: LUÂN THIẾT - Danh từ]", "きゅうりやレモンを切り口が丸くなるように輪切りにします。 (Thái khoanh tròn dưa chuột và chanh vàng sao cho mặt cắt có hình tròn đều.)", ["tokutei-ginou", "culinary"]),
    ("いちょう切り", "いちょうぎり", "Thái lát hình rẻ quạt (Giống lá bạch quả, bằng 1/4 khoanh tròn) [Hán Việt: THIẾT - Danh từ]", "大根を縦に十字に切ってから端から薄いいちょう切りにします。 (Bổ dọc củ cải theo hình chữ thập rồi thái lát mỏng hình rẻ quạt từ đầu củ.)", ["tokutei-ginou", "culinary"]),
    ("炒める", "いためる", "Xào trên lửa lớn với ít dầu [Hán Việt: SAO - Động từ nhóm 2]", "中華鍋を強火で熱し、シャキッとした食感を残すよう野菜を手早く炒める。 (Đun nóng chảo gang trên lửa lớn rồi xào nhanh tay để rau củ giữ được độ giòn.)", ["tokutei-ginou", "culinary"]),
    ("揚げる", "あげる", "Chiên ngập dầu [Hán Việt: DƯƠNG - Động từ nhóm 2]", "衣をつけたエビを高温の油でカラッと揚げる。 (Chiên ngập dầu những con tôm đã tẩm bột trong dầu nóng già cho chín giòn.)", ["tokutei-ginou", "culinary"]),
    ("煮る", "にる", "Kho, ninh, hầm với nước sốt gia vị [Hán Việt: CHỬ - Động từ nhóm 2]", "落とし蓋をして弱火でじっくりと味が染み込むまで煮る。 (Đậy nắp gỗ nhỏ sát mặt nước và ninh nhỏ lửa từ từ cho đến khi thấm đẫm gia vị.)", ["tokutei-ginou", "culinary"]),
    ("蒸す", "むす", "Hấp chín bằng hơi nước [Hán Việt: CHƯNG - Động từ nhóm 1]", "茶碗蒸しはすが入らないように弱めの蒸気で丁寧に蒸す。 (Món trứng hấp Chawanmushi được hấp cẩn thận bằng hơi nước nhẹ để bề mặt không bị rỗ.)", ["tokutei-ginou", "culinary"]),
    ("茹でる", "ゆでる", "Luộc chín trong nước sôi [Hán Việt: NHỰ - Động từ nhóm 2]", "沸騰したお湯に塩を少し入れて、ほうれん草を色鮮やかに茹でる。 (Cho một chút muối vào nồi nước sôi rồi luộc rau chân vịt để giữ màu xanh tươi.)", ["tokutei-ginou", "culinary"]),
    ("出汁", "だし", "Nước dùng cơ bản trong ẩm thực Nhật (Nấu từ tảo bẹ Kombu, cá bào Katsuo) [Hán Việt: XUẤT TRẤP - Danh từ]", "昆布と鰹節から丁寧に取った香り高い出汁が和食の基本です。 (Nước dùng Dashi thơm lừng được nấu kỹ lưỡng từ tảo bẹ Kombu và cá bào Katsuobushi là nền tảng của ẩm thực Nhật.)", ["tokutei-ginou", "culinary"]),
    ("盛り付け", "もりつけ", "Trình bày món ăn ra đĩa đẹp mắt [Hán Việt: THỊNH PHÓ - Danh từ]", "料理の色彩と立体感を意識して、美しくお皿に盛り付けを行います。 (Chú trọng màu sắc và độ nổi khối của món ăn để trình bày ra đĩa thật đẹp mắt.)", ["tokutei-ginou", "culinary"]),

    # Subtopic 3: Nghiệp vụ phục vụ nhà hàng & Chăm sóc khách hàng (22)
    ("接客", "せっきゃく", "Tiếp đón và phục vụ khách hàng tại nhà hàng [Hán Việt: TIẾP KHÁCH - Danh từ]", "明るい笑顔と丁寧な言葉遣いで気持ちの良い接客を心がけます。 (Tôi luôn tâm niệm phục vụ khách hàng chu đáo với nụ cười tươi tắn và lời nói lịch sự.)", ["tokutei-ginou", "food-service"]),
    ("いらっしゃいませ", "いらっしゃいませ", "Xin kính chào quý khách (Câu chào khi khách bước vào quán) [Cụm giao tiếp]", "お客様が来店されたら、元気よく「いらっしゃいませ」とお迎えします。 (Khi khách bước vào quán, nhân viên tươi tỉnh chào đón bằng câu 'Xin kính chào quý khách'.)", ["tokutei-ginou", "food-service"]),
    ("かしこまりました", "かしこまりました", "Vâng, tôi đã rõ rồi ạ (Câu xác nhận khi nhận gọi món từ khách) [Cụm giao tiếp]", "ご注文を繰り返して確認した後、「かしこまりました」と一礼します。 (Sau khi nhắc lại để xác nhận món khách gọi, nhân viên nói 'Vâng, tôi đã rõ rồi ạ' và cúi chào.)", ["tokutei-ginou", "food-service"]),
    ("お待たせいたしました", "おまたせいたしました", "Xin lỗi vì đã để quý khách phải chờ đợi [Hán Việt: ĐÃI - Cụm giao tiếp]", "料理をテーブルへ提供する際に「お待たせいたしました」と声をかけます。 (Khi mang món ăn ra bàn phục vụ khách, nhân viên nói 'Xin lỗi vì đã để quý khách phải chờ đợi'.)", ["tokutei-ginou", "food-service"]),
    ("少々お待ちください", "しょうしょうおまちください", "Xin quý khách vui lòng đợi trong giây lát [Hán Việt: THIỂU ĐÃI - Cụm giao tiếp]", "ただいま空席を確認いたしますので、少々お待ちくださいませ。 (Hiện tại tôi sẽ kiểm tra bàn trống ngay nên xin quý khách vui lòng đợi trong giây lát ạ.)", ["tokutei-ginou", "food-service"]),
    ("食物アレルギー", "しょくもつあれるぎー", "Dị ứng thực phẩm (Trứng, sữa, lúa mì, kiều mạch, đậu phộng, tôm, cua) [Hán Việt: THỰC VẬT - Danh từ]", "お客様に食物アレルギーの有無を確認することは命に関わる重要な業務です。 (Việc xác nhận xem khách hàng có bị dị ứng thực phẩm hay không là nghiệp vụ quan trọng liên quan đến tính mạng.)", ["tokutei-ginou", "food-service"]),
    ("特定原材料", "とくていげんざいりょう", "Nguyên liệu dị ứng bắt buộc phải ghi nhãn tại Nhật [Hán Việt: ĐẶC ĐỊNH NGUYÊN TÀI LIỆU - Danh từ]", "卵・乳・小麦・そば・落花生・えび・かには特定原材料として表示義務があります。 (Trứng, sữa, lúa mì, kiều mạch, lạc, tôm và cua có nghĩa vụ bắt buộc phải ghi nhãn là nguyên liệu đặc định gây dị ứng.)", ["tokutei-ginou", "food-service"]),
    ("おしぼり", "おしぼり", "Khăn ướt lau tay phục vụ khách trước bữa ăn [Danh từ]", "お客様が席に着かれたら、まずお冷やとおしぼりをお出しします。 (Khi khách đã ngồi vào bàn, trước tiên nhân viên sẽ mang nước mát và khăn ướt lau tay ra phục vụ.)", ["tokutei-ginou", "food-service"]),
    ("取り皿", "とりざら", "Đĩa nhỏ chia phần thức ăn trên bàn [Hán Việt: THỦ MÃNH - Danh từ]", "大皿料理をご注文されたお客様に人数分の取り皿をお持ちしました。 (Tôi đã mang đĩa nhỏ chia đồ ăn đủ theo số người cho bàn khách gọi món đĩa lớn.)", ["tokutei-ginou", "food-service"]),
    ("お冷や", "おひや", "Nước lọc mát phục vụ miễn phí tại nhà hàng [Hán Việt: LÃNH - Danh từ]", "グラスのお冷やが少なくなっていたら、気づいてすぐにお注ぎします。 (Nếu thấy nước lọc mát trong cốc của khách vơi đi, hãy tinh ý rót thêm ngay.)", ["tokutei-ginou", "food-service"]),
    ("バッシング", "ばっしんぐ", "Thu dọn bát đĩa bẩn và lau bàn sau khi khách rời đi [Danh từ]", "次のお客様をすぐにご案内できるよう、素早くバッシングを行います。 (Để có thể dẫn lượt khách tiếp theo vào bàn ngay, nhân viên thực hiện thu dọn và lau bàn nhanh chóng.)", ["tokutei-ginou", "food-service"]),
    ("アイドルタイム", "あいどるたいむ", "Khung giờ vắng khách giữa ca trưa và ca tối [Danh từ]", "昼と夜の間のアイドルタイムに店内の清掃や夜の仕込みを行います。 (Vào khung giờ vắng khách giữa trưa và tối, chúng tôi dọn vệ sinh quán và chuẩn bị nguyên liệu cho ca tối.)", ["tokutei-ginou", "food-service"]),
    ("ピークタイム", "ぴーくたいむ", "Giờ cao điểm đông khách nhất trong ngày [Danh từ]", "ランチのピークタイムにはキッチンとホールが連携して回転率を高めます。 (Vào giờ cao điểm buổi trưa, bộ phận bếp và bộ phận bàn phối hợp nhịp nhàng để nâng cao tốc độ xoay vòng bàn.)", ["tokutei-ginou", "food-service"]),
    ("仕込み", "しこみ", "Chuẩn bị nguyên liệu và sơ chế trước giờ mở cửa đón khách [Hán Việt: SĨ NHẬP - Danh từ]", "開店前の２時間で本日提供するスープと食材の仕込みを終わらせます。 (Trong 2 tiếng trước giờ mở cửa, chúng tôi hoàn tất việc sơ chế nguyên liệu và nấu nước dùng phục vụ hôm nay.)", ["tokutei-ginou", "food-service"]),
    ("品切れ", "しなぎれ", "Hết hàng, hết nguyên liệu cho một món ăn trong thực đơn [Hán Việt: PHẨM THIẾT - Danh từ]", "本日の日替わり定食が品切れになったことをホールスタッフ全員に共有しました。 (Tôi đã thông báo cho toàn bộ nhân viên phục vụ bàn việc suất ăn đặc biệt trong ngày hôm nay đã hết hàng.)", ["tokutei-ginou", "food-service"]),
    ("会計", "かいけい", "Thanh toán hóa đơn tại quầy thu ngân [Hán Việt: HỘI KẾ - Danh từ]", "伝票をお預かりし、レジにて正確にお会計の処理を行います。 (Nhận phiếu gọi món từ khách và thực hiện xử lý thanh toán chính xác tại quầy thu ngân.)", ["tokutei-ginou", "food-service"]),
    ("お釣り", "おつり", "Tiền thừa trả lại cho khách hàng [Hán Việt: ĐIẾU - Danh từ]", "お釣りを渡す際は、お客様と一緒に金額を数えて確認していただきます。 (Khi trả lại tiền thừa, hãy đếm cùng khách hàng để khách xác nhận đúng số tiền.)", ["tokutei-ginou", "food-service"]),
    ("クレーム対応", "くれーむたいおう", "Xử lý phàn nàn, khiếu nại từ khách hàng [Hán Việt: ĐỐI ỨNG - Danh từ]", "クレーム対応ではまずお詫びをし、お客様の話を最後まで傾聴して店長に報告します。 (Khi xử lý khiếu nại, trước tiên phải xin lỗi, lắng nghe câu chuyện của khách đến cuối rồi báo cáo cho cửa hàng trưởng.)", ["tokutei-ginou", "food-service"]),
    ("身だしなみ", "みだしなみ", "Tác phong trang phục gọn gàng, sạch sẽ của nhân viên [Danh từ]", "爪を短く切り、清潔な制服を着るなど、飲食店の身だしなみを守ります。 (Tuân thủ tác phong trang phục của nhà hàng như cắt móng tay ngắn và mặc đồng phục sạch sẽ.)", ["tokutei-ginou", "food-service"]),
    ("予約台帳", "よやくだいちょう", "Sổ quản lý danh sách khách đặt bàn trước [Hán Việt: DỰ ƯỚC ĐÀI TRƯỚNG - Danh từ]", "電話で受けた予約日時や人数、アレルギー情報を予約台帳に記入します。 (Ghi chép ngày giờ đặt bàn, số lượng người và thông tin dị ứng nhận qua điện thoại vào sổ quản lý đặt bàn.)", ["tokutei-ginou", "food-service"]),
    ("満席", "まんせき", "Hết bàn trống, nhà hàng đã kín chỗ [Hán Việt: MÃN TỊCH - Danh từ]", "ただいま満席となっておりますので、ウェイティングボードにお名前をご記入ください。 (Hiện tại nhà hàng đã kín chỗ, xin quý khách vui lòng ghi tên vào bảng danh sách chờ ạ.)", ["tokutei-ginou", "food-service"]),
    ("空席", "くうせき", "Bàn trống, chỗ ngồi còn trống [Hán Việt: KHÔNG TỊCH - Danh từ]", "窓側の４名様用のテーブルに空席ができましたのでご案内いたします。 (Bàn 4 người phía cạnh cửa sổ đã có chỗ trống nên tôi xin phép dẫn quý khách vào bàn ạ.)", ["tokutei-ginou", "food-service"]),

    # Subtopic 4: An toàn lao động & Quy định tại xưởng chế biến (22)
    ("労働災害", "ろうどうさいがい", "Tai nạn lao động tại nơi làm việc [Hán Việt: LAO ĐỘNG TAI HẠI - Danh từ]", "安全ルールを遵守し、工場内での労働災害ゼロを目指します。 (Tuân thủ quy tắc an toàn và hướng tới mục tiêu không để xảy ra tai nạn lao động trong nhà máy.)", ["tokutei-ginou", "safety"]),
    ("整理整頓", "せいりせいとん", "Sàng lọc và Sắp xếp gọn gàng (2S đầu tiên trong quy tắc 5S) [Hán Việt: CHỈNH LÝ CHỈNH ĐỐN - Danh từ]", "不要なものを捨て、使う場所を決めて置く整理整頓が安全の基本です。 (Sàng lọc vứt bỏ đồ không cần thiết và sắp xếp cố định vị trí đồ dùng là nền tảng của an toàn.)", ["tokutei-ginou", "safety"]),
    ("清掃", "せいそう", "Quét dọn vệ sinh sạch sẽ nơi làm việc [Hán Việt: THANH TẢO - Danh từ]", "排水溝の汚れや床の油汚れを毎日デッキブラシで清掃します。 (Hàng ngày dùng bàn chải sàn cọ rửa sạch sẽ vết bẩn ở rãnh thoát nước và vết dầu mỡ trên sàn.)", ["tokutei-ginou", "safety"]),
    ("清潔", "せいけつ", "Duy trì sự sạch sẽ và vệ sinh cá nhân [Hán Việt: THANH KHIẾT - Danh từ]", "整理・整頓・清掃を徹底し、作業場を常に清潔な状態に保ちます。 (Quán triệt Sàng lọc - Sắp xếp - Quét dọn để luôn giữ nơi làm việc ở trạng thái sạch sẽ.)", ["tokutei-ginou", "safety"]),
    ("異物混入", "いぶつこんにゅう", "Lẫn dị vật (Tóc, mảnh kim loại, côn trùng, nhựa) vào thực phẩm [Hán Việt: DỊ VẬT HỖN NHẬP - Danh từ]", "毛髪や虫などの異物混入を防ぐため、帽子から髪の毛が出ないようにします。 (Để ngăn ngừa lẫn dị vật như tóc hay côn trùng, tuyệt đối không để tóc lộ ra ngoài mũ bảo hộ.)", ["tokutei-ginou", "safety"]),
    ("金属探知機", "きんぞくたんちき", "Máy dò kim loại kiểm tra thành phẩm trên dây chuyền [Hán Việt: KIM LOẠI THÁM TRI CƠ - Danh từ]", "包装されたすべての製品を金属探知機に通して安全性を検査します。 (Cho toàn bộ sản phẩm đã đóng gói đi qua máy dò kim loại để kiểm tra độ an toàn.)", ["tokutei-ginou", "safety"]),
    ("エアシャワー", "えあしゃわー", "Buồng thổi khí sạch bụi và tóc trước khi vào xưởng chế biến [Danh từ]", "作業室に入る前にエアシャワーを浴びて、衣服の表面のほこりを飛ばします。 (Trước khi bước vào phòng chế biến, phải đi qua buồng thổi khí để thổi bay bụi bẩn trên bề mặt quần áo.)", ["tokutei-ginou", "safety"]),
    ("粘着ローラー", "ねんちゃくろーらー", "Con lăn dính bụi và tóc trên quần áo bảo hộ [Hán Việt: NIÊM TRƯỚC - Danh từ]", "全身鏡の前で粘着ローラーを使い、作業服についた毛髪を取り除きます。 (Sử dụng con lăn dính bụi trước gương toàn thân để lấy sạch tóc bám trên quần áo bảo hộ.)", ["tokutei-ginou", "safety"]),
    ("作業服", "さぎょうふく", "Quần áo bảo hộ lao động trong xưởng thực phẩm [Hán Việt: TÁC NGHIỆP PHỤC - Danh từ]", "食品工場ではボタンや外ポケットのない清潔な作業服を着用します。 (Trong nhà máy thực phẩm, công nhân mặc quần áo bảo hộ sạch sẽ không có cúc áo hay túi ngoài.)", ["tokutei-ginou", "safety"]),
    ("巻き込まれ事故", "まきこまれじこ", "Tai nạn bị cuốn vào máy móc đang quay trong xưởng [Hán Việt: QUYỂN NHẬP SỰ CỐ - Danh từ]", "ミキサーやコンベアの掃除中は、巻き込まれ事故を防ぐため必ず電源を切ります。 (Khi vệ sinh máy trộn hoặc băng chuyền, bắt buộc phải ngắt nguồn điện để phòng tránh tai nạn bị máy cuốn.)", ["tokutei-ginou", "safety"]),
    ("転倒事故", "てんとうじこ", "Tai nạn trượt ngã trên sàn bếp ướt hoặc dính dầu mỡ [Hán Việt: CHUYỂN ĐẢO SỰ CỐ - Danh từ]", "濡れた床での転倒事故を防ぐため、滑りにくい耐油性の安全靴を履きます。 (Để phòng tránh tai nạn trượt ngã trên sàn ướt, nhân viên đi giày bảo hộ chống trượt chịu dầu.)", ["tokutei-ginou", "safety"]),
    ("火傷", "やけど", "Bỏng nhiệt do dầu sôi, nước nóng hoặc lò nướng [Hán Việt: HỎA THƯƠNG - Danh từ]", "熱い鍋や天板を扱うときは、火傷をしないよう耐熱ミトンを着用します。 (Khi bê nồi nóng hoặc khay nướng, phải đeo găng tay cách nhiệt để không bị bỏng.)", ["tokutei-ginou", "safety"]),
    ("切創", "せっそう", "Vết thương đứt tay do dao hoặc lưỡi cắt máy chế biến [Hán Việt: THIẾT SANG - Danh từ]", "スライサーの刃を洗浄する際は、切創を防ぐために防刃手袋を使います。 (Khi rửa lưỡi dao máy thái lát, phải dùng găng tay chống cắt để phòng ngừa vết thương đứt tay.)", ["tokutei-ginou", "safety"]),
    ("指差し確認", "ゆびさしかくにん", "Chỉ tay xác nhận an toàn trước khi vận hành thiết bị [Hán Việt: CHỈ XÁC NHẬN - Danh từ]", "機械のスイッチを入れる前に、「よし！」と声に出して指差し確認を行います。 (Trước khi bật công tắc máy móc, thực hiện chỉ tay xác nhận và hô to 'Tốt! An toàn!'.)", ["tokutei-ginou", "safety"]),
    ("危険予知訓練", "きけんよちくんれん", "Huấn luyện dự đoán rủi ro nguy hiểm (Hoạt động KYT) [Hán Việt: NGUY HIỂM DỰ TRI HUẤN LUYỆN - Danh từ]", "職場に潜む危険を話し合う危険予知訓練を定期的に実施しています。 (Chúng tôi định kỳ tổ chức huấn luyện dự đoán rủi ro để cùng thảo luận về những mối nguy tiềm ẩn tại nơi làm việc.)", ["tokutei-ginou", "safety"]),
    ("ヒヤリハット", "ひやりはっと", "Sự cố suýt xảy ra tai nạn cần ghi nhận để phòng ngừa [Danh từ]", "大きな事故につながる前に、日常のヒヤリハットを報告して対策を立てます。 (Trước khi dẫn tới tai nạn nghiêm trọng, hãy báo cáo các tình huống suýt gây tai nạn hàng ngày để lập đối sách.)", ["tokutei-ginou", "safety"]),
    ("非常口", "ひじょうぐち", "Cửa thoát hiểm khẩn cấp khi có hỏa hoạn hoặc động đất [Hán Việt: PHI THƯỜNG KHẨU - Danh từ]", "緊急時にすぐ避難できるよう、非常口の周りには荷物を置かないでください。 (Để có thể sơ tán ngay trong tình huống khẩn cấp, tuyệt đối không đặt hàng hóa xung quanh cửa thoát hiểm.)", ["tokutei-ginou", "safety"]),
    ("消火器", "しょうかき", "Bình chữa cháy tại bếp và nhà xưởng [Hán Việt: TIÊU HỎA KHÍ - Danh từ]", "厨房で火災が起きた場合に備えて、消火器の設置場所と使い方を確認します。 (Để đề phòng trường hợp xảy ra hỏa hoạn trong bếp, cần xác nhận trước vị trí đặt và cách sử dụng bình chữa cháy.)", ["tokutei-ginou", "safety"]),
    ("検便", "けんべん", "Xét nghiệm phân định kỳ để kiểm tra vi khuẩn đường ruột [Hán Việt: KIỂM TIỆN - Danh từ]", "調理従事者は健康保菌者でないか確認するため、毎月検便を実施します。 (Người làm nghề chế biến thực phẩm phải xét nghiệm phân hàng tháng để kiểm tra xem có mang mầm bệnh không triệu chứng hay không.)", ["tokutei-ginou", "safety"]),
    ("使い捨て手袋", "つかいすててぶくろ", "Găng tay dùng một lần khi tiếp xúc thực phẩm ăn liền [Hán Việt: SỬ XẢ THỦ ĐẠI - Danh từ]", "サラダや盛り付け作業では、清潔な使い捨て手袋を着用し定期的に交換します。 (Khi trộn salad hoặc trình bày món ăn, phải đeo găng tay dùng một lần sạch sẽ và thay mới định kỳ.)", ["tokutei-ginou", "safety"]),
    ("汚染区域", "おせんくいき", "Khu vực bẩn (Sơ chế nguyên liệu thô, rửa bát đĩa) [Hán Việt: Ô NHIỄM KHU VỰC - Danh từ]", "原材料の荷受けや下処理を行う場所は汚染区域として区別されています。 (Nơi tiếp nhận nguyên liệu thô và sơ chế được phân biệt riêng là khu vực bẩn.)", ["tokutei-ginou", "safety"]),
    ("非汚染区域", "ひおせんくいき", "Khu vực sạch (Chế biến tinh, đóng gói thành phẩm) [Hán Việt: PHI Ô NHIỄM KHU VỰC - Danh từ]", "加熱後の調理や包装を行う非汚染区域へは専用の手洗いと消毒をしてから入ります。 (Trước khi bước vào khu vực sạch nơi thực hiện chế biến sau gia nhiệt và đóng gói, phải rửa tay và khử trùng chuyên biệt.)", ["tokutei-ginou", "safety"]),
]

# ==============================================================================
# DECK 14: Từ Vựng HSK 2 Chuẩn - Giao Tiếp Mở Rộng Sơ Cấp (100 cards)
# ==============================================================================
deck_14_raw = [
    # Subtopic 1: Hoạt động thường ngày, Sở thích & Thể thao (25)
    ("跳舞", "tiàowǔ", "Nhảy múa, khiêu vũ [Hán Việt: KHIÊU VŨ - Động từ ly hợp]", "妹妹从小就喜欢唱歌和跳舞。 (Em gái tôi từ nhỏ đã thích ca hát và nhảy múa.)", ["hsk2", "daily"]),
    ("唱歌", "chànggē", "Ca hát, hát hò [Hán Việt: XƯỚNG CA - Động từ ly hợp]", "周末我们常去卡拉OK一起唱歌。 (Cuối tuần chúng tôi thường đi hát karaoke cùng nhau.)", ["hsk2", "daily"]),
    ("游泳", "yóuyǒng", "Bơi lội [Hán Việt: DU VỊNH - Động từ ly hợp]", "夏天到了，我每个星期都去游泳馆游泳。 (Mùa hè đến rồi, tuần nào tôi cũng đến bể bơi để bơi lội.)", ["hsk2", "sports"]),
    ("跑步", "pǎobù", "Chạy bộ [Hán Việt: BÀO BỘ - Động từ ly hợp]", "爸爸每天早上六点都会去公园跑步。 (Mỗi sáng lúc 6 giờ bố đều ra công viên chạy bộ.)", ["hsk2", "sports"]),
    ("踢足球", "tī zúqiú", "Đá bóng [Hán Việt: THÍCH TÚC CẦU - Cụm động từ]", "下课以后，男孩子们最喜欢在操场上踢足球。 (Sau khi tan học, các bạn nam thích nhất là đá bóng trên sân trường.)", ["hsk2", "sports"]),
    ("打篮球", "dǎ lánqiú", "Chơi bóng rổ [Hán Việt: ĐẢ LAM CẦU - Cụm động từ]", "他个子很高，打篮球打得非常好。 (Cậu ấy dáng người rất cao, chơi bóng rổ cực kỳ giỏi.)", ["hsk2", "sports"]),
    ("旅游", "lǚyóu", "Đi du lịch [Hán Việt: LỮ DU - Động từ]", "今年寒假我们全家人打算去云南旅游。 (Kỳ nghỉ đông năm nay cả gia đình tôi dự định đi du lịch Vân Nam.)", ["hsk2", "daily"]),
    ("运动", "yùndòng", "Vận động, tập thể thao [Hán Việt: VẬN ĐỘNG - Danh từ/Động từ]", "多做运动对我们的身体健康很有好处。 (Tập thể thao nhiều rất có lợi cho sức khỏe cơ thể của chúng ta.)", ["hsk2", "sports"]),
    ("休息", "xiūxi", "Nghỉ ngơi [Hán Việt: HƯU TỨC - Động từ]", "你工作了一整天，快去床上休息一下吧。 (Bạn đã làm việc suốt cả một ngày rồi, mau lên giường nghỉ ngơi một chút đi.)", ["hsk2", "daily"]),
    ("准备", "zhǔnbèi", "Chuẩn bị [Hán Việt: CHUẨN BỊ - Động từ]", "妈妈正在厨房里准备今天的晚饭。 (Mẹ đang ở trong bếp chuẩn bị bữa tối hôm nay.)", ["hsk2", "daily"]),
    ("开始", "kāishǐ", "Bắt đầu [Hán Việt: KHAI THỦY - Động từ]", "电影八点整开始，我们快点儿进去吧。 (Bộ phim bắt đầu lúc 8 giờ đúng, chúng mình mau đi vào thôi.)", ["hsk2", "daily"]),
    ("介绍", "jièshào", "Giới thiệu [Hán Việt: GIỚI THIỆU - Động từ]", "我来给大家介绍一下这位新来的老师。 (Để tôi giới thiệu với mọi người vị giáo viên mới đến này nhé.)", ["hsk2", "daily"]),
    ("帮助", "bāngzhù", "Giúp đỡ [Hán Việt: BANG TRỢ - Động từ/Danh từ]", "非常感谢你这段时间对我的热情帮助。 (Vô cùng cảm ơn sự giúp đỡ nhiệt tình của bạn dành cho tôi trong thời gian qua.)", ["hsk2", "daily"]),
    ("洗衣服", "xǐ yīfu", "Giặt quần áo [Hán Việt: TẨY Y PHỤC - Cụm động từ]", "星期天我在家里打扫房间和洗衣服。 (Chủ nhật tôi ở nhà dọn dẹp phòng ốc và giặt quần áo.)", ["hsk2", "daily"]),
    ("玩儿", "wánr", "Chơi đùa, đi chơi [Hán Việt: NGOẠN - Động từ]", "孩子们正在外面的草地上开心地玩儿呢。 (Bọn trẻ đang vui vẻ chơi đùa trên bãi cỏ bên ngoài kìa.)", ["hsk2", "daily"]),
    ("送", "sòng", "Tặng quà, tiễn, giao [Hán Việt: TỐNG - Động từ]", "朋友过生日的时候，我送给她一本汉语词典。 (Khi bạn tôi đón sinh nhật, tôi đã tặng cô ấy một cuốn từ điển tiếng Trung.)", ["hsk2", "daily"]),
    ("找", "zhǎo", "Tìm kiếm, trả lại tiền thừa [Hán Việt: TRẢO - Động từ]", "我到处找手机，原来放在桌子上了。 (Tôi tìm điện thoại khắp nơi, hóa ra lại để ở trên bàn.)", ["hsk2", "daily"]),
    ("等一下", "děng yíxià", "Đợi một chút [Hán Việt: ĐẲNG NHẤT HẠ - Cụm động từ]", "请等一下，我拿上雨伞就跟你一起走。 (Xin đợi một chút, tôi lấy chiếc ô rồi sẽ đi cùng bạn ngay.)", ["hsk2", "daily"]),
    ("穿", "chuān", "Mặc (quần áo), đi (giày) [Hán Việt: XUYÊN - Động từ]", "今天外面很冷，你多穿一件厚衣服吧。 (Hôm nay bên ngoài rất lạnh, bạn hãy mặc thêm một chiếc áo dày nhé.)", ["hsk2", "daily"]),
    ("卖", "mài", "Bán hàng [Hán Việt: MẠI - Động từ]", "这家水果店卖的西瓜又大又甜。 (Dưa hấu bán ở cửa hàng trái cây này vừa to lại vừa ngọt.)", ["hsk2", "daily"]),
    ("问", "wèn", "Hỏi thăm [Hán Việt: VẤN - Động từ]", "如果你不认识路，可以问一下那位警察。 (Nếu bạn không biết đường thì có thể hỏi thăm chú cảnh sát đằng kia.)", ["hsk2", "daily"]),
    ("回答", "huídá", "Trả lời [Hán Việt: HỒI ĐÁP - Động từ]", "这个问题很容易，每个学生都能回答出来。 (Câu hỏi này rất dễ, học sinh nào cũng có thể trả lời được.)", ["hsk2", "daily"]),
    ("告诉", "gàosu", "Nói cho biết, bảo [Hán Việt: CÁO TỐ - Động từ]", "请把明天的考试时间告诉班里的同学。 (Xin hãy báo thời gian thi ngày mai cho các bạn trong lớp biết.)", ["hsk2", "daily"]),
    ("说话", "shuōhuà", "Nói chuyện, trò chuyện [Hán Việt: THUYẾT THOẠI - Động từ ly hợp]", "图书馆里大家都在看书，请不要大声说话。 (Trong thư viện mọi người đều đang đọc sách, xin đừng nói chuyện to tiếng.)", ["hsk2", "daily"]),
    ("笑", "xiào", "Cười, mỉm cười [Hán Việt: TIẾU - Động từ]", "听到这个有趣的故事，大家都开心地笑了。 (Nghe câu chuyện thú vị này, mọi người đều vui vẻ bật cười.)", ["hsk2", "daily"]),

    # Subtopic 2: Thời tiết, Sức khỏe & Cảm xúc cá nhân (25)
    ("生病", "shēngbìng", "Bị ốm, mắc bệnh [Hán Việt: SINH BỆNH - Động từ ly hợp]", "听说李老师生病了，我们下午去看望他吧。 (Nghe nói thầy Lý bị ốm rồi, chiều nay chúng mình đi thăm thầy nhé.)", ["hsk2", "health"]),
    ("吃药", "chīyào", "Uống thuốc [Hán Việt: CẬT DƯỢC - Động từ ly hợp]", "感冒的时候要按时吃药，多喝温水。 (Khi bị cảm cúm phải uống thuốc đúng giờ và uống nhiều nước ấm.)", ["hsk2", "health"]),
    ("身体", "shēntǐ", "Cơ thể, sức khỏe [Hán Việt: THÂN THỂ - Danh từ]", "爷爷虽然八十岁了，但是身体依然非常硬朗。 (Ông nội tuy đã tám mươi tuổi nhưng sức khỏe vẫn vô cùng dẻo dai.)", ["hsk2", "health"]),
    ("累", "lèi", "Mệt mỏi [Hán Việt: LỤY - Tính từ]", "爬了三个小时的山，我的腿现在特别累。 (Leo núi suốt ba tiếng đồng hồ, chân tôi bây giờ mỏi nhừ.)", ["hsk2", "health"]),
    ("忙", "máng", "Bận rộn [Hán Việt: MANG - Tính từ]", "最近公司项目很多，爸爸每天都很忙。 (Dạo này dự án ở công ty rất nhiều nên ngày nào bố cũng bận rộn.)", ["hsk2", "daily"]),
    ("快乐", "kuàilè", "Vui vẻ, hạnh phúc [Hán Việt: KHOÁI LẠC - Tính từ]", "祝你生日快乐，新的一岁事事顺心！ (Chúc bạn sinh nhật vui vẻ, tuổi mới vạn sự như ý!)", ["hsk2", "emotion"]),
    ("晴天", "qíngtiān", "Ngày nắng, trời quang đãng [Hán Việt: TÌNH THIÊN - Danh từ]", "明天是个大晴天，非常适合去郊外野餐。 (Ngày mai là một ngày nắng đẹp, rất thích hợp để đi dã ngoại ở ngoại ô.)", ["hsk2", "weather"]),
    ("阴天", "yīntiān", "Ngày âm u, trời nhiều mây [Hán Việt: ÂM THIÊN - Danh từ]", "今天是阴天，出门的时候最好带上一把伞。 (Hôm nay trời âm u nhiều mây, khi ra ngoài tốt nhất nên mang theo một chiếc ô.)", ["hsk2", "weather"]),
    ("下雪", "xiàxuě", "Tuyết rơi [Hán Việt: HẠ TUYẾT - Động từ ly hợp]", "北方的冬天经常下雪，到处都是白茫茫的。 (Mùa đông ở phương Bắc thường xuyên có tuyết rơi, khắp nơi đều trắng xóa.)", ["hsk2", "weather"]),
    ("热", "rè", "Nóng, hâm nóng [Hán Việt: NHIỆT - Tính từ/Động từ]", "八月的天气太热了，我只想待在空调房里。 (Thời tiết tháng tám nóng quá, tôi chỉ muốn ở trong phòng điều hòa thôi.)", ["hsk2", "weather"]),
    ("眼睛", "yǎnjing", "Đôi mắt [Hán Việt: NHÃN TINH - Danh từ]", "长时间看电脑屏幕会让眼睛觉得很疲劳。 (Nhìn màn hình máy tính trong thời gian dài sẽ khiến đôi mắt cảm thấy rất mỏi.)", ["hsk2", "health"]),
    ("觉得", "juéde", "Cảm thấy, cho rằng [Hán Việt: GIÁC ĐẮC - Động từ]", "我觉得学汉语虽然有点儿难，但非常有意思。 (Tôi cảm thấy học tiếng Trung tuy hơi khó một chút nhưng vô cùng thú vị.)", ["hsk2", "emotion"]),
    ("希望", "xīwàng", "Hy vọng, mong ước [Hán Việt: HY VỌNG - Động từ/Danh từ]", "我希望明年能考上理想的中国大学。 (Tôi hy vọng năm sau có thể thi đỗ vào ngôi trường đại học Trung Quốc mơ ước.)", ["hsk2", "emotion"]),
    ("知道", "zhīdào", "Biết, hiểu [Hán Việt: TRI ĐẠO - Động từ]", "你知道去国家博物馆坐哪路公共汽车吗？ (Bạn có biết đi Bảo tàng Quốc gia thì bắt tuyến xe buýt số mấy không?)", ["hsk2", "emotion"]),
    ("懂", "dǒng", "Hiểu rõ [Hán Việt: ĐỔNG - Động từ]", "这句话的意思你听懂了吗？ (Ý nghĩa của câu nói này bạn đã nghe hiểu chưa?)", ["hsk2", "emotion"]),
    ("错", "cuò", "Sai, nhầm lẫn [Hán Việt: THÁC - Tính từ/Danh từ]", "对不起，我刚才看错时间了，害你等了这么久。 (Xin lỗi nhé, vừa nãy tôi nhìn nhầm giờ nên làm bạn phải đợi lâu thế này.)", ["hsk2", "daily"]),
    ("好听", "hǎotīng", "Hay, êm tai (Nhạc, bài hát, giọng nói) [Hán Việt: HẢO THÍNH - Tính từ]", "这首中文歌的旋律特别好听，我很喜欢。 (Giai điệu của bài hát tiếng Trung này cực kỳ êm tai, tôi rất thích.)", ["hsk2", "emotion"]),
    ("好看", "hǎokàn", "Đẹp mắt, hay (Sách, phim, quần áo) [Hán Việt: HẢO KHÁN - Tính từ]", "姐姐今天买的那条连衣裙真好看。 (Chiếc váy liền thân mà chị gái mua hôm nay đẹp thật đấy.)", ["hsk2", "emotion"]),
    ("颜色", "yánsè", "Màu sắc [Hán Việt: NHAN SẮC - Danh từ]", "这件毛衣有三种颜色，你最喜欢哪一种？ (Chiếc áo len này có ba màu, bạn thích nhất là màu nào?)", ["hsk2", "daily"]),
    ("红", "hóng", "Màu đỏ [Hán Việt: HỒNG - Tính từ]", "秋天到了，山上的枫叶全变红了。 (Mùa thu đến rồi, lá phong trên núi đều đã chuyển sang màu đỏ rực.)", ["hsk2", "daily"]),
    ("白", "bái", "Màu trắng [Hán Việt: BẠCH - Tính từ]", "他今天穿了一件干净的白衬衫去参加面试。 (Hôm nay anh ấy mặc một chiếc áo sơ mi trắng tinh tươm đi tham gia phỏng vấn.)", ["hsk2", "daily"]),
    ("黑", "hēi", "Màu đen, tối [Hán Việt: HẮC - Tính từ]", "冬天六点钟天就黑了，我们早点回家吧。 (Mùa đông 6 giờ trời đã tối rồi, chúng mình về nhà sớm chút nhé.)", ["hsk2", "daily"]),
    ("生日", "shēngrì", "Sinh nhật [Hán Việt: SINH NHẬT - Danh từ]", "下个星期五是我妈妈的生日，我想给她做个蛋糕。 (Thứ Sáu tuần sau là sinh nhật của mẹ tôi, tôi muốn tự làm một chiếc bánh kem tặng mẹ.)", ["hsk2", "daily"]),
    ("牛奶", "niúnǎi", "Sữa bò [Hán Việt: NGƯU NÃI - Danh từ]", "每天晚上睡前喝一杯热牛奶有助于睡眠。 (Uống một cốc sữa ấm trước khi đi ngủ mỗi tối giúp ngủ ngon hơn.)", ["hsk2", "health"]),
    ("鸡蛋", "jīdàn", "Trứng gà [Hán Việt: KÊ ĐẢN - Danh từ]", "早餐我一般吃两个鸡蛋和一片面包。 (Bữa sáng tôi thường ăn hai quả trứng gà và một lát bánh mì.)", ["hsk2", "health"]),

    # Subtopic 3: Phương hướng, Giao thông & Khoảng cách (25)
    ("公共汽车", "gōnggòng qìchē", "Xe buýt công cộng [Hán Việt: CÔNG CỘNG KHÍ XA - Danh từ]", "坐公共汽车去学校既便宜又环保。 (Đi xe buýt công cộng tới trường vừa rẻ lại vừa bảo vệ môi trường.)", ["hsk2", "transport"]),
    ("路", "lù", "Con đường, tuyến xe [Hán Việt: LỘ - Danh từ]", "沿着这条路一直往前走就是火车站。 (Đi thẳng dọc theo con đường này về phía trước chính là ga tàu hỏa.)", ["hsk2", "transport"]),
    ("远", "yuǎn", "Xa xôi [Hán Việt: VIỄN - Tính từ]", "我家离公司不太远，骑自行车十五分钟就到了。 (Nhà tôi cách công ty không xa lắm, đạp xe 15 phút là tới nơi.)", ["hsk2", "direction"]),
    ("近", "jìn", "Gần gũi, ở gần [Hán Việt: CẬN - Tính từ]", "学校离地铁站很近，走路只要五分钟。 (Trường học cách ga tàu điện ngầm rất gần, đi bộ chỉ mất 5 phút.)", ["hsk2", "direction"]),
    ("左边", "zuǒbiān", "Phía bên trái [Hán Việt: TẢ BIÊN - Danh từ chỉ phương vị]", "照片里站在我左边的人是我的大学室友。 (Người đứng ở phía bên trái tôi trong bức ảnh là bạn cùng phòng đại học của tôi.)", ["hsk2", "direction"]),
    ("右边", "yòubiān", "Phía bên phải [Hán Việt: HỮU BIÊN - Danh từ chỉ phương vị]", "邮局就在银行的右边，非常容易找到。 (Bưu điện nằm ngay phía bên phải ngân hàng, rất dễ tìm thấy.)", ["hsk2", "direction"]),
    ("旁边", "pángbiān", "Bên cạnh [Hán Việt: BÀNG BIÊN - Danh từ chỉ phương vị]", "书店旁边新开了一家环境很好的咖啡馆。 (Bên cạnh hiệu sách mới mở một quán cà phê có không gian rất đẹp.)", ["hsk2", "direction"]),
    ("外面", "wàimiàn", "Bên ngoài [Hán Việt: NGOẠI DIỆN - Danh từ chỉ phương vị]", "外面正在下大雨，等雨停了我们再出去吧。 (Bên ngoài đang mưa rất to, đợi tạnh mưa rồi chúng ta hẵng ra ngoài nhé.)", ["hsk2", "direction"]),
    ("教室", "jiàoshì", "Phòng học, lớp học [Hán Việt: GIÁO THẤT - Danh từ]", "早上七点半，学生们已经坐在教室里读课文了。 (7 giờ rưỡi sáng, các học sinh đã ngồi trong phòng học đọc bài khóa rồi.)", ["hsk2", "daily"]),
    ("房间", "fángjiān", "Căn phòng [Hán Việt: PHÒNG GIAN - Danh từ]", "这个房间窗户很大，阳光照进来特别暖和。 (Căn phòng này có cửa sổ rất rộng, ánh nắng chiếu vào vô cùng ấm áp.)", ["hsk2", "daily"]),
    ("宾馆", "bīnguǎn", "Khách sạn, nhà khách [Hán Việt: TÂN QUÁN - Danh từ]", "我们在景区附近预订了一家干净舒适的宾馆。 (Chúng tôi đã đặt trước một khách sạn sạch sẽ và thoải mái ở gần khu du lịch.)", ["hsk2", "transport"]),
    ("火车票", "huǒchēpiào", "Vé tàu hỏa [Hán Việt: HỎA XA PHIẾU - Danh từ]", "春节期间的火车票需要提前半个月在网上购买。 (Vé tàu hỏa dịp Tết Nguyên đán cần phải mua trực tuyến trước nửa tháng.)", ["hsk2", "transport"]),
    ("机票", "jīpiào", "Vé máy bay [Hán Việt: CƠ PHIẾU - Danh từ]", "我已经买好了下个月飞往上海的往返机票。 (Tôi đã mua xong vé máy bay khứ hồi bay đi Thượng Hải vào tháng sau.)", ["hsk2", "transport"]),
    ("慢", "màn", "Chậm chạp [Hán Việt: MẠN - Tính từ]", "雨天路滑，开车的时候一定要慢一点儿。 (Trời mưa đường trơn, khi lái xe nhất định phải đi chậm một chút.)", ["hsk2", "transport"]),
    ("快", "kuài", "Nhanh chóng, sắp sửa [Hán Việt: KHOÁI - Tính từ/Phó từ]", "高铁的速度真快，从北京到天津只要半个小时。 (Tốc độ của tàu cao tốc nhanh thật, từ Bắc Kinh đến Thiên Tân chỉ mất có nửa tiếng.)", ["hsk2", "transport"]),
    ("走", "zǒu", "Đi bộ, rời đi [Hán Việt: TẨU - Động từ]", "时间不早了，我们现在就走吧，别迟到了。 (Không còn sớm nữa, chúng ta đi ngay bây giờ thôi, kẻo lại muộn.)", ["hsk2", "transport"]),
    ("进", "jìn", "Đi vào, bước vào [Hán Việt: TIẾN - Động từ]", "老师笑着请大家进办公室坐下聊聊天。 (Thầy giáo mỉm cười mời mọi người bước vào văn phòng ngồi trò chuyện.)", ["hsk2", "direction"]),
    ("出去", "chūqù", "Đi ra ngoài [Hán Việt: XUẤT KHỨ - Động từ xu hướng]", "周末我不喜欢待在家里，更喜欢出去走走。 (Cuối tuần tôi không thích ở lì trong nhà mà thích đi dạo bên ngoài hơn.)", ["hsk2", "direction"]),
    ("往", "wǎng", "Hướng về phía [Hán Việt: VÃNG - Giới từ]", "从这个路口往南走两百米就能看到地铁站。 (Từ ngã tư này đi về phía Nam 200 mét là có thể nhìn thấy ga tàu điện ngầm.)", ["hsk2", "direction"]),
    ("离", "lí", "Cách (Khoảng cách hoặc thời gian) [Hán Việt: LY - Giới từ]", "离考试只有一个星期了，大家都在认真准备。 (Chỉ còn cách kỳ thi một tuần nữa thôi, mọi người đều đang chăm chỉ chuẩn bị.)", ["hsk2", "direction"]),
    ("从", "cóng", "Từ (Thời điểm hoặc địa điểm) [Hán Việt: TÙNG - Giới từ]", "我们每天从早上八点到中午十二点有四节汉语课。 (Mỗi ngày từ 8 giờ sáng đến 12 giờ trưa chúng tôi có 4 tiết học tiếng Trung.)", ["hsk2", "direction"]),
    ("到", "dào", "Đến, tới nơi [Hán Việt: ĐÁO - Động từ/Giới từ]", "飞机平安到北京了，请给家里打个电话报平安。 (Máy bay đã tới Bắc Kinh bình an rồi, hãy gọi điện về nhà báo tin bình an nhé.)", ["hsk2", "direction"]),
    ("过马路", "guò mǎlù", "Băng qua đường [Hán Việt: QUÁ MÃ LỘ - Cụm động từ]", "过马路的时候一定要看红绿灯，注意安全。 (Khi băng qua đường nhất định phải nhìn đèn giao thông và chú ý an toàn.)", ["hsk2", "transport"]),
    ("上班", "shàngbān", "Đi làm, vào ca làm việc [Hán Việt: THƯỢNG BAN - Động từ ly hợp]", "姐姐每天早上坐地铁去市中心上班。 (Mỗi buổi sáng chị gái đều đi tàu điện ngầm vào trung tâm thành phố làm việc.)", ["hsk2", "daily"]),
    ("下班", "xiàbān", "Tan làm, hết ca làm việc [Hán Việt: HẠ BAN - Động từ ly hợp]", "今天下午六点下班以后，我们一起去吃火锅吧。 (Sau khi tan làm lúc 6 giờ chiều nay, chúng mình cùng đi ăn lẩu nhé.)", ["hsk2", "daily"]),

    # Subtopic 4: Phó từ chỉ mức độ, Liên từ & Trợ từ động thái (25)
    ("非常", "fēicháng", "Vô cùng, hết sức [Hán Việt: PHI THƯỜNG - Phó từ]", "这里的风景非常美，每年都有很多游客来参观。 (Phong cảnh nơi đây vô cùng tươi đẹp, hàng năm đều có rất nhiều du khách đến tham quan.)", ["hsk2", "grammar"]),
    ("最", "zuì", "Nhất (Phó từ chỉ mức độ cao nhất) [Hán Việt: TỐI - Phó từ]", "在所有的水果里面，我最喜欢吃甜甜的芒果。 (Trong tất cả các loại trái cây, tôi thích nhất là ăn xoài ngọt.)", ["hsk2", "grammar"]),
    ("真", "zhēn", "Thật là, quả là [Hán Việt: CHÂN - Phó từ]", "你今天做的红烧肉真香，是怎么做的呀？ (Món thịt kho tàu bạn nấu hôm nay thơm thật đấy, làm thế nào vậy?)", ["hsk2", "grammar"]),
    ("正在", "zhèngzài", "Đang (Diễn tả hành động đang tiếp diễn) [Hán Việt: CHÍNH TẠI - Phó từ]", "弟弟正在房间里认真地做数学作业呢。 (Em trai đang chăm chú làm bài tập toán ở trong phòng.)", ["hsk2", "grammar"]),
    ("已经", "yǐjīng", "Đã, rồi [Hán Việt: DĨ KINH - Phó từ]", "现在已经晚上十一点了，快关灯睡觉吧。 (Bây giờ đã 11 giờ đêm rồi, mau tắt đèn đi ngủ thôi.)", ["hsk2", "grammar"]),
    ("一起", "yìqǐ", "Cùng nhau [Hán Việt: NHẤT KHỞI - Phó từ]", "下课以后我们一起去学校食堂吃午饭吧。 (Sau khi tan học chúng mình cùng nhau đến nhà ăn trường ăn trưa nhé.)", ["hsk2", "grammar"]),
    ("再", "zài", "Lại, thêm lần nữa (Hành động chưa xảy ra) [Hán Việt: TÁI - Phó từ]", "这个问题我还没听明白，请您再讲一遍好吗？ (Câu hỏi này em vẫn chưa nghe hiểu, xin thầy giảng lại thêm một lần nữa được không ạ?)", ["hsk2", "grammar"]),
    ("还", "hái", "Vẫn còn, hơn nữa [Hán Việt: HOÀN - Phó từ]", "除了英语以外，她还会说流利的法语和汉语。 (Ngoài tiếng Anh ra, cô ấy còn biết nói tiếng Pháp và tiếng Trung lưu loát.)", ["hsk2", "grammar"]),
    ("也", "yě", "Cũng [Hán Việt: DÃ - Phó từ]", "你想去北京留学，我也想去那儿学习汉语。 (Bạn muốn đi Bắc Kinh du học, tôi cũng muốn đến đó học tiếng Trung.)", ["hsk2", "grammar"]),
    ("就", "jiù", "Thì, ngay, liền [Hán Việt: TỰU - Phó từ]", "你稍微等五分钟，我马上就过来找你。 (Bạn đợi một chút khoảng 5 phút nhé, tôi sẽ qua tìm bạn ngay lập tức.)", ["hsk2", "grammar"]),
    ("因为", "yīnwèi", "Bởi vì [Hán Việt: NHÂN VỊ - Liên từ]", "因为外面下着大雨，所以今天的足球赛取消了。 (Bởi vì bên ngoài đang mưa to nên trận đấu bóng đá hôm nay đã bị hủy.)", ["hsk2", "grammar"]),
    ("所以", "suǒyǐ", "Cho nên, vì vậy [Hán Việt: SỞ DĨ - Liên từ]", "他每天都坚持练习口语，所以发音非常标准。 (Anh ấy ngày nào cũng kiên trì luyện khẩu ngữ, cho nên phát âm vô cùng chuẩn xác.)", ["hsk2", "grammar"]),
    ("但是", "dànshì", "Nhưng mà, tuy nhiên [Hán Việt: ĐÃN THỊ - Liên từ]", "这件衣服虽然有点儿贵，但是质量真的很好。 (Chiếc áo này tuy hơi đắt một chút, nhưng chất lượng thực sự rất tốt.)", ["hsk2", "grammar"]),
    ("虽然", "suīrán", "Mặc dù, tuy rằng [Hán Việt: TUY NHIÊN - Liên từ]", "虽然才学了半年汉语，但他已经能用中文聊天了。 (Mặc dù mới học tiếng Trung nửa năm nhưng cậu ấy đã có thể trò chuyện bằng tiếng Trung rồi.)", ["hsk2", "grammar"]),
    ("比", "bǐ", "So với (Giới từ câu so sánh hơn) [Hán Việt: TỈ - Giới từ]", "今天的天气比昨天暖和多了。 (Thời tiết hôm nay ấm áp hơn hôm qua nhiều rồi.)", ["hsk2", "grammar"]),
    ("别", "bié", "Đừng (Phó từ phủ định mệnh lệnh) [Hán Việt: BIỆT - Phó từ]", "明早要早起赶飞机，今天晚上别睡太晚了。 (Sáng mai phải dậy sớm ra sân bay, tối nay đừng ngủ muộn quá nhé.)", ["hsk2", "grammar"]),
    ("着", "zhe", "Đang, giữ trạng thái (Trợ từ động thái) [Hán Việt: TRƯỚC - Trợ từ]", "教室的门开着呢，里面有很多学生在自习。 (Cửa phòng học đang mở kìa, bên trong có rất nhiều học sinh đang tự học.)", ["hsk2", "grammar"]),
    ("过", "guò", "Đã từng (Trợ từ động thái chỉ kinh nghiệm) [Hán Việt: QUÁ - Trợ từ]", "我以前去过两次杭州，那里的西湖美极了。 (Trước đây tôi đã từng đi Hàng Châu hai lần, Tây Hồ ở đó đẹp tuyệt vời.)", ["hsk2", "grammar"]),
    ("可能", "kěnéng", "Có thể, có lẽ [Hán Việt: KHẢ NĂNG - Phó từ]", "天上乌云密布，今天下午可能会下一场大雨。 (Trên trời mây đen giăng kín, chiều nay có lẽ sẽ có một trận mưa rào lớn.)", ["hsk2", "grammar"]),
    ("可以", "kěyǐ", "Có thể, được phép [Hán Việt: KHẢ DĨ - Động từ năng nguyện]", "请问，我可以在这儿借用一下您的钢笔吗？ (Xin hỏi, tôi có thể mượn bút máy của ngài ở đây một chút được không ạ?)", ["hsk2", "grammar"]),
    ("要", "yào", "Muốn, cần, sắp [Hán Việt: YẾU - Động từ năng nguyện]", "明天要考听力了，今晚我想在宿舍好好听录音。 (Ngày mai sắp thi nghe rồi, tối nay tôi muốn ở ký túc xá chăm chú nghe băng ghi âm.)", ["hsk2", "grammar"]),
    ("每", "měi", "Mỗi, mọi [Hán Việt: MỖI - Đại từ]", "班里的每一个同学都按时交了今天的作业。 (Mỗi một bạn học sinh trong lớp đều đã nộp bài tập hôm nay đúng giờ.)", ["hsk2", "grammar"]),
    ("为什么", "wèishénme", "Tại sao, vì sao [Hán Việt: VỊ THẬP MA - Đại từ nghi vấn]", "你今天为什么这么高兴？有什么好消息吗？ (Hôm nay tại sao bạn lại vui vẻ thế? Có tin tốt lành gì sao?)", ["hsk2", "grammar"]),
    ("大家", "dàjiā", "Mọi người [Hán Việt: ĐẠI GIA - Đại từ]", "请大家安静一下，现在我们开始上课。 (Xin mọi người hãy trật tự một chút, bây giờ chúng ta bắt đầu vào học.)", ["hsk2", "grammar"]),
    ("丈夫", "zhàngfu", "Người chồng [Hán Việt: TRƯỢNG PHU - Danh từ]", "她的丈夫是一家医院的外科医生，工作很认真。 (Chồng của cô ấy là bác sĩ ngoại khoa tại một bệnh viện, làm việc rất tận tâm.)", ["hsk2", "daily"]),
]

# ==============================================================================
# DECK 15: Từ Vựng & Thành Ngữ HSK 6 Tinh Hoa - Văn Học, Triết Lý & Hùng Biện (100 cards)
# ==============================================================================
deck_15_raw = [
    # Subtopic 1: Động từ & Danh từ học thuật cấp độ C2 (30)
    ("阐述", "chǎnshù", "Trình bày và giải thích sâu sắc (luận điểm, học thuyết) [Hán Việt: XIỂN THUẬT - Động từ]", "这篇学术论文深入阐述了人工智能对现代教育模式的深远影响。 (Bài luận văn học thuật này đã trình bày sâu sắc ảnh hưởng sâu rộng của trí tuệ nhân tạo đối với mô hình giáo dục hiện đại.)", ["hsk6", "academic"]),
    ("剖析", "pōuxī", "Mổ xẻ, phân tích sâu vào bản chất vấn đề [Hán Việt: PHẪU TÍCH - Động từ]", "作者以犀利的笔触剖析了当代都市人内心的孤独与焦虑。 (Tác giả đã dùng ngòi bút sắc bén để mổ xẻ nỗi cô đơn và âu lo nơi nội tâm con người đô thị đương đại.)", ["hsk6", "academic"]),
    ("演绎", "yǎnyì", "Diễn dịch logic, thể hiện nghệ thuật [Hán Việt: DIỄN DỊCH - Động từ]", "这位青年钢琴家将古典乐曲中的悲壮情感演绎得极其动人。 (Nghệ sĩ dương cầm trẻ tuổi này đã thể hiện cảm xúc bi tráng trong bản nhạc cổ điển một cách vô cùng xúc động.)", ["hsk6", "academic"]),
    ("归纳", "guīnà", "Quy nạp, đúc kết từ các hiện tượng cụ thể [Hán Việt: QUY NẠP - Động từ]", "研究人员通过对上千个样本的观察，归纳出了三条核心规律。 (Thông qua việc quan sát hàng ngàn mẫu thử, các nhà nghiên cứu đã đúc kết ra ba quy luật cốt lõi.)", ["hsk6", "academic"]),
    ("洞察", "dòngchá", "Nhìn thấu, thấu suốt bản chất ẩn sâu [Hán Việt: ĐỘNG SÁT - Động từ]", "优秀的企业家往往能够敏锐地洞察市场背后潜在的危机与机遇。 (Những doanh nhân xuất sắc thường có thể nhạy bén nhìn thấu khủng hoảng và cơ hội tiềm ẩn phía sau thị trường.)", ["hsk6", "academic"]),
    ("衡量", "héngliáng", "Cân nhắc, đo lường giá trị hay mức độ đúng sai [Hán Việt: HÀNH LƯỢNG - Động từ]", "金钱绝不是衡量一个人人生价值的唯一标准。 (Tiền bạc tuyệt đối không phải là thước đo duy nhất để đong đếm giá trị nhân sinh của một con người.)", ["hsk6", "academic"]),
    ("斟酌", "zhēnzhuó", "Cân nhắc kỹ lưỡng từng câu chữ hoặc quyết định [Hán Việt: CHÂM CHƯỚC - Động từ]", "在签署正式协议之前，双方律师对每一个条款的措辞都进行了反复斟酌。 (Trước khi ký thỏa thuận chính thức, luật sư hai bên đã cân nhắc kỹ lưỡng nhiều lần từng câu chữ của mỗi điều khoản.)", ["hsk6", "academic"]),
    ("审视", "shěnshì", "Quan sát kỹ lưỡng, nhìn nhận lại một cách nghiêm túc [Hán Việt: THẨM THỊ - Động từ]", "站在历史的长河中重新审视传统文化，我们会发现许多历久弥新的智慧。 (Đứng trong dòng chảy lịch sử để nhìn nhận lại văn hóa truyền thống, chúng ta sẽ khám phá ra nhiều trí tuệ vẹn nguyên giá trị qua năm tháng.)", ["hsk6", "academic"]),
    ("摒弃", "bìngqì", "Loại bỏ, vứt bỏ tư tưởng lạc hậu hoặc định kiến [Hán Việt: BÍNH KHÍ - Động từ]", "只有彻底摒弃狭隘的偏见，不同文明之间才能实现真正的对话。 (Chỉ khi loại bỏ triệt để những định kiến hẹp hòi thì giữa các nền văn minh khác nhau mới đạt được đối thoại thực sự.)", ["hsk6", "academic"]),
    ("遏制", "èzhì", "Kiềm chế, ngăn chặn sự lan rộng của xu hướng xấu [Hán Việt: ÁT CHẾ - Động từ]", "国际社会必须采取果断行动，有效遏制全球生态环境恶化的势头。 (Cộng đồng quốc tế phải áp dụng hành động quyết đoán để ngăn chặn hiệu quả đà suy thoái môi trường sinh thái toàn cầu.)", ["hsk6", "academic"]),
    ("赋予", "fùyǔ", "Trao cho, phú cho (sứ mệnh, ý nghĩa, quyền hạn) [Hán Việt: PHÚ DỮ - Động từ]", "时代赋予了青年一代推动科技创新与社会进步的历史使命。 (Thời đại đã trao cho thế hệ trẻ sứ mệnh lịch sử thúc đẩy đổi mới khoa học công nghệ và tiến bộ xã hội.)", ["hsk6", "academic"]),
    ("孕育", "yùnyù", "Thai nghén, nuôi dưỡng sự ra đời của cái mới [Hán Việt: DỤC DỤC - Động từ]", "黄河流域肥沃的土地孕育了灿烂辉煌的中华古老文明。 (Vùng đất màu mỡ lưu vực sông Hoàng Hà đã nuôi dưỡng nền văn minh Trung Hoa cổ đại rực rỡ huy hoàng.)", ["hsk6", "academic"]),
    ("衍生", "yǎnshēng", "Phái sinh, nảy sinh ra từ gốc ban đầu [Hán Việt: DIỄN SINH - Động từ]", "短视频平台的爆发式增长衍生出了许多新兴的数字文化产业。 (Sự tăng trưởng bùng nổ của các nền tảng video ngắn đã làm nảy sinh nhiều ngành công nghiệp văn hóa số mới nổi.)", ["hsk6", "academic"]),
    ("渗透", "shèntòu", "Thẩm thấu, thấm sâu vào từng lĩnh vực [Hán Việt: THẤM THẤU - Động từ]", "移动互联网技术已经深入渗透到人们日常生活的方方面面。 (Công nghệ internet di động đã thấm sâu vào mọi khía cạnh trong đời sống thường nhật của con người.)", ["hsk6", "academic"]),
    ("契合", "qìhé", "Phù hợp, ăn khớp tuyệt đối về tư tưởng hay lợi ích [Hán Việt: KHẾ HỢP - Động từ]", "这一绿色建筑设计理念与当代人与自然和谐共生的追求高度契合。 (Triết lý thiết kế kiến trúc xanh này ăn khớp ở mức độ cao với sự theo đuổi chung sống hài hòa giữa con người và thiên nhiên đương đại.)", ["hsk6", "academic"]),
    ("颠覆", "diānfù", "Lật đổ, đảo lộn hoàn toàn quan niệm truyền thống [Hán Việt: ĐIÊN PHÚC - Động từ]", "量子力学的发展彻底颠覆了人们对微观物质世界的传统认知。 (Sự phát triển của cơ học lượng tử đã làm đảo lộn hoàn toàn nhận thức truyền thống của con người về thế giới vật chất vi mô.)", ["hsk6", "academic"]),
    ("呼吁", "hūyù", "Kêu gọi sự chung tay của toàn xã hội [Hán Việt: HÔ DỤ - Động từ]", "多位学者联合发出倡议，呼吁全社会加强对非物质文化遗产的保护。 (Nhiều học giả đã cùng đưa ra kiến nghị, kêu gọi toàn xã hội tăng cường bảo vệ di sản văn hóa phi vật thể.)", ["hsk6", "academic"]),
    ("倡导", "chàngdǎo", "Khởi xướng, đề xướng phong trào hoặc lối sống mới [Hán Việt: XƯỚNG ĐẠO - Động từ]", "学校积极倡导勤俭节约的风尚，反对任何形式的餐饮浪费。 (Nhà trường tích cực đề xướng phong trào cần kiệm tiết kiệm, phản đối mọi hình thức lãng phí thực phẩm.)", ["hsk6", "academic"]),
    ("践行", "jiànxíng", "Thực hành, đưa lý thuyết hoặc lời hứa vào thực tiễn [Hán Việt: TIỄN HÀNH - Động từ]", "他用数十年的默默奉献践行了自己扎根基层的庄严承诺。 (Ông ấy đã dùng hàng chục năm cống hiến thầm lặng để thực hiện lời cam kết trang nghiêm gắn bó với cơ sở của mình.)", ["hsk6", "academic"]),
    ("捍卫", "hànwèi", "Bảo vệ kiên cường (chủ quyền, chân lý, phẩm giá) [Hán Việt: HÃN VỆ - Động từ]", "法律的崇高使命在于维护社会公平正义，捍卫每一位公民的合法权益。 (Sứ mệnh tối cao của pháp luật nằm ở việc gìn giữ công bằng chính nghĩa xã hội và bảo vệ quyền lợi hợp pháp của mỗi công dân.)", ["hsk6", "academic"]),
    ("范畴", "fànchóu", "Phạm trù học thuật hoặc nhận thức [Hán Việt: PHẠM TRÙ - Danh từ]", "审美体验不仅属于艺术哲学的范畴，也与心理学研究密切相关。 (Trải nghiệm thẩm mỹ không chỉ thuộc phạm trù triết học nghệ thuật mà còn liên quan mật thiết đến nghiên cứu tâm lý học.)", ["hsk6", "academic"]),
    ("脉络", "màiluò", "Mạch lạc, hệ thống đường dây phát triển của tư tưởng [Hán Việt: MẠCH LẠC - Danh từ]", "这部著作清晰地梳理了近百年来东方哲学思想演变的脉络。 (Tác phẩm này đã hệ thống hóa rõ ràng mạch phát triển của tư tưởng triết học phương Đông trong gần một thế kỷ qua.)", ["hsk6", "academic"]),
    ("雏形", "chúxíng", "Hình thái phôi thai, mô hình sơ khai ban đầu [Hán Việt: SỒ HÌNH - Danh từ]", "宋代出现的“交子”被公认为现代纸币金融体系的早期雏形。 ('Giao tử' xuất hiện vào thời nhà Tống được công nhận là hình thái sơ khai ban đầu của hệ thống tài chính tiền giấy hiện đại.)", ["hsk6", "academic"]),
    ("症结", "zhèngjié", "Nút thắt, căn nguyên cốt lõi làm tắc nghẽn vấn đề [Hán Việt: CHỨNG KẾT - Danh từ]", "唯有找准制约企业创新的症结所在，改革才能取得实质性突破。 (Chỉ khi tìm đúng nút thắt đang kìm hãm sự đổi mới của doanh nghiệp thì công cuộc cải cách mới đạt được đột phá thực chất.)", ["hsk6", "academic"]),
    ("弊端", "bìduān", "Mặt trái, tệ nạn hoặc nhược điểm của một cơ chế [Hán Việt: TỆ ĐOAN - Danh từ]", "过度依赖应试分数选拔人才的教育模式逐渐暴露出诸多弊端。 (Mô hình giáo dục tuyển chọn nhân tài phụ thuộc quá mức vào điểm số thi cử dần bộc lộ nhiều mặt trái.)", ["hsk6", "academic"]),
    ("枢纽", "shūniǔ", "Đầu mối trung tâm, trục xoay then chốt [Hán Việt: XU NỮU - Danh từ]", "这座现代化港口已经成为连接东南亚与全球贸易往来的重要枢纽。 (Cảng biển hiện đại hóa này đã trở thành đầu mối quan trọng kết nối giao thương giữa Đông Nam Á và toàn cầu.)", ["hsk6", "academic"]),
    ("桎梏", "zhìgù", "Gông cùm, sự trói buộc kìm hãm tư duy [Hán Việt: TRẤT CỐC - Danh từ]", "伟大的艺术家总是勇于打破传统教条的桎梏，开创全新的美学风格。 (Những nghệ sĩ vĩ đại luôn dũng cảm phá vỡ gông cùm của giáo điều truyền thống để khai mở phong cách mỹ học hoàn toàn mới.)", ["hsk6", "academic"]),
    ("藩篱", "fānlí", "Hàng rào ngăn cách, ranh giới hạn hẹp giữa các ngành [Hán Việt: PHIÊN LY - Danh từ]", "跨学科研究要求学者们跨越各自的学科藩篱，开展深度合作。 (Nghiên cứu liên ngành đòi hỏi các học giả phải vượt qua rào cản chuyên ngành của riêng mình để hợp tác sâu rộng.)", ["hsk6", "academic"]),
    ("造诣", "zàoyì", "Trình độ uyên thâm đạt được trong học thuật hay nghệ thuật [Hán Việt: TẠO NGHỆ - Danh từ]", "这位老教授在古典诗词与书法艺术方面都有着极高的造诣。 (Vị giáo sư lão thành này có trình độ tạo nghệ cực kỳ uyên thâm ở cả hai lĩnh vực thơ từ cổ điển và nghệ thuật thư pháp.)", ["hsk6", "academic"]),
    ("精髓", "jīngsuǐ", "Tinh túy, phần cốt tủy tinh hoa nhất [Hán Việt: TINH TỦY - Danh từ]", "学习传统武术不能只模仿表面招式，更要领悟其修身养性的文化精髓。 (Học võ thuật truyền thống không thể chỉ bắt chước chiêu thức bề ngoài mà còn phải lĩnh ngộ tinh túy văn hóa tu thân dưỡng tính của nó.)", ["hsk6", "academic"]),

    # Subtopic 2: Tính từ & Phó từ diễn đạt sắc thái tinh tế (30)
    ("严谨", "yánjǐn", "Chặt chẽ, nghiêm cẩn trong lập luận và nghiên cứu [Hán Việt: NGHIÊM CẨN - Tính từ]", "科学研究必须秉持严谨求实的治学态度，容不得半点虚假。 (Nghiên cứu khoa học phải giữ vững thái độ học thuật nghiêm cẩn cầu thị, không chấp nhận dù chỉ nửa điểm giả dối.)", ["hsk6", "nuance"]),
    ("敏锐", "mǐnruì", "Nhạy bén, sắc sảo trong trực giác và quan sát [Hán Việt: MẪN NHUỆ - Tính từ]", "新闻记者需要具备敏锐的洞察力，才能在纷繁复杂的事件中捕捉真相。 (Phóng viên báo chí cần trang bị khả năng quan sát nhạy bén mới có thể nắm bắt sự thật giữa những sự kiện rối ren phức tạp.)", ["hsk6", "nuance"]),
    ("深刻", "shēnkè", "Sâu sắc, thấm thía đến tận bản chất [Hán Việt: THÂM KHẮC - Tính từ]", "这部历史纪录片给观众留下了极为深刻的思想启示。 (Bộ phim tài liệu lịch sử này đã để lại cho khán giả những gợi mở tư tưởng vô cùng sâu sắc.)", ["hsk6", "nuance"]),
    ("透彻", "tòuchè", "Thấu triệt, tường tận mọi ngóc ngách [Hán Việt: THẤU TRIỆT - Tính từ]", "他对宏观经济周期的分析十分透彻，令在场的听众获益匪浅。 (Phân tích của ông về chu kỳ kinh tế vĩ mô hết sức thấu triệt, khiến khán giả có mặt tại hội trường thu hoạch được rất nhiều.)", ["hsk6", "nuance"]),
    ("含蓄", "hánxù", "Hàm súc, kín đáo ý nhị không phô trương [Hán Việt: HÀM SÚC - Tính từ]", "东方古典诗歌往往用含蓄隽永的意象来寄托深沉的情感。 (Thơ ca cổ điển phương Đông thường dùng những hình tượng hàm súc sâu lắng để gửi gắm tình cảm thâm trầm.)", ["hsk6", "nuance"]),
    ("婉转", "wǎnzhuǎn", "Khéo léo, uyển chuyển nhẹ nhàng trong lời nói [Hán Việt: UYỂN CHUYỂN - Tính từ]", "她用十分婉转的语气指出了方案中的疏漏，既解决了问题又照顾了同事的面子。 (Cô ấy dùng giọng điệu hết sức uyển chuyển để chỉ ra thiếu sót trong phương án, vừa giải quyết được vấn đề vừa giữ thể diện cho đồng nghiệp.)", ["hsk6", "nuance"]),
    ("精湛", "jīngzhàn", "Tinh xảo, điêu luyện bậc thầy (kỹ nghệ, diễn xuất) [Hán Việt: TINH THẦM - Tính từ]", "工匠们凭借精湛的传统雕刻技艺，将一块块普通木料变成了艺术珍品。 (Nhờ kỹ nghệ điêu khắc truyền thống tinh xảo, những người thợ thủ công đã biến từng khúc gỗ bình thường thành báu vật nghệ thuật.)", ["hsk6", "nuance"]),
    ("卓越", "zhuóyuè", "Trác việt, xuất chúng vượt lên trên tất cả [Hán Việt: TRÁC VIỆT - Tính từ]", "这位科学家因在生物医药领域的卓越贡献而荣获国家最高科学技术奖。 (Nhà khoa học này đã vinh dự nhận Giải thưởng Khoa học Công nghệ tối cao của Quốc gia nhờ những cống hiến trác việt trong lĩnh vực y sinh.)", ["hsk6", "nuance"]),
    ("恢弘", "huīhóng", "Hùng vĩ, rộng lớn bao la (quy mô, khí thế) [Hán Việt: KHÔI HOẰNG - Tính từ]", "故宫建筑群气势恢弘，充分展现了中国古代木结构建筑的高超水平。 (Quần thể kiến trúc Cố Cung có khí thế hùng vĩ, thể hiện trọn vẹn trình độ đỉnh cao của kiến trúc gỗ cổ đại Trung Hoa.)", ["hsk6", "nuance"]),
    ("璀璨", "cuǐcàn", "Rực rỡ, chói lọi (nền văn minh, nghệ thuật, vì sao) [Hán Việt: THỦY XÁN - Tính từ]", "丝绸之路宛如一条镶嵌在欧亚大陆上的璀璨文化纽带。 (Con đường Tơ lụa tựa như một dải lụa văn hóa rực rỡ khảm trên lục địa Á - Âu.)", ["hsk6", "nuance"]),
    ("淳朴", "chúnpǔ", "Thuần phác, chất phác mộc mạc (tính người, phong tục) [Hán Việt: THUẦN PHÁC - Tính từ]", "这座古老村落依然保留着淳朴的民风和宁静的田园风光。 (Ngôi làng cổ kính này vẫn lưu giữ được thuần phong chất phác và khung cảnh điền viên yên bình.)", ["hsk6", "nuance"]),
    ("笃定", "dǔdìng", "Vững tin, điềm tĩnh và chắc chắn tuyệt đối [Hán Việt: ĐỐC ĐỊNH - Tính từ]", "面对外界的质疑与喧嚣，她始终保持着内心的从容与笃定。 (Đối mặt với sự hoài nghi và ồn ào từ bên ngoài, cô ấy luôn giữ vững sự ung dung và kiên định nơi nội tâm.)", ["hsk6", "nuance"]),
    ("狭隘", "xiá'ài", "Hẹp hòi, thiển cận (tầm nhìn, lòng dạ) [Hán Việt: HẸP ÁI - Tính từ]", "跳出狭隘的个人得失，我们才能看到更广阔的人生天地。 (Bước ra khỏi những được mất cá nhân hẹp hòi, chúng ta mới có thể nhìn thấy bầu trời nhân sinh rộng lớn hơn.)", ["hsk6", "nuance"]),
    ("迂腐", "yūfǔ", "Hủ lậu, câu nệ giáo điều xưa cũ [Hán Việt: U HỦ - Tính từ]", "读书人应当学以致用，切不可变成死守教条、不知变通的迂腐之辈。 (Người đọc sách nên học đi đôi với hành, tuyệt đối không được biến thành kẻ hủ lậu chỉ biết ôm khư khư giáo điều mà không biết biến thông.)", ["hsk6", "nuance"]),
    ("浮躁", "fúzào", "Xốc nổi, nóng vội thiếu chiều sâu tĩnh lặng [Hán Việt: PHÙ TÁO - Tính từ]", "在快节奏的信息时代，我们更需要戒除浮躁心态，静下心来深度阅读。 (Trong thời đại thông tin nhịp độ nhanh, chúng ta càng cần loại bỏ tâm lý xốc nổi, tĩnh tâm lại để đọc sâu.)", ["hsk6", "nuance"]),
    ("匮乏", "kuìfá", "Thiếu thốn, nghèo nàn cạn kiệt (nguồn lực, tri thức) [Hán Việt: QUỸ PHẠP - Tính từ]", "物质生活的充裕并不能自动填补精神世界的空虚与匮乏。 (Sự sung túc của đời sống vật chất không thể tự động lấp đầy sự trống rỗng và nghèo nàn của thế giới tinh thần.)", ["hsk6", "nuance"]),
    ("冗长", "rǒngcháng", "Dài dòng, rườm rà lê thê (bài viết, diễn văn) [Hán Việt: NHŨNG TRƯỜNG - Tính từ]", "编辑删去了原稿中冗长繁琐的修饰语，使文章显得更加精炼有力。 (Biên tập viên đã lược bỏ những từ ngữ tu sức dài dòng rườm rà trong bản thảo gốc, giúp bài viết trở nên cô đọng và súc tích hơn.)", ["hsk6", "nuance"]),
    ("晦涩", "huìsè", "Tối nghĩa, khó hiểu trúc trắc (văn chương cổ, lý thuyết) [Hán Việt: HỐI SÁP - Tính từ]", "科普作家的本领在于把晦涩难懂的科学原理转化为通俗有趣的语言。 (Bản lĩnh của tác giả phổ biến khoa học nằm ở việc chuyển hóa những nguyên lý khoa học tối nghĩa khó hiểu thành ngôn ngữ đại chúng thú vị.)", ["hsk6", "nuance"]),
    ("棘手", "jíshǒu", "Gai góc, hóc búa khó giải quyết [Hán Việt: CỨC THỦ - Tính từ]", "面对这一极其棘手的法律纠纷，谈判团队展现出了高超的专业智慧。 (Đối mặt với vụ tranh chấp pháp lý vô cùng gai góc này, đội ngũ đàm phán đã thể hiện trí tuệ chuyên môn cao siêu.)", ["hsk6", "nuance"]),
    ("严峻", "yánjùn", "Nghiêm trọng, khắc nghiệt đầy thử thách (tình hình) [Hán Việt: NGHIÊM TUẤN - Tính từ]", "极端气候频发使全球粮食安全面临着前所未有的严峻考验。 (Khí hậu cực đoan xảy ra dồn dập khiến an ninh lương thực toàn cầu phải đối mặt với phép thử khắc nghiệt chưa từng có.)", ["hsk6", "nuance"]),
    ("急剧", "jíjù", "Nhanh mạnh, đột ngột biến đổi dữ dội [Hán Việt: CẤP KỊCH - Phó từ]", "随着冰川急剧消融，极地生态系统的平衡正受到严重威胁。 (Cùng với việc băng hà tan chảy dữ dội, sự cân bằng của hệ sinh thái vùng cực đang bị đe dọa nghiêm trọng.)", ["hsk6", "nuance"]),
    ("骤然", "zhòurán", "Đột ngột, thình lình không báo trước [Hán Việt: SẬU NHIÊN - Phó từ]", "狂风夹杂着暴雨骤然袭来，原本喧闹的街道瞬间变得空无一人。 (Gió cuồng kèm theo mưa bão đột ngột ập tới, con phố vốn ồn ào trong chớp mắt trở nên vắng tanh.)", ["hsk6", "nuance"]),
    ("悄然", "qiǎorán", "Lặng lẽ, âm thầm diễn ra không tiếng động [Hán Việt: TIỂU NHIÊN - Phó từ]", "春天的脚步悄然降临，枝头的新芽在微风中轻轻摇曳。 (Bước chân mùa xuân lặng lẽ ghé về, những chồi non đầu cành khẽ đung đưa trong làn gió nhẹ.)", ["hsk6", "nuance"]),
    ("俨然", "yǎnrán", "Chễm chệ, y hệt như thật, trang nghiêm [Hán Việt: NGHIỄM NHIÊN - Phó từ]", "经过几代人的植树造林，昔日的荒漠如今俨然变成了一片生机盎然的绿洲。 (Trải qua nhiều thế hệ trồng rừng, vùng hoang mạc năm xưa nay nghiễm nhiên biến thành một ốc đảo tràn đầy sức sống.)", ["hsk6", "nuance"]),
    ("姑且", "gūqiě", "Tạm thời, hãy khoan bàn sâu mà tạm chấp nhận [Hán Việt: CÔ THẢ - Phó từ]", "这项提案的细节姑且不论，单是其创新的思路就非常值得肯定。 (Khoan hãy bàn tới chi tiết của đề án này, chỉ riêng hướng tư duy đổi mới của nó thôi đã rất đáng ghi nhận rồi.)", ["hsk6", "nuance"]),
    ("固然", "gùrán", "Đành rằng, cố nhiên là đúng nhưng... [Hán Việt: CỐ NHIÊN - Liên từ]", "天赋固然重要，但后天的刻苦努力才是决定成败的关键。 (Đành rằng thiên phú là quan trọng, nhưng nỗ lực khổ luyện về sau mới là mấu chốt quyết định thành bại.)", ["hsk6", "nuance"]),
    ("诚然", "chéngrán", "Quả thực là vậy (Thừa nhận trước khi chuyển ý phản biện) [Hán Việt: THÀNH NHIÊN - Phó từ]", "诚然，技术进步带来了便利，但我们也不能忽视其引发的伦理困境。 (Quả thực tiến bộ công nghệ mang lại sự tiện lợi, nhưng chúng ta cũng không thể làm ngơ trước những tình thế tiến thoái lưỡng nan về đạo đức mà nó gây ra.)", ["hsk6", "nuance"]),
    ("倘若", "tǎngruò", "Giả sử như, nếu như (Dùng trong văn viết trang trọng) [Hán Việt: THẢNG NHƯỢC - Liên từ]", "倘若缺乏独立思考的能力，人就容易在海量信息中迷失方向。 (Giả sử thiếu đi năng lực tư duy độc lập, con người sẽ dễ dàng đánh mất phương hướng giữa biển thông tin khổng lồ.)", ["hsk6", "nuance"]),
    ("况且", "kuàngqiě", "Huống hồ, vả lại (Bổ sung thêm lý lẽ thuyết phục) [Hán Việt: HUỐNG THẢ - Liên từ]", "路途如此遥远，况且天气又十分恶劣，我们还是推迟出发吧。 (Đường sá xa xôi như vậy, huống hồ thời tiết lại vô cùng khắc nghiệt, chúng ta hãy hoãn việc xuất phát lại thôi.)", ["hsk6", "nuance"]),
    ("归根到底", "guīgēn dàodǐ", "Suy cho cùng, xét đến tận gốc rễ vấn đề [Hán Việt: QUY CĂN ĐÁO ĐỂ - Cụm phó từ]", "国家之间的竞争，归根到底是科技实力与高素质人才的竞争。 (Sự cạnh tranh giữa các quốc gia, suy cho cùng chính là sự cạnh tranh về thực lực khoa học công nghệ và nhân tài chất lượng cao.)", ["hsk6", "nuance"]),

    # Subtopic 3: Thành ngữ bốn chữ (Chengyu) cốt lõi trong đề thi HSK 6 (15)
    ("醍醐灌顶", "tíhú guàndǐng", "Đề hồ quán đỉnh (Khai sáng trí tuệ, giúp tỉnh ngộ chân lý ngay lập tức) [Hán Việt: ĐỀ HỒ QUÁN ĐỈNH - Thành ngữ]", "导师的一番深刻点拨如醍醐灌顶，让我瞬间理清了论文的逻辑框架。 (Lời điểm nhãn sâu sắc của giáo sư hướng dẫn như đề hồ quán đỉnh, giúp tôi lập tức làm sáng tỏ khung logic của luận văn.)", ["hsk6", "chengyu"]),
    ("苦心孤诣", "kǔxīn gūyì", "Khổ tâm cô nghệ (Dốc hết tâm huyết nghiên cứu đạt tới cảnh giới độc nhất) [Hán Việt: KHỔ TÂM CÔ NGHỆ - Thành ngữ]", "这位学者苦心孤诣数十年，终于完成了这部鸿篇巨制的古代文献校注。 (Vị học giả này đã khổ tâm cô nghệ suốt mấy chục năm, cuối cùng cũng hoàn thành bộ khảo đính văn hiến cổ đại đồ sộ này.)", ["hsk6", "chengyu"]),
    ("鞭辟入里", "biānpì rùlǐ", "Tiên tịch nhập lý (Phân tích sắc bén chạm tới tận cốt tủy của vấn đề) [Hán Việt: TIÊN TỊCH NHẬP LÝ - Thành ngữ]", "评论家对这部文学作品社会背景的剖析可谓鞭辟入里、发人深省。 (Sự phân tích của nhà phê bình về bối cảnh xã hội của tác phẩm văn học này có thể nói là sắc bén thấu tận cốt tủy, khiến người ta phải suy ngẫm sâu sắc.)", ["hsk6", "chengyu"]),
    ("振聋发聩", "zhènlóng fākuì", "Chấn lung phát quý (Lời nói hay tác phẩm có sức thức tỉnh mạnh mẽ lòng người) [Hán Việt: CHẤN LUNG PHÁT QUÝ - Thành ngữ]", "鲁迅先生的杂文犹如振聋发聩的警钟，唤醒了无数沉睡的国民。 (Tạp văn của tiên sinh Lỗ Tấn tựa như tiếng chuông cảnh tỉnh chấn động lòng người, đánh thức biết bao quốc dân đang say ngủ.)", ["hsk6", "chengyu"]),
    ("瑕不掩瑜", "xiábùyǎnyú", "Hà bất yểm du (Vết gợn nhỏ không che lấp được giá trị ngọc quý tổng thể) [Hán Việt: HÀ BẤT YỂM DU - Thành ngữ]", "这部电影在剪辑上虽有微小的瑕疵，但整体而言瑕不掩瑜，仍是一部佳作。 (Bộ phim này tuy có chút hạt sạn nhỏ ở khâu dựng phim, nhưng xét tổng thể thì vết nhỏ không che lấp được vẻ đẹp viên ngọc, vẫn là một tác phẩm xuất sắc.)", ["hsk6", "chengyu"]),
    ("脍炙人口", "kuàizhì rénkǒu", "Khoái chích nhân khẩu (Tác phẩm văn chương tuyệt hay được mọi người truyền tụng) [Hán Việt: KHOÁI CHÍCH NHÂN KHẨU - Thành ngữ]", "唐代诗人李白创作了许多脍炙人口、流传千古的经典诗篇。 (Thi nhân Lý Bạch thời Đường đã sáng tác rất nhiều vần thơ kinh điển được người đời truyền tụng suốt ngàn năm.)", ["hsk6", "chengyu"]),
    ("别具匠心", "biéjù jiàngxīn", "Biệt cụ tượng tâm (Có dụng ý nghệ thuật và sự sáng tạo độc đáo riêng biệt) [Hán Việt: BIỆT CỤ TƯỢNG TÂM - Thành ngữ]", "这座现代美术馆的采光设计别具匠心，将自然光影巧妙地融入展厅之中。 (Thiết kế lấy sáng của bảo tàng mỹ thuật hiện đại này mang dụng ý nghệ thuật độc đáo, khéo léo đưa ánh sáng tự nhiên hòa vào không gian trưng bày.)", ["hsk6", "chengyu"]),
    ("炉火纯青", "lúhuǒ chúnqīng", "Lô hỏa thuần thanh (Kỹ nghệ, học vấn đạt tới độ chín muồi hoàn hảo) [Hán Việt: LÔ HỎA THUẦN THANH - Thành ngữ]", "经过数十年的刻苦钻研，他的传统水墨画技艺已经达到了炉火纯青的境界。 (Trải qua hàng chục năm miệt mài nghiên cứu, kỹ nghệ vẽ tranh thủy mặc truyền thống của ông đã đạt tới cảnh giới chín muồi hoàn hảo.)", ["hsk6", "chengyu"]),
    ("曲高和寡", "qǔgāo hèguǎ", "Khúc cao họa quả (Tác phẩm hay tư tưởng quá cao siêu nên ít người thấu hiểu) [Hán Việt: KHÚC CAO HỌA QUẢ - Thành ngữ]", "过于先锋的实验戏剧往往因为脱离大众审美而陷入曲高和寡的尴尬境地。 (Kịch thực nghiệm quá mang tính tiên phong thường vì tách rời thẩm mỹ đại chúng mà rơi vào cảnh ngộ khúc cao họa quả ít người thưởng thức.)", ["hsk6", "chengyu"]),
    ("返璞归真", "fǎnpú guīzhēn", "Phản phác quy chân (Rũ bỏ sự hào nhoáng để trở về bản chất thuần khiết ban đầu) [Hán Việt: PHẢN PHÁC QUY CHÂN - Thành ngữ]", "晚年的他辞去了都市的繁华工作，隐居山林，过上了返璞归真的田园生活。 (Khi về già, ông từ bỏ công việc phồn hoa nơi đô thị, ẩn cư chốn sơn lâm để sống cuộc đời điền viên phản phác quy chân.)", ["hsk6", "chengyu"]),
    ("高瞻远瞩", "gāozhān yuǎnzhǔ", "Cao chiêm viễn chúc (Tầm nhìn chiến lược đứng cao trông xa vượt thời đại) [Hán Việt: CAO CHIÊM VIỄN CHÚC - Thành ngữ]", "决策者必须具备高瞻远瞩的战略眼光，才能在复杂的国际局势中把握方向。 (Người hoạch định chính sách phải có nhãn quan chiến lược nhìn xa trông rộng mới có thể nắm bắt phương hướng giữa cục diện quốc tế phức tạp.)", ["hsk6", "chengyu"]),
    ("融会贯通", "rónghuì guàntōng", "Dung hội quán thông (Tổng hợp nhiều nguồn tri thức để thấu suốt toàn diện) [Hán Việt: DUNG HỘI QUÁN THÔNG - Thành ngữ]", "真正的治学之道在于将不同学科的知识融会贯通，从而形成独立的见解。 (Con đường học thuật chân chính nằm ở việc dung hội quán thông tri thức của nhiều ngành khác nhau, từ đó hình thành kiến giải độc lập.)", ["hsk6", "chengyu"]),
    ("旁征博引", "pángzhēng bóyǐn", "Bàng trưng bác dẫn (Trích dẫn phong phú nhiều tư liệu làm luận cứ thuyết phục) [Hán Việt: BÀNG TRƯNG BÁC DẪN - Thành ngữ]", "教授在讲座中旁征博引，从古代典籍讲到现代科学，令听众赞叹不已。 (Trong buổi diễn giảng, giáo sư trích dẫn sâu rộng từ điển tịch cổ đại đến khoa học hiện đại, khiến thính giả tán thưởng không ngớt.)", ["hsk6", "chengyu"]),
    ("兼容并蓄", "jiānróng bìngxù", "Kiêm dung tịnh súc (Dung nạp và tiếp thu có chọn lọc nhiều tư tưởng khác nhau) [Hán Việt: KIÊM DUNG TỊNH SÚC - Thành ngữ]", "中华文明之所以历经数千年而不衰，正是因为具备兼容并蓄的博大胸怀。 (Sở dĩ văn minh Trung Hoa trải qua mấy ngàn năm mà không suy tàn chính là nhờ có tấm lòng rộng lớn dung nạp và tiếp thu tinh hoa muôn phương.)", ["hsk6", "chengyu"]),
    ("休戚与共", "xiūqī yǔgòng", "Hưu thích dữ cộng (Cùng chia sẻ buồn vui, gắn bó vận mệnh mật thiết với nhau) [Hán Việt: HƯU THÍCH DỮ CỘNG - Thành ngữ]", "人类生活在同一个地球村，各国人民早已成为休戚与共的命运共同体。 (Nhân loại cùng sống trong một ngôi làng toàn cầu, nhân dân các nước từ lâu đã trở thành cộng đồng chung vận mệnh gắn bó buồn vui có nhau.)", ["hsk6", "chengyu"]),

    # Subtopic 4: Tư duy triết lý, Văn hóa & Biện luận xã hội (25)
    ("底蕴", "dǐyùn", "Bề dày văn hóa, chiều sâu tích lũy nội hàm [Hán Việt: ĐỂ UẨN - Danh từ]", "这座千年古都拥有深厚的历史文化底蕴，每一条街巷都诉说着往昔的故事。 (Cố đô ngàn năm tuổi này sở hữu bề dày văn hóa lịch sử thâm sâu, mỗi con phố ngõ nhỏ đều kể lại câu chuyện của ngày xưa.)", ["hsk6", "philosophy"]),
    ("格调", "gédiào", "Phong cách nghệ thuật, phẩm cách thẩm mỹ [Hán Việt: CÁCH ĐIỆU - Danh từ]", "优秀的文学作品不仅追求语言形式的美感，更注重精神格调的高雅。 (Tác phẩm văn học xuất sắc không chỉ theo đuổi vẻ đẹp hình thức ngôn từ mà còn chú trọng sự thanh cao của phẩm cách tinh thần.)", ["hsk6", "philosophy"]),
    ("境界", "jìngjiè", "Cảnh giới tinh thần và tầm vóc nhận thức [Hán Việt: CẢNH GIỚI - Danh từ]", "无私奉献、不求回报，体现了一个人崇高的道德境界。 (Cống hiến vô tư không màng báo đáp thể hiện cảnh giới đạo đức cao thượng của một con người.)", ["hsk6", "philosophy"]),
    ("胸怀", "xiōnghuái", "Tấm lòng độ lượng, hoài bão lớn lao [Hán Việt: HUNG HOÀI - Danh từ]", "真正卓越的领导者总能以宽广的胸怀接纳不同的批评意见。 (Nhà lãnh đạo thực sự xuất chúng luôn có thể đón nhận những ý kiến phê bình khác nhau bằng tấm lòng rộng mở.)", ["hsk6", "philosophy"]),
    ("气魄", "qìpò", "Khí phách hiên ngang dám nghĩ dám làm [Hán Việt: KHÍ PHÁCH - Danh từ]", "改革者需要具备敢为人先的宏伟气魄与坚韧不拔的毅力。 (Người cải cách cần có khí phách hùng vĩ dám đi đầu và nghị lực kiên cường bất khuất.)", ["hsk6", "philosophy"]),
    ("伦理", "lúnlǐ", "Đạo lý luân thường, chuẩn mực đạo đức xã hội [Hán Việt: LUÂN LÝ - Danh từ]", "基因编辑技术的快速发展引发了科学界对生命伦理边界的深刻讨论。 (Sự phát triển nhanh chóng của công nghệ chỉnh sửa gen đã khơi dậy cuộc thảo luận sâu sắc trong giới khoa học về ranh giới đạo đức sinh học.)", ["hsk6", "philosophy"]),
    ("信仰", "xìnyǎng", "Đức tin, niềm tin lý tưởng tối cao [Hán Việt: TÍN NGƯỠNG - Danh từ]", "坚定的理想信仰是支撑人们在逆境中奋勇前行的强大精神支柱。 (Niềm tin lý tưởng kiên định là trụ cột tinh thần mạnh mẽ nâng đỡ con người dũng cảm tiến bước giữa nghịch cảnh.)", ["hsk6", "philosophy"]),
    ("良知", "liángzhī", "Lương tri, nhận thức đạo đức bẩm sinh [Hán Việt: LƯƠNG TRI - Danh từ]", "新闻工作者应当坚守职业道德底线，做社会良知的守护者。 (Người làm báo cần giữ vững giới hạn đạo đức nghề nghiệp, làm người bảo vệ lương tri của xã hội.)", ["hsk6", "philosophy"]),
    ("尊严", "zūnyán", "Phẩm giá, lòng tự tôn không thể xâm phạm [Hán Việt: TÔN NGHIÊM - Danh từ]", "任何人在法律面前都享有平等的权利与不可侵犯的人格尊严。 (Bất kỳ ai trước pháp luật đều được hưởng quyền lợi bình đẳng và phẩm giá nhân cách bất khả xâm phạm.)", ["hsk6", "philosophy"]),
    ("共鸣", "gòngmíng", "Sự đồng cảm, tiếng vang đồng điệu trong tâm hồn [Hán Việt: CỘNG MINH - Danh từ]", "真挚的艺术创作总能跨越国界与语言，引发人类心灵深处的强烈共鸣。 (Sáng tạo nghệ thuật chân thành luôn có thể vượt qua biên giới và ngôn ngữ để khơi dậy sự đồng cảm mãnh liệt nơi sâu thẳm tâm hồn nhân loại.)", ["hsk6", "philosophy"]),
    ("憧憬", "chōngjǐng", "Sự hướng vọng, mơ ước tươi đẹp về tương lai [Hán Việt: SUNG CẢNH - Động từ/Danh từ]", "大学毕业生们怀揣着对美好未来的无限憧憬，踏上了新的人生征程。 (Các sinh viên tốt nghiệp đại học ôm ấp niềm mơ ước vô hạn về tương lai tươi đẹp, bước lên hành trình nhân sinh mới.)", ["hsk6", "philosophy"]),
    ("敬畏", "jìngwèi", "Lòng kính sợ và tôn trọng trước tự nhiên hay quy luật [Hán Việt: KÍNH ÚY - Động từ]", "人类应当心存对大自然的敬畏之心，绝不能肆意索取和破坏生态。 (Nhân loại cần giữ lòng kính sợ đối với thiên nhiên, tuyệt đối không được đòi hỏi vô độ và phá hoại sinh thái.)", ["hsk6", "philosophy"]),
    ("缅怀", "miǎnhuái", "Tưởng nhớ, hoài niệm thành kính về người xưa hay lịch sử [Hán Việt: MIỄN HOÀI - Động từ]", "每年清明节，人们都会前往烈士陵园，深切缅怀为国捐躯的英雄先烈。 (Mỗi dịp tiết Thanh minh hàng năm, người dân đều tới nghĩa trang liệt sĩ để thành kính tưởng nhớ các bậc anh hùng đã hy sinh vì nước.)", ["hsk6", "philosophy"]),
    ("熏陶", "xūntáo", "Sự hun đúc, bồi dưỡng tâm hồn qua môi trường văn hóa [Hán Việt: HUÂN ĐÀO - Động từ/Danh từ]", "她自幼受到书香门第的艺术熏陶，养成了一种温文尔雅的气质。 (Từ nhỏ cô đã được hun đúc nghệ thuật trong gia đình thư hương thế gia, hình thành nên khí chất ôn hòa thanh nhã.)", ["hsk6", "philosophy"]),
    ("启迪", "qǐdí", "Khai mở, gợi mở trí tuệ và cảm hứng sáng tạo [Hán Việt: KHẢI ĐỊCH - Động từ/Danh từ]", "阅读先贤的哲学著作能够启迪心智，帮助我们看清纷繁世界的表象。 (Đọc tác phẩm triết học của các bậc tiên hiền có thể khai mở trí tuệ, giúp chúng ta nhìn thấu vẻ bề ngoài của thế giới phồn tạp.)", ["hsk6", "philosophy"]),
    ("鞭策", "biāncè", "Thúc giục, khích lệ bản thân không ngừng tiến bước [Hán Việt: TIÊN SÁCH - Động từ]", "前辈们的卓越成就时刻鞭策着年轻一代科研人员不断攀登科学高峰。 (Thành tựu trác việt của các bậc tiền bối luôn thúc giục thế hệ nhà nghiên cứu trẻ không ngừng chinh phục đỉnh cao khoa học.)", ["hsk6", "philosophy"]),
    ("蜕变", "tuìbiàn", "Lột xác, chuyển mình thay đổi hoàn toàn về chất [Hán Việt: THOÁI BIẾN - Động từ]", "历经无数次失败与磨砺，他终于完成了从青涩学子到行业领军人物的华丽蜕变。 (Trải qua vô số lần thất bại và rèn giũa, anh ấy cuối cùng đã hoàn thành màn lột xác ngoạn mục từ cậu sinh viên non nớt thành người dẫn đầu ngành.)", ["hsk6", "philosophy"]),
    ("升华", "shēnghuá", "Thăng hoa lên một tầm cao tinh thần mới [Hán Việt: THĂNG HOA - Động từ]", "作家将个人的苦难经历升华为对全人类命运的深切悲悯。 (Nhà văn đã thăng hoa những trải nghiệm khổ đau cá nhân thành niềm bi mẫn sâu sắc đối với vận mệnh toàn nhân loại.)", ["hsk6", "philosophy"]),
    ("沉淀", "chéndiàn", "Lắng đọng qua năm tháng để kết tinh giá trị [Hán Việt: TRẦM ĐIỆN - Động từ]", "真正优秀的文化作品往往需要经过岁月的沉淀，才能显现出不朽的价值。 (Những tác phẩm văn hóa thực sự xuất sắc thường cần trải qua sự lắng đọng của năm tháng mới bộc lộ rõ giá trị bất hủ.)", ["hsk6", "philosophy"]),
    ("凝聚", "níngjù", "Ngưng tụ, gắn kết sức mạnh tập thể [Hán Việt: NGƯNG TỤ - Động từ]", "这项宏伟的跨海大桥工程凝聚了成千上万名建设者的智慧与汗水。 (Công trình cầu vượt biển vĩ đại này đã kết tinh trí tuệ và mồ hôi của hàng vạn người xây dựng.)", ["hsk6", "philosophy"]),
    ("交融", "jiāoróng", "Giao thoa và hòa quyện chặt chẽ giữa các nền văn hóa [Hán Việt: GIAO DUNG - Động từ]", "东西方文化在历史长河中的碰撞与交融，催生了许多灿烂的艺术成果。 (Sự va chạm và giao thoa giữa văn hóa Đông - Tây trong dòng chảy lịch sử đã sản sinh ra nhiều thành tựu nghệ thuật rực rỡ.)", ["hsk6", "philosophy"]),
    ("传承", "chuánchéng", "Kế thừa và truyền nối di sản cho thế hệ mai sau [Hán Việt: TRUYỀN THỪA - Động từ]", "非遗传承人们用一生的坚守，让古老的手工技艺在现代社会焕发新生。 (Những nghệ nhân kế thừa di sản phi vật thể đã dùng sự kiên trì cả đời để giúp kỹ nghệ thủ công cổ xưa bừng sức sống mới trong xã hội hiện đại.)", ["hsk6", "philosophy"]),
    ("博弈", "bóyì", "Cuộc đấu trí chiến lược giữa các bên có lợi ích đan xen [Hán Việt: BÁC DỊCH - Danh từ/Động từ]", "国际贸易规则的制定往往伴随着各大经济体之间复杂而漫长的战略博弈。 (Việc xây dựng các quy tắc thương mại quốc tế thường đi kèm với cuộc đấu trí chiến lược phức tạp và lâu dài giữa các nền kinh tế lớn.)", ["hsk6", "philosophy"]),
    ("权衡", "quánhéng", "Cân nhắc thiệt hơn giữa các phương án đối lập [Hán Việt: QUYỀN HÀNH - Động từ]", "在推进城市化进程时，政府必须审慎权衡短期经济利益与长期生态保护。 (Khi thúc đẩy tiến trình đô thị hóa, chính phủ phải thận trọng cân nhắc giữa lợi ích kinh tế ngắn hạn và bảo vệ sinh thái dài hạn.)", ["hsk6", "philosophy"]),
    ("妥协", "tuǒxié", "Thỏa hiệp, nhượng bộ có nguyên tắc để đạt đồng thuận [Hán Việt: THỎA HIỆP - Động từ]", "在核心原则问题上我们绝不妥协，但在具体执行细节上可以保持灵活。 (Ở những vấn đề nguyên tắc cốt lõi chúng tôi tuyệt đối không thỏa hiệp, nhưng ở các chi tiết thực thi cụ thể thì có thể giữ sự linh hoạt.)", ["hsk6", "philosophy"]),
]


def build_all():
    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        registry = json.load(f)

    existing_ja = {w.strip().lower() for w in registry.get("vocabulary_index", {}).get("ja", {}).keys()}
    existing_zh = {w.strip().lower() for w in registry.get("vocabulary_index", {}).get("zh", {}).keys()}

    decks_spec = [
        {
            "filename": "deck_11_bjt_keigo_business.json",
            "name": "Tiếng Nhật Thương Mại BJT & Kính Ngữ (Keigo) Công Sở",
            "description": "Làm chủ 90 từ vựng kính ngữ (Tôn kính ngữ, Khiêm nhường ngữ), cụm từ đệm (Cushion words) và thuật ngữ giao tiếp thương mại chuẩn Nhật Bản, phục vụ kỳ thi BJT và làm việc tại doanh nghiệp Nhật.",
            "source_language": "ja",
            "target_language": "vi",
            "category": "business",
            "tags": ["bjt", "keigo", "business", "japanese", "office"],
            "subtopics": [
                "Tôn kính ngữ (Sonkeigo) & Khiêm nhường ngữ (Kenjougo)",
                "Văn hóa chào hỏi (Aisatsu) & Viết Email thương mại",
                "Từ đệm lịch sự (Kushon Kotoba) & Tiếp khách",
                "Họp hành, Báo cáo & Đàm phán hợp đồng",
            ],
            "cover_slug": "bjt_business_keigo",
            "expected_count": 90,
            "raw": deck_11_raw,
        },
        {
            "filename": "deck_12_it_passport_brse.json",
            "name": "Tiếng Nhật CNTT & Kỹ Sư Cầu Nối (BrSE / Kỳ Thi IT Passport)",
            "description": "Hệ thống 100 thuật ngữ tiếng Nhật chuyên ngành Công nghệ thông tin, quy trình phát triển phần mềm (Waterfall/Agile), tài liệu thiết kế và quản lý dự án dành cho Kỹ sư cầu nối (BrSE) và thí sinh thi IT Passport (IP/FE).",
            "source_language": "ja",
            "target_language": "vi",
            "category": "business",
            "tags": ["it-passport", "brse", "software", "japanese", "tech"],
            "subtopics": [
                "Đặc tả yêu cầu & Thiết kế hệ thống (Youken Teigi / Sekkei)",
                "Lập trình, Kiểm thử & Triển khai (Jissou / Tesuto / Ikou)",
                "Quản lý dự án, Tiến độ & Hou-Ren-Sou",
                "Cơ sở dữ liệu, Mạng & Bảo mật thông tin (Jouhou Security)",
            ],
            "cover_slug": "japanese_it_passport_brse",
            "expected_count": 100,
            "raw": deck_12_raw,
        },
        {
            "filename": "deck_13_tokutei_ginou_food.json",
            "name": "Từ Vựng Kỳ Thi Kỹ Năng Đặc Định (Tokutei Ginou) - Nhà Hàng & Chế Biến Thực Phẩm",
            "description": "Tổng hợp 90 từ vựng chuyên môn bám sát giáo trình ôn thi Kỹ năng đặc định (Tokutei Ginou) ngành Dịch vụ ăn uống (Gaishoku) và Chế biến thực phẩm (Inshokuryouhin Seizou): vệ sinh HACCP, nấu nướng và phục vụ.",
            "source_language": "ja",
            "target_language": "vi",
            "category": "daily",
            "tags": ["tokutei-ginou", "food-service", "culinary", "japanese", "exam"],
            "subtopics": [
                "Quản lý vệ sinh an toàn thực phẩm & Ngộ độc (HACCP)",
                "Nguyên liệu, Dụng cụ bếp & Phương pháp chế biến",
                "Nghiệp vụ phục vụ nhà hàng & Chăm sóc khách hàng",
                "An toàn lao động & Quy định tại xưởng chế biến",
            ],
            "cover_slug": "tokutei_ginou_food_service",
            "expected_count": 90,
            "raw": deck_13_raw,
        },
        {
            "filename": "deck_14_hsk2_standard.json",
            "name": "Từ Vựng HSK 2 Chuẩn - Giao Tiếp Mở Rộng Sơ Cấp",
            "description": "Trọn bộ 100 từ vựng HSK 2 trọng tâm kèm Pinyin chuẩn, âm Hán Việt và câu ví dụ thực tế, giúp người học mở rộng vốn từ giao tiếp sơ cấp và đạt điểm tuyệt đối kỳ thi HSK 2.",
            "source_language": "zh",
            "target_language": "vi",
            "category": "hsk_2",
            "tags": ["hsk", "hsk2", "chinese", "elementary", "pinyin"],
            "subtopics": [
                "Hoạt động thường ngày, Sở thích & Thể thao",
                "Thời tiết, Sức khỏe & Cảm xúc cá nhân",
                "Phương hướng, Giao thông & Khoảng cách",
                "Phó từ chỉ mức độ, Liên từ & Trợ từ động thái",
            ],
            "cover_slug": "hsk2_standard_elementary",
            "expected_count": 100,
            "raw": deck_14_raw,
        },
        {
            "filename": "deck_15_hsk6_mastery.json",
            "name": "Từ Vựng & Thành Ngữ HSK 6 Tinh Hoa - Văn Học, Triết Lý & Hùng Biện",
            "description": "Tuyển tập 100 từ vựng học thuật cao cấp và thành ngữ bốn chữ (Chengyu) cấp độ HSK 6, giúp người học phân biệt từ cận nghĩa, đọc hiểu văn bản báo chí - văn học và viết tóm tắt luận văn xuất sắc.",
            "source_language": "zh",
            "target_language": "vi",
            "category": "hsk_6",
            "tags": ["hsk", "hsk6", "chinese", "advanced", "chengyu"],
            "subtopics": [
                "Động từ & Danh từ học thuật cấp độ C2",
                "Tính từ & Phó từ diễn đạt sắc thái tinh tế",
                "Thành ngữ bốn chữ (Chengyu) cốt lõi trong đề thi HSK 6",
                "Tư duy triết lý, Văn hóa & Biện luận xã hội",
            ],
            "cover_slug": "hsk6_mastery_chengyu",
            "expected_count": 100,
            "raw": deck_15_raw,
        },
    ]

    seen_ja = set()
    seen_zh = set()
    has_error = False

    for spec in decks_spec:
        lang = spec["source_language"]
        cards = make_cards(spec["raw"], spec["tags"][:2])
        front_list = [c["front"].strip() for c in cards]

        # Check count
        if len(cards) != spec["expected_count"]:
            print(f"[ERROR] {spec['filename']}: expected {spec['expected_count']} cards, got {len(cards)}")
            has_error = True

        # Check internal duplicates
        if len(set(front_list)) != len(front_list):
            dups = [w for w in set(front_list) if front_list.count(w) > 1]
            print(f"[ERROR] {spec['filename']} has internal duplicates: {dups}")
            has_error = True

        # Check against registry and across batch
        reg_set = existing_ja if lang == "ja" else existing_zh
        batch_set = seen_ja if lang == "ja" else seen_zh

        reg_dups = [w for w in front_list if w.lower() in reg_set]
        batch_dups = [w for w in front_list if w.lower() in batch_set]

        if reg_dups:
            print(f"[ERROR] {spec['filename']} has registry duplicates: {reg_dups}")
            has_error = True
        if batch_dups:
            print(f"[ERROR] {spec['filename']} has cross-deck batch duplicates: {batch_dups}")
            has_error = True

        for w in front_list:
            batch_set.add(w.lower())

        deck_json = {
            "decks": [
                {
                    "name": spec["name"],
                    "description": spec["description"],
                    "source_language": spec["source_language"],
                    "target_language": spec["target_language"],
                    "category": spec["category"],
                    "tags": spec["tags"],
                    "subtopics": spec["subtopics"],
                    "image_path": f"{COVERS_DIR}\\{spec['cover_slug']}.png",
                    "front_fields": ["word", "phonetic"],
                    "back_fields": ["meaning", "example"],
                    "cards": cards,
                }
            ]
        }

        out_path = os.path.join(TMP_DIR, spec["filename"])
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(deck_json, f, ensure_ascii=False, indent=2)

        print(f"[OK] Wrote {out_path} ({len(cards)} cards, 0 reg dups, 0 batch dups)")

    if has_error:
        raise SystemExit(1)


if __name__ == "__main__":
    build_all()
