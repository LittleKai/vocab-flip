import os
import sys
import json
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
# 1. Từ Vựng Tiếng Anh Du Lịch Bỏ Túi (020F5808) - Cần thêm 40 thẻ (60 -> 100)
# ----------------------------------------------------------------------
TRAVEL_EN_NEW = [
    ("boarding pass", "/ˈbɔːdɪŋ pɑːs/", "thẻ lên máy bay", "Please have your boarding pass and passport ready at the gate. (Vui lòng chuẩn bị sẵn thẻ lên máy bay và hộ chiếu tại cửa khởi hành.)"),
    ("itinerary", "/aɪˈtɪnərəri/", "lịch trình chuyến đi", "The travel agency sent us a detailed seven-day itinerary. (Công ty du lịch đã gửi cho chúng tôi một lịch trình chi tiết trong 7 ngày.)"),
    ("layover", "/ˈleɪəʊvə(r)/", "thời gian quá cảnh / chờ nối chuyến", "We had a four-hour layover in Singapore before flying to Sydney. (Chúng tôi có 4 tiếng quá cảnh tại Singapore trước khi bay sang Sydney.)"),
    ("carry-on luggage", "/ˌkæri ɒn ˈlʌɡɪdʒ/", "hành lý xách tay", "Passengers are permitted one carry-on luggage and one personal item. (Hành khách được mang theo một kiện hành lý xách tay và một vật dụng cá nhân.)"),
    ("baggage carousel", "/ˈbæɡɪdʒ ˌkærəˈsel/", "băng chuyền hành lý", "Wait near baggage carousel number 3 for your suitcases. (Hãy đợi gần băng chuyền hành lý số 3 để lấy vali.)"),
    ("customs declaration", "/ˈkʌstəmz ˌdekləˈreɪʃn/", "tờ khai hải quan", "You must fill out a customs declaration form before landing. (Bạn phải điền tờ khai hải quan trước khi hạ cánh.)"),
    ("duty-free shop", "/ˌdjuːti ˈfriː ʃɒp/", "cửa hàng miễn thuế", "She bought perfume and chocolates at the duty-free shop. (Cô ấy đã mua nước hoa và sô-cô-la tại cửa hàng miễn thuế.)"),
    ("currency exchange", "/ˈkʌrənsi ɪksˈtʃeɪndʒ/", "quầy đổi tiền ngoại tệ", "Where is the nearest currency exchange booth in this terminal? (Quầy đổi ngoại tệ gần nhất ở nhà ga này nằm ở đâu?)"),
    ("complimentary breakfast", "/ˌkɒmplɪˈmentri ˈbrekfəst/", "bữa sáng miễn phí đi kèm", "The room rate includes a complimentary breakfast buffet. (Giá phòng đã bao gồm tiệc buffet sáng miễn phí.)"),
    ("front desk", "/ˌfrʌnt ˈdesk/", "quầy lễ tân khách sạn", "Call the front desk if you need extra towels or pillows. (Hãy gọi quầy lễ tân nếu bạn cần thêm khăn tắm hoặc gối.)"),
    ("wake-up call", "/ˈweɪk ʌp kɔːl/", "cuộc gọi báo thức khách sạn", "I requested a wake-up call for 6:00 AM tomorrow. (Tôi đã yêu cầu một cuộc gọi báo thức lúc 6 giờ sáng mai.)"),
    ("housekeeping", "/ˈhaʊskiːpɪŋ/", "bộ phận dọn phòng", "Housekeeping cleans the suites and replaces linens daily. (Bộ phận dọn phòng sẽ dọn dẹp các phòng và thay khăn trải giường mỗi ngày.)"),
    ("concierge", "/kɒnˈsieəʒ/", "nhân viên hỗ trợ khách hàng cao cấp", "The concierge recommended a wonderful local seafood restaurant. (Nhân viên hỗ trợ khách đã giới thiệu một nhà hàng hải sản địa phương tuyệt vời.)"),
    ("amenities", "/əˈmiːnətiz/", "tiện nghi khách sạn (hồ bơi, gym, spa)", "The resort offers outstanding amenities including an infinity pool. (Khu nghỉ dưỡng cung cấp các tiện nghi vượt trội bao gồm hồ bơi vô cực.)"),
    ("room service", "/ˈruːm sɜːvɪs/", "dịch vụ phục vụ ăn uống tại phòng", "We ordered late-night room service after arriving at the hotel. (Chúng tôi đã gọi dịch vụ ăn tại phòng đêm muộn sau khi đến khách sạn.)"),
    ("subway map", "/ˈsʌbweɪ mæp/", "bản đồ tàu điện ngầm", "Check the subway map to see which line goes to Central Station. (Hãy xem bản đồ tàu điện ngầm để biết tuyến nào đến Ga Trung tâm.)"),
    ("fare", "/feə(r)/", "tiền vé xe / tàu", "How much is the bus fare to the city center? (Giá vé xe buýt vào trung tâm thành phố là bao nhiêu?)"),
    ("one-way ticket", "/ˌwʌn weɪ ˈtɪkɪt/", "vé một chiều", "A one-way ticket is cheaper if you are not returning today. (Vé một chiều rẻ hơn nếu hôm nay bạn không quay về.)"),
    ("round-trip ticket", "/ˌraʊnd trɪp ˈtɪkɪt/", "vé khứ hồi", "Buying a round-trip ticket saves you twenty percent. (Mua vé khứ hồi giúp bạn tiết kiệm được 20%.)"),
    ("pedestrian zone", "/pəˈdestriən zəʊn/", "khu phố đi bộ", "Cars are not allowed in the historic pedestrian zone. (Xe hơi không được phép đi vào khu phố đi bộ lịch sử.)"),
    ("scenic route", "/ˌsiːnɪk ˈruːt/", "tuyến đường ngắm cảnh đẹp", "We chose the scenic route through the mountain pass. (Chúng tôi đã chọn tuyến đường ngắm cảnh đi qua đèo núi.)"),
    ("sightseeing tour", "/ˈsaɪtsiːɪŋ tʊə(r)/", "chuyến tham quan ngắm cảnh", "The double-decker bus provides a two-hour sightseeing tour. (Xe buýt hai tầng cung cấp một chuyến tham quan ngắm cảnh kéo dài hai tiếng.)"),
    ("local specialty", "/ˈləʊkl ˈspeʃəlti/", "đặc sản địa phương", "Steamed crab is a famous local specialty in this coastal village. (Cua hấp là đặc sản địa phương nổi tiếng ở ngôi làng ven biển này.)"),
    ("souvenir", "/ˌsuːvəˈnɪə(r)/", "quà lưu niệm", "I bought miniature ceramic pagodas as souvenirs for my colleagues. (Tôi đã mua những ngôi chùa gốm thu nhỏ làm quà lưu niệm cho đồng nghiệp.)"),
    ("street vendor", "/ˈstriːt ˌvendə(r)/", "người bán hàng rong lề đường", "The street vendor sells delicious fresh tropical fruit smoothies. (Người bán hàng rong bán sinh tố trái cây nhiệt đới tươi rất ngon.)"),
    ("seafood platter", "/ˈsiːfuːd ˌplætə(r)/", "đĩa hải sản tổng hợp", "We ordered a giant seafood platter with oysters and grilled prawns. (Chúng tôi đã gọi một đĩa hải sản lớn gồm hàu và tôm nướng.)"),
    ("beverage", "/ˈbevərɪdʒ/", "thức uống / đồ giải khát", "Alcoholic beverages are not served to customers under eighteen. (Đồ uống có cồn không được phục vụ cho khách hàng dưới 18 tuổi.)"),
    ("bill / check", "/bɪl / tʃek/", "hóa đơn thanh toán", "Could we please have the bill, waiter? (Bồi bàn ơi, vui lòng cho chúng tôi xin hóa đơn thanh toán?)"),
    ("gratuity / tip", "/ɡrəˈtjuːəti / tɪp/", "tiền boa cho nhân viên phục vụ", "A fifteen percent gratuity is customary in local diners. (Tiền boa 15% là thông lệ phổ biến tại các quán ăn địa phương.)"),
    ("pharmacy", "/ˈfɑːməsi/", "hiệu thuốc tây", "Is there a 24-hour pharmacy nearby? (Gần đây có hiệu thuốc tây nào mở cửa 24 giờ không?)"),
    ("first-aid kit", "/ˌfɜːst ˈeɪd kɪt/", "hộp sơ cứu y tế", "Always pack a compact first-aid kit when going trekking. (Luôn mang theo hộp sơ cứu nhỏ gọn khi đi leo núi dã ngoại.)"),
    ("sunstroke", "/ˈsʌnstrəʊk/", "say nắng", "Drink plenty of water to avoid getting sunstroke on the beach. (Hãy uống nhiều nước để tránh bị say nắng khi ở bãi biển.)"),
    ("motion sickness", "/ˈməʊʃn ˌsɪknəs/", "say xe / say sóng biển", "Take a pill before boarding the ferry to prevent motion sickness. (Uống một viên thuốc trước khi lên phà để chống say sóng.)"),
    ("emergency exit", "/ɪˈmɜːdʒənsi ˈeksɪt/", "lối thoát hiểm khẩn cấp", "Locate the nearest emergency exit as soon as you board the train. (Hãy xác định lối thoát hiểm gần nhất ngay khi bạn lên tàu hỏa.)"),
    ("lost and found", "/ˌlɒst ənd ˈfaʊnd/", "quầy đồ thất lạc tìm kiếm", "Report your missing backpack to the airport lost and found office. (Hãy báo cáo chiếc ba lô bị mất của bạn tại quầy tìm đồ thất lạc sân bay.)"),
    ("embassy", "/ˈembəsi/", "đại sứ quán", "Contact your national embassy immediately if your passport is stolen. (Hãy liên hệ đại sứ quán quốc gia bạn ngay nếu hộ chiếu bị đánh cắp.)"),
    ("travel insurance", "/ˈtrævl ɪnˌʃʊərəns/", "bảo hiểm du lịch quốc tế", "Travel insurance covers medical expenses and flight cancellations. (Bảo hiểm du lịch chi trả các chi phí y tế và hủy chuyến bay.)"),
    ("power adapter", "/ˈpaʊər əˌdæptə(r)/", "đầu chuyển đổi ổ cắm điện", "Remember to bring a universal power adapter for your chargers. (Nhớ mang theo đầu chuyển đổi ổ cắm đa năng cho các củ sạc.)"),
    ("SIM card", "/ˈsɪm kɑːd/", "thẻ SIM điện thoại", "You can purchase a tourist data SIM card right at arrivals. (Bạn có thể mua thẻ SIM dữ liệu du lịch ngay tại sảnh đến.)"),
    ("valuable", "/ˈvæljuəbl/", "đồ vật quý giá / tư trang đắt tiền", "Store your jewelry and other valuables in the hotel safety deposit box. (Hãy cất giữ trang sức và đồ đạc có giá trị trong két sắt khách sạn.)")
]

# ----------------------------------------------------------------------
# 2. Từ Vựng TOEIC Cốt Lõi - Văn Phòng (09248963) - Cần thêm 40 thẻ (60 -> 100)
# ----------------------------------------------------------------------
OFFICE_TOEIC_NEW = [
    ("board of directors", "/ˌbɔːd əv dəˈrektəz/", "hội đồng quản trị", "The board of directors approved the annual operating budget. (Hội đồng quản trị đã phê duyệt ngân sách hoạt động hàng năm.)"),
    ("memorandum", "/ˌmeməˈrændəm/", "thông báo nội bộ / bản ghi nhớ", "The CEO circulated a memorandum regarding the remote work policy. (Tổng giám đốc đã gửi một thông báo nội bộ về chính sách làm việc từ xa.)"),
    ("headquarters", "/ˌhedˈkwɔːtəz/", "trụ sở chính công ty", "The corporation will relocate its global headquarters next quarter. (Tập đoàn sẽ chuyển trụ sở chính toàn cầu vào quý tới.)"),
    ("subsidiary", "/səbˈsɪdiəri/", "công ty con", "The multinational conglomerate founded two new Asian subsidiaries. (Tập đoàn đa quốc gia đã thành lập hai công ty con mới tại Châu Á.)"),
    ("turnover rate", "/ˈtɜːnəʊvə reɪt/", "tỷ lệ luân chuyển nhân sự", "Improving benefits helped lower the company's annual turnover rate. (Cải thiện phúc lợi đã giúp giảm tỷ lệ nhảy việc hàng năm của công ty.)"),
    ("probationary period", "/prəˈbeɪʃənri ˈpɪəriəd/", "thời gian thử việc", "New hires undergo a mandatory three-month probationary period. (Nhân viên mới phải trải qua thời gian thử việc bắt buộc ba tháng.)"),
    ("workstation", "/ˈwɜːksteɪʃn/", "vị trí / bàn làm việc", "Each workstation is equipped with ergonomic dual-monitor setups. (Mỗi bàn làm việc đều được trang bị màn hình kép công thái học.)"),
    ("clerical", "/ˈklerɪkl/", "thuộc công việc văn phòng / giấy tờ", "Automating document scanning reduced clerical workload significantly. (Tự động hóa quét tài liệu đã giảm đáng kể khối lượng công việc giấy tờ.)"),
    ("quarterly review", "/ˌkwɔːtəli rɪˈvjuː/", "đánh giá định kỳ hàng quý", "Managers conduct a quarterly review of departmental key performance indicators. (Các nhà quản lý thực hiện đánh giá hàng quý về các chỉ số KPI của phòng ban.)"),
    ("appraisal", "/əˈpreɪzl/", "sự đánh giá hiệu suất nhân viên", "Annual performance appraisals determine salary raises and promotions. (Đánh giá hiệu suất hàng năm quyết định việc tăng lương và thăng chức.)"),
    ("reimbursement form", "/ˌriːɪmˈbɜːsmənt fɔːm/", "mẫu đơn thanh toán lại chi phí", "Submit your travel expense receipts with the reimbursement form. (Hãy nộp các hóa đơn công tác kèm theo mẫu đơn xin thanh toán chi phí.)"),
    ("invoice", "/ˈɪnvɔɪs/", "hóa đơn thương mại đòi tiền", "The vendor issued an invoice with net-30 payment terms. (Nhà cung cấp đã phát hành hóa đơn với điều khoản thanh toán trong 30 ngày.)"),
    ("statement of account", "/ˌsteɪtmənt əv əˈkaʊnt/", "bản sao kê tài khoản", "The finance department reconciles monthly bank statements of account. (Bộ phận tài chính đối chiếu các bản sao kê tài khoản ngân hàng hàng tháng.)"),
    ("auditor", "/ˈɔːdɪtə(r)/", "kiểm toán viên", "External auditors examined our ledger for statutory compliance. (Các kiểm toán viên độc lập đã kiểm tra sổ cái để đảm bảo tuân thủ luật định.)"),
    ("procurement", "/prəˈkjʊəmənt/", "hoạt động mua sắm cung ứng vật tư", "The procurement team negotiated bulk discount rates on office supplies. (Bộ phận mua sắm đã đàm phán mức chiết khấu mua sỉ văn phòng phẩm.)"),
    ("supplier", "/səˈplaɪə(r)/", "nhà cung cấp đối tác", "We transitioned to a local supplier to shorten delivery timelines. (Chúng tôi đã chuyển sang một nhà cung cấp địa phương để rút ngắn thời gian giao hàng.)"),
    ("inventory audit", "/ˈɪnvəntri ˈɔːdɪt/", "hoạt động kiểm kê kho hàng", "The warehouse will remain closed this Saturday for the annual inventory audit. (Nhà kho sẽ đóng cửa vào thứ Bảy này để kiểm kê hàng tồn kho thường niên.)"),
    ("logistics", "/ləˈdʒɪstɪks/", "hoạt động hậu cần / vận chuyển", "Streamlining logistics reduced overall supply chain bottlenecks. (Hợp lý hóa hậu cần đã giảm bớt các nút thắt trong chuỗi cung ứng.)"),
    ("dispatch", "/dɪˈspætʃ/", "gửi đi / xuất phát hàng hóa", "Orders placed before noon are dispatched on the same business day. (Các đơn hàng đặt trước buổi trưa sẽ được xuất gửi ngay trong ngày làm việc.)"),
    ("consignment", "/kənˈsaɪnmənt/", "lô hàng gửi đi", "A consignment of electronic components arrived undamaged this morning. (Một lô hàng linh kiện điện tử đã đến nơi an toàn vào sáng nay.)"),
    ("customer satisfaction", "/ˌkʌstəmə sætɪsˈfækʃn/", "sự hài lòng của khách hàng", "Surveys revealed high customer satisfaction across all service touchpoints. (Các khảo sát cho thấy mức độ hài lòng của khách hàng rất cao ở mọi điểm chạm dịch vụ.)"),
    ("clientele", "/ˌkliːənˈtel/", "tập khách hàng thân thiết", "The boutique agency caters specifically to corporate clientele. (Công ty chuyên phục vụ tập khách hàng doanh nghiệp.)"),
    ("inquiry", "/ɪnˈkwaɪəri/", "thắc mắc / yêu cầu giải đáp", "Our support desk promptly handles email inquiries within two hours. (Bàn hỗ trợ giải quyết nhanh chóng các thắc mắc qua email trong vòng hai giờ.)"),
    ("complaint resolution", "/kəmˈpleɪnt ˌrezəˈluːʃn/", "sự giải quyết khiếu nại", "Effective complaint resolution restores customer loyalty and trust. (Giải quyết khiếu nại hiệu quả sẽ khôi phục lòng trung thành và niềm tin của khách hàng.)"),
    ("confidentiality agreement", "/ˌkɒnfɪˌdenʃiˈæləti əˈɡriːmənt/", "thỏa thuận bảo mật thông tin (NDA)", "All contractors signed a strict confidentiality agreement before starting. (Tất cả nhà thầu đều ký thỏa thuận bảo mật nghiêm ngặt trước khi bắt đầu.)"),
    ("breach of contract", "/ˌbriːtʃ əv ˈkɒntrækt/", "sự vi phạm hợp đồng", "Failing to deliver goods on schedule constitutes a material breach of contract. (Không giao hàng đúng hẹn cấu thành hành vi vi phạm hợp đồng nghiêm trọng.)"),
    ("binding", "/ˈbaɪndɪŋ/", "có tính ràng buộc pháp lý", "The signatures make this memorandum of understanding legally binding. (Các chữ ký làm cho biên bản ghi nhớ này có tính ràng buộc pháp lý.)"),
    ("clause", "/klɔːz/", "điều khoản trong văn bản luật", "Review clause seven regarding intellectual property rights carefully. (Hãy xem xét kỹ điều khoản số 7 liên quan đến quyền sở hữu trí tuệ.)"),
    ("stipulate", "/ˈstɪpjuleɪt/", "quy định / nêu rõ điều kiện", "The contract stipulates that revisions require written consent. (Hợp đồng quy định rằng các sửa đổi phải có sự chấp thuận bằng văn bản.)"),
    ("arbitration", "/ˌɑːbɪˈtreɪʃn/", "sự phân xử / trọng tài kinh tế", "Disputes between parties will be resolved through commercial arbitration. (Các tranh chấp giữa hai bên sẽ được giải quyết thông qua trọng tài thương mại.)"),
    ("indemnity", "/ɪnˈdemnəti/", "sự bồi thường thiệt hại", "The supplier provided an indemnity against potential patent infringements. (Nhà cung cấp đã đưa ra cam kết bồi thường trước các vi phạm bằng sáng chế có thể xảy ra.)"),
    ("compliance officer", "/kəmˈplaɪəns ˈɒfɪsə(r)/", "cán bộ thanh tra tuân thủ", "The compliance officer verifies that company practices adhere to safety laws. (Cán bộ tuân thủ kiểm tra xem các hoạt động của công ty có tuân thủ luật an toàn không.)"),
    ("statutory", "/ˈstætʃətri/", "theo luật định / đúng luật quy định", "Employers must fulfill statutory obligations regarding pension contributions. (Người sử dụng lao động phải hoàn thành nghĩa vụ theo luật định về đóng bảo hiểm hưu trí.)"),
    ("shareholders' meeting", "/ˈʃeəhəʊldəz ˈmiːtɪŋ/", "đại hội đồng cổ đông", "The annual shareholders' meeting will vote on the proposed dividend payout. (Đại hội đồng cổ đông thường niên sẽ bỏ phiếu về mức chi trả cổ tức được đề xuất.)"),
    ("dividend", "/ˈdɪvɪdend/", "cổ tức chi trả cho cổ đông", "Investors welcomed the company's decision to distribute a record dividend. (Các nhà đầu tư hoan nghênh quyết định phân phối mức cổ tức kỷ lục của công ty.)"),
    ("venture capital", "/ˌventʃə ˈkæpɪtl/", "vốn đầu tư mạo hiểm", "The tech startup secured five million dollars in Series A venture capital. (Công ty khởi nghiệp công nghệ đã nhận được 5 triệu đô vốn đầu tư mạo hiểm vòng Series A.)"),
    ("market penetration", "/ˌmɑːkɪt penəˈtreɪʃn/", "sự thâm nhập thị trường", "Aggressive pricing facilitated rapid market penetration across Southeast Asia. (Chính sách giá cạnh tranh đã tạo điều kiện thâm nhập thị trường nhanh chóng ở Đông Nam Á.)"),
    ("feasibility study", "/ˌfiːzəˈbɪləti ˈstʌdi/", "nghiên cứu tính khả thi dự án", "A thorough feasibility study proved the proposed solar plant was viable. (Một nghiên cứu khả thi toàn diện đã chứng minh nhà máy năng lượng mặt trời đề xuất là khả thi.)"),
    ("benchmark", "/ˈbentʃmɑːk/", "chuẩn mực / tiêu chuẩn đối sánh", "Our customer retention rates serve as an industry benchmark. (Tỷ lệ giữ chân khách hàng của chúng tôi đóng vai trò là tiêu chuẩn đối sánh của ngành.)"),
    ("synergy", "/ˈsɪnədʒi/", "hiệu quả cộng hưởng hợp tác", "The corporate merger created substantial cost-saving synergies. (Vụ sáp nhập doanh nghiệp đã tạo ra hiệu quả cộng hưởng tiết kiệm chi phí đáng kể.)")
]

# ----------------------------------------------------------------------
# 3. IELTS Academic Band 7.0+ (1660EA44) - Cần thêm 50 thẻ (50 -> 100)
# ----------------------------------------------------------------------
IELTS_ACADEMIC_NEW = [
    ("biodegradability", "/ˌbaɪəʊdɪˌɡreɪdəˈbɪləti/", "khả năng phân hủy sinh học tự nhiên", "Packaging materials are rigorously tested for their environmental biodegradability. (Các vật liệu đóng gói được kiểm tra nghiêm ngặt về khả năng phân hủy sinh học trong môi trường.)"),
    ("desalination plant", "/diːˌsælɪˈneɪʃn plɑːnt/", "nhà máy khử muối nước biển thành nước ngọt", "The arid coastal city constructed a multi-stage desalination plant. (Thành phố ven biển khô hạn đã xây dựng một nhà máy khử muối đa tầng.)"),
    ("endangered habitat", "/ɪnˌdeɪndʒəd ˈhæbɪtæt/", "sinh cảnh sống đang bị đe dọa biến mất", "Encroachment by agricultural expansion destroys fragile and endangered habitats. (Sự xâm lấn của mở rộng nông nghiệp phá hủy các sinh cảnh sống mỏng manh đang bị đe dọa.)"),
    ("poaching", "/ˈpəʊtʃɪŋ/", "nạn săn bắt thú hoang dã trái phép", "Rangers employ thermal drones to counteract nighttime rhino poaching. (Lực lượng kiểm lâm sử dụng máy bay không người lái cảm biến nhiệt để chống nạn săn trộm tê giác ban đêm.)"),
    ("ecotourism", "/ˈiːkəʊtʊərɪzəm/", "du lịch sinh thái có trách nhiệm", "Sustainable ecotourism generates vital revenue for indigenous conservationists. (Du lịch sinh thái bền vững tạo ra nguồn doanh thu thiết yếu cho các nhà bảo tồn bản địa.)"),
    ("biofuel", "/ˈbaɪəʊfjuːəl/", "nhiên liệu sinh học sạch", "Aviation companies are experimenting with algae-derived biofuel blends. (Các hãng hàng không đang thử nghiệm các hỗn hợp nhiên liệu sinh học có nguồn gốc từ tảo.)"),
    ("carbon tax", "/ˈkɑːbən tæks/", "thuế khí thải carbon", "Implementing a progressive carbon tax incentivizes corporations to cut emissions. (Áp dụng thuế carbon lũy tiến khuyến khích các tập đoàn cắt giảm khí thải.)"),
    ("affluent society", "/ˈæfluənt səˈsaɪəti/", "xã hội phát triển giàu có sung túc", "Affluent societies frequently generate disproportionate per capita waste volumes. (Các xã hội giàu có thường tạo ra khối lượng rác thải bình quân đầu người cao bất cân xứng.)"),
    ("meteorological station", "/ˌmiːtiərəˈlɒdʒɪkl ˈsteɪʃn/", "trạm quan trắc khí tượng thủy văn", "The isolated meteorological station transmits real-time atmospheric readings. (Trạm khí tượng biệt lập truyền dữ liệu khí quyển theo thời gian thực.)"),
    ("glacier retreat", "/ˈɡlæsiə rɪˌtriːt/", "sự rút lui / tan chảy lùi của sông băng", "Satellite imagery provides irrefutable evidence of accelerating glacier retreat. (Hình ảnh vệ tinh cung cấp bằng chứng không thể chối cãi về sự tan lùi nhanh chóng của sông băng.)"),
    ("sea level rise", "/ˈsiː levl raɪz/", "hiện tượng nước biển dâng cao", "Low-lying island nations face catastrophic displacement from relentless sea level rise. (Các quốc đảo trũng thấp đối mặt nguy cơ di dời thảm khốc do nước biển dâng không ngừng.)"),
    ("coral bleaching", "/ˈkɒrəl ˈbliːtʃɪŋ/", "hiện tượng san hô bị tẩy trắng", "Sustained marine heatwaves triggered widespread and lethal coral bleaching. (Các đợt nắng nóng kéo dài trên biển đã kích hoạt hiện tượng san hô bị tẩy trắng trên diện rộng và chết dần.)"),
    ("invasive species", "/ɪnˈveɪsɪv ˈspiːʃiːz/", "loài sinh vật ngoại lai xâm hại", "The introduction of invasive species can destabilize native ecological food webs. (Việc du nhập các loài xâm lấn có thể làm mất ổn định lưới thức ăn sinh thái bản địa.)"),
    ("food web", "/ˈfuːd web/", "lưới thức ăn sinh thái", "Apex predators play an indispensable role in structuring top-down food webs. (Động vật ăn thịt đầu bảng đóng vai trò không thể thiếu trong việc cấu trúc lưới thức ăn từ trên xuống.)"),
    ("carrying capacity", "/ˈkæriɪŋ kəˌpæsəti/", "sức chứa tối đa của hệ sinh thái", "Overgrazing severely exceeds the natural carrying capacity of the savanna. (Chăn thả gia súc quá mức vượt quá nghiêm trọng sức chứa tự nhiên của thảo nguyên.)"),
    ("soil erosion", "/ˈsɔɪl ɪˌrəʊʒn/", "hiện tượng xói mòn đất đai", "Terraced farming techniques dramatically curtail hillslope soil erosion. (Các kỹ thuật canh tác ruộng bậc thang giúp giảm đáng kể hiện tượng xói mòn đất trên sườn đồi.)"),
    ("desertification", "/dɪˌzɜːtɪfɪˈkeɪʃn/", "quá trình sa mạc hóa đất đai", "Prolonged droughts and deforestation accelerate the spread of desertification. (Hạn hán kéo dài và nạn phá rừng làm đẩy nhanh quá trình sa mạc hóa.)"),
    ("groundwater depletion", "/ˈɡraʊndwɔːtə dɪˈpliːʃn/", "sự cạn kiệt nguồn nước ngầm", "Over-extraction for industrial agriculture caused severe groundwater depletion. (Khai thác quá mức cho nông nghiệp công nghiệp đã gây ra sự cạn kiệt nước ngầm nghiêm trọng.)"),
    ("aquifer", "/ˈækwɪfə(r)/", "tầng chứa nước ngầm", "It takes centuries for rainwater to naturally replenish subterranean aquifers. (Phải mất hàng thế kỷ để nước mưa bổ sung tự nhiên cho các tầng chứa nước ngầm.)"),
    ("smog", "/smɒɡ/", "khói sương ô nhiễm quang hóa", "Dense winter smog blanketed metropolitan industrial valleys for weeks. (Lớp khói sương dày đặc mùa đông bao phủ các thung lũng công nghiệp đô thị trong nhiều tuần.)"),
    ("hazardous waste", "/ˌhæzədəs ˈweɪst/", "chất thải độc hại nguy hại", "Chemical plants must adhere to stringent protocols when disposing of hazardous waste. (Các nhà máy hóa chất phải tuân thủ các quy chuẩn nghiêm ngặt khi tiêu hủy chất thải nguy hại.)"),
    ("landfill", "/ˈlændfɪl/", "bãi chôn lấp rác thải", "Municipalities are running out of suitable sites to establish new landfills. (Các thành phố đang cạn kiệt các địa điểm thích hợp để xây dựng bãi rác mới.)"),
    ("incineration", "/ɪnˌsɪnəˈreɪʃn/", "phương pháp thiêu hủy bằng lò đốt rác", "Modern waste-to-energy incineration facilities generate district electrical power. (Các cơ sở đốt rác phát điện hiện đại tạo ra điện năng phục vụ toàn quận.)"),
    ("circular economy", "/ˌsɜːkjələ ˈiːkənəmi/", "mô hình kinh tế tuần hoàn", "Transitioning to a circular economy minimizes resource extraction and disposal. (Chuyển đổi sang nền kinh tế tuần hoàn giúp giảm thiểu việc khai thác tài nguyên và thải bỏ.)"),
    ("lifecycle assessment", "/ˈlaɪfsaɪkl əˌsesmənt/", "đánh giá toàn bộ vòng đời sản phẩm", "The engineering firm conducted a lifecycle assessment of lithium-ion batteries. (Công ty kỹ thuật đã tiến hành đánh giá vòng đời của pin lithium-ion.)"),
    ("photovoltaic cell", "/ˌfəʊtəʊvɒlˈteɪɪk sel/", "tế bào quang điện mặt trời", "New perovskite materials vastly elevate the efficiency of photovoltaic cells. (Vật liệu perovskite mới giúp nâng cao đáng kể hiệu suất của pin quang điện.)"),
    ("wind turbine", "/ˈwɪnd ˌtɜːbaɪn/", "tuabin gió phát điện", "Offshore wind turbines capitalize on powerful and steady ocean breezes. (Các tuabin gió ngoài khơi tận dụng những làn gió biển mạnh mẽ và đều đặn.)"),
    ("hydroelectric dam", "/ˌhaɪdrəʊɪˌlektrɪk ˈdæm/", "đập thủy điện", "Constructing a hydroelectric dam fundamentally alters downstream hydrology. (Việc xây dựng đập thủy điện làm thay đổi căn bản thủy văn vùng hạ lưu.)"),
    ("geothermal energy", "/ˌdʒiːəʊˈθɜːml ˈenədʒi/", "năng lượng địa nhiệt trong lòng đất", "Iceland derives the vast majority of its domestic heating from geothermal energy. (Iceland lấy phần lớn nguồn sưởi ấm gia đình từ năng lượng địa nhiệt.)"),
    ("carbon sequestration", "/ˌkɑːbən ˌsiːkwəˈstreɪʃn/", "công nghệ thu giữ và cô lập carbon", "Forestation projects serve as cost-effective terrestrial carbon sequestration hubs. (Các dự án trồng rừng đóng vai trò là các trung tâm cô lập carbon trên cạn hiệu quả về chi phí.)"),
    ("greenhouse gas emissions", "/ˈɡriːnhaʊs ɡæs ɪˈmɪʃnz/", "lượng phát thải khí nhà kính", "International treaties aim to cap national greenhouse gas emissions annually. (Các hiệp ước quốc tế nhằm mục đích giới hạn lượng khí thải nhà kính quốc gia hàng năm.)"),
    ("ozone depletion", "/ˈəʊzəʊn dɪˌpliːʃn/", "hiện tượng suy giảm tầng ô-zôn", "Synthetic chlorofluorocarbons were outlawed to halt polar ozone depletion. (Các hợp chất CFC tổng hợp đã bị cấm để ngăn chặn sự suy giảm tầng ô-zôn vùng cực.)"),
    ("ultraviolet radiation", "/ˌʌltrəˈvaɪələt ˌreɪdiˈeɪʃn/", "bức xạ tia cực tím (UV)", "The stratospheric ozone shield absorbs hazardous ultraviolet radiation. (Lớp chắn ô-zôn tầng bình lưu hấp thụ các bức xạ cực tím độc hại.)"),
    ("climate tipping point", "/ˈklaɪmət ˈtɪpɪŋ pɔɪnt/", "ngưỡng điểm bùng phát biến đổi khí hậu", "Scientists caution that the collapse of Amazonian rainforests nears a climate tipping point. (Các nhà khoa học cảnh báo rằng sự sụp đổ của rừng nhiệt đới Amazon sắp đạt ngưỡng bùng phát khí hậu.)"),
    ("resilience", "/rɪˈzɪliəns/", "khả năng chống chịu và phục hồi", "Breeding drought-resistant crops bolsters agricultural resilience to climatic shocks. (Nhân giống cây trồng chịu hạn giúp củng cố khả năng phục hồi của nông nghiệp trước các cú sốc khí hậu.)"),
    ("ecological equilibrium", "/ˌiːkəlɒdʒɪkl ˌiːkwɪˈlɪbriəm/", "trạng thái cân bằng sinh thái học", "Removing keystone predators fatally upsets the delicate ecological equilibrium. (Loại bỏ các loài săn mồi chủ chốt sẽ làm đảo lộn chết người sự cân bằng sinh thái mỏng manh.)"),
    ("symbiotic relationship", "/ˌsɪmbaɪˈɒtɪk rɪˈleɪʃnʃɪp/", "mối quan hệ cộng sinh", "Mycorrhizal fungi and tree roots maintain a mutually beneficial symbiotic relationship. (Nấm rễ và rễ cây duy trì mối quan hệ cộng sinh cùng có lợi.)"),
    ("parasitism", "/ˈpærəsaɪtɪzəm/", "quan hệ ký sinh", "Tick infestations represent a clear biological manifestation of parasitism. (Sự xâm nhập của ve bét là một biểu hiện sinh học rõ ràng của hiện tượng ký sinh.)"),
    ("photosynthetic capacity", "/ˌfəʊtəʊsɪnˈθetɪk kəˈpæsəti/", "khả năng quang hợp của cây xanh", "Drought conditions inhibit stomatal opening, reducing overall photosynthetic capacity. (Điều kiện khô hạn ức chế sự mở khí khổng, làm giảm khả năng quang hợp chung.)"),
    ("cellular respiration", "/ˌseljələ ˌrespəˈreɪʃn/", "quá trình hô hấp tế bào", "Mitochondria act as the primary enzymatic powerhouses for cellular respiration. (Ty thể hoạt động như nhà máy năng lượng enzym chính cho quá trình hô hấp tế bào.)"),
    ("genetic diversity", "/dʒəˌnetɪk daɪˈvɜːsəti/", "sự đa dạng di truyền", "Monoculture farming drastically depletes genetic diversity in cereal cultivars. (Canh tác độc canh làm suy giảm nghiêm trọng tính đa dạng di truyền ở các giống ngũ cốc.)"),
    ("selective breeding", "/sɪˌlektɪv ˈbriːdɪŋ/", "phương pháp chọn giống nhân tạo", "Centuries of selective breeding transformed wild teosinte into modern edible maize. (Nhiều thế kỷ chọn giống nhân tạo đã biến cây cỏ dại teosinte thành ngô ăn ngày nay.)"),
    ("genome sequencing", "/ˈdʒiːnəʊm ˈsiːkwənsɪŋ/", "kỹ thuật giải trình tự bộ gen", "High-throughput genome sequencing uncovered the molecular roots of rare diseases. (Kỹ thuật giải trình tự bộ gen thông lượng cao đã khám phá nguồn gốc phân tử của các bệnh hiếm gặp.)"),
    ("epidemiology", "/ˌepɪˌdiːmiˈɒlədʒi/", "dịch tễ học", "Epidemiology investigates patterns, causes, and effects of infectious outbreaks. (Dịch tễ học nghiên cứu các quy luật, nguyên nhân và tác động của các đợt bùng phát truyền nhiễm.)"),
    ("nanomaterial", "/ˌnænəʊməˈtɪəriəl/", "vật liệu có kích thước nano", "Engineers incorporate lightweight nanomaterials to strengthen aircraft hulls. (Các kỹ sư đưa các vật liệu nano siêu nhẹ vào để gia cố thân máy bay.)"),
    ("quantum mechanics", "/ˌkwɒntəm məˈkænɪks/", "cơ học lượng tử", "Quantum mechanics explains anomalous physical behaviors observed at atomic scales. (Cơ học lượng tử giải thích các hành vi vật lý dị thường được quan sát thấy ở quy mô nguyên tử.)"),
    ("thermodynamics", "/ˌθɜːməʊdaɪˈnæmɪks/", "nhiệt động lực học", "The laws of thermodynamics dictate the efficiency limits of internal combustion engines. (Các định luật nhiệt động lực học quy định giới hạn hiệu suất của động cơ đốt trong.)"),
    ("tectonic plate", "/tekˌtɒnɪk ˈpleɪt/", "mảng kiến tạo địa chất", "Friction between colliding tectonic plates frequently unleashes deep earthquakes. (Ma sát giữa các mảng kiến tạo va chạm thường gây ra các trận động đất sâu.)"),
    ("fossilization", "/ˌfɒsəlaɪˈzeɪʃn/", "quá trình hóa thạch hóa", "Rapid sediment burial is an indispensable condition for organic fossilization. (Sự vùi lấp trầm tích nhanh chóng là điều kiện không thể thiếu cho quá trình hóa thạch hữu cơ.)"),
    ("stratigraphy", "/strəˈtɪɡrəfi/", "địa tầng học", "Geologists analyze sedimentary stratigraphy to reconstruct prehistoric climate epochs. (Các nhà địa chất phân tích địa tầng học trầm tích để tái hiện các kỷ khí hậu tiền sử.)")
]

# ----------------------------------------------------------------------
# 4. TOEIC Mục Tiêu 750+ (1B2F9FDB) - Cần thêm 50 thẻ (50 -> 100)
# ----------------------------------------------------------------------
TOEIC_750_NEW = [
    ("asset management", "/ˈæset ˌmænɪdʒmənt/", "quản lý tài sản đầu tư", "The wealth firm specializes in private equity and institutional asset management. (Công ty tài chính chuyên về vốn tư nhân và quản lý tài sản tổ chức.)"),
    ("portfolio diversification", "/pɔːtˌfəʊliəʊ daɪˌvɜːsɪfɪˈkeɪʃn/", "đa dạng hóa danh mục đầu tư", "Portfolio diversification helps mitigate unexpected market downturn risks. (Đa dạng hóa danh mục đầu tư giúp giảm thiểu rủi ro khi thị trường suy thoái bất ngờ.)"),
    ("liquidity ratio", "/lɪˈkwɪdəti ˌreɪʃiəʊ/", "chỉ số thanh khoản", "Lenders inspect the company's liquidity ratio before extending credit lines. (Các bên cho vay kiểm tra chỉ số thanh khoản của công ty trước khi mở rộng hạn mức tín dụng.)"),
    ("balance sheet", "/ˈbæləns ʃiːt/", "bảng cân đối kế toán", "Total assets must always equal liabilities plus equity on the balance sheet. (Tổng tài sản phải luôn bằng nợ phải trả cộng vốn chủ sở hữu trên bảng cân đối kế toán.)"),
    ("income statement", "/ˈɪnkʌm ˌsteɪtmənt/", "báo cáo kết quả hoạt động kinh doanh", "The quarterly income statement revealed healthy gross profit margins. (Báo cáo thu nhập hàng quý cho thấy biên lợi nhuận gộp rất khả quan.)"),
    ("cash flow projection", "/ˌkæʃ fləʊ prəˈdʒekʃn/", "dự báo dòng tiền tương lai", "Accurate cash flow projections prevent mid-project liquidity shortfalls. (Dự báo dòng tiền chính xác giúp ngăn ngừa tình trạng thiếu hụt thanh khoản giữa dự án.)"),
    ("depreciation expense", "/dɪˌpriːʃiˈeɪʃn ɪkˌspens/", "chi phí khấu hao tài sản", "Tax deductions permit writing off machinery depreciation expenses annually. (Khấu trừ thuế cho phép hạch toán chi phí khấu hao máy móc hàng năm.)"),
    ("working capital", "/ˌwɜːkɪŋ ˈkæpɪtl/", "vốn lưu động hoạt động", "Sufficient working capital guarantees uninterrupted supplier fulfillment. (Vốn lưu động dồi dào đảm bảo việc chi trả cho nhà cung cấp không bị gián đoạn.)"),
    ("capital expenditure", "/ˌkæpɪtl ɪkˈspendɪtʃə(r)/", "chi phí đầu tư tài sản cố định (CapEx)", "Upgrading factory automation required immense capital expenditure. (Nâng cấp tự động hóa nhà máy đòi hỏi chi phí đầu tư vốn khổng lồ.)"),
    ("retained earnings", "/rɪˌteɪnd ˈɜːnɪŋz/", "lợi nhuận giữ lại tái đầu tư", "The board voted to plow retained earnings back into research ventures. (Hội đồng quản trị đã bỏ phiếu giữ lại lợi nhuận để tái đầu tư vào các dự án nghiên cứu.)"),
    ("accrued liability", "/əˌkruːd ˌlaɪəˈbɪləti/", "khoản nợ phát sinh tích lũy", "Unpaid employee holiday bonuses are recorded as accrued liabilities. (Tiền thưởng kỳ nghỉ chưa trả cho nhân viên được ghi nhận là nợ tích lũy.)"),
    ("amortization", "/əˌmɔːtaɪˈzeɪʃn/", "sự khấu hao tài sản vô hình", "The ledger reflects steady amortization of patents and trademark values. (Sổ cái phản ánh sự khấu hao đều đặn của giá trị bằng sáng chế và thương hiệu.)"),
    ("due diligence", "/ˌdjuː ˈdɪlɪdʒəns/", "thẩm định tình trạng pháp lý và tài chính", "The buyers conducted meticulous due diligence before signing the merger. (Bên mua đã tiến hành thẩm định chi tiết trước khi ký hợp đồng sáp nhập.)"),
    ("hostile takeover", "/ˌhɒstaɪl ˈteɪkəʊvə(r)/", "thâu tóm thù địch", "The board adopted poison-pill defenses against a hostile takeover bid. (Hội đồng quản trị đã áp dụng các biện pháp phòng vệ để chống lại đề nghị thâu tóm thù địch.)"),
    ("majority shareholder", "/məˌdʒɒrəti ˈʃeəhəʊldə(r)/", "cổ đông đa số nắm quyền kiểm soát", "The majority shareholder appointed three independent executives to the board. (Cổ đông đa số đã bổ nhiệm ba giám đốc điều hành độc lập vào ban quản trị.)"),
    ("fiduciary duty", "/fɪˌdjuːʃəri ˈdjuːti/", "nghĩa vụ ủy thác pháp lý", "Directors bear a strict fiduciary duty to act in shareholders' best interests. (Các giám đốc chịu nghĩa vụ ủy thác nghiêm ngặt để hành động vì lợi ích cao nhất của cổ đông.)"),
    ("insolvency", "/ɪnˈsɒlvənsi/", "tình trạng mất khả năng thanh toán", "Continuous operating losses dragged the retail chain into corporate insolvency. (Các khoản lỗ vận hành liên tục đã đẩy chuỗi bán lẻ vào tình trạng mất khả năng thanh toán.)"),
    ("liquidation", "/ˌlɪkwɪˈdeɪʃn/", "sự giải thể thanh lý tài sản", "Creditors recover outstanding claims through asset liquidation proceedings. (Các chủ nợ thu hồi các khoản nợ chưa trả thông qua thủ tục thanh lý tài sản.)"),
    ("credit rating", "/ˈkredɪt ˌreɪtɪŋ/", "xếp hạng tín nhiệm tài chính", "An upgraded credit rating lowers borrowing costs on international bond markets. (Xếp hạng tín nhiệm được nâng lên giúp giảm chi phí vay vốn trên thị trường trái phiếu quốc tế.)"),
    ("sovereign debt", "/ˌsɒvrɪn ˈdet/", "nợ công của chính phủ", "Rating agencies closely scrutinize the stability of emerging sovereign debt. (Các cơ quan xếp hạng xem xét kỹ lưỡng tính ổn định của nợ công các thị trường mới nổi.)"),
    ("contingency plan", "/kənˈtɪndʒənsi plæn/", "kế hoạch dự phòng tình huống xấu", "The operations team devised a contingency plan for port labor walkouts. (Đội vận hành đã nghĩ ra kế hoạch dự phòng cho các cuộc đình công tại cảng.)"),
    ("supply chain resilience", "/səˌplaɪ tʃeɪn rɪˈzɪliəns/", "khả năng chống chịu của chuỗi cung ứng", "Dual-sourcing strategies heighten cross-border supply chain resilience. (Chiến lược tìm nguồn cung ứng kép giúp tăng cường khả năng phục hồi của chuỗi cung ứng.)"),
    ("freight forwarder", "/ˈfreɪt ˌfɔːwədə(r)/", "đại lý giao nhận vận tải quốc tế", "The freight forwarder arranged customs clearance and maritime booking. (Đại lý giao nhận vận tải đã sắp xếp thủ tục hải quan và đặt chỗ tàu biển.)"),
    ("bill of lading", "/ˌbɪl əv ˈleɪdɪŋ/", "vận đơn đường biển", "Possession of the original bill of lading allows retrieval of cargo at destination. (Nắm giữ vận đơn gốc cho phép nhận hàng tại điểm đến.)"),
    ("customs clearance", "/ˈkʌstəmz ˌklɪərəns/", "thủ tục thông quan hàng hóa", "Incorrect harmonized tariff codes stalled customs clearance at the border. (Mã thuế quan không chính xác đã làm đình trệ thủ tục thông quan tại cửa khẩu.)"),
    ("bonded warehouse", "/ˌbɒndɪd ˈweəhaʊs/", "kho ngoại quan lưu trữ hàng chưa nộp thuế", "Goods remain inside the bonded warehouse until duty payments are fulfilled. (Hàng hóa được lưu giữ trong kho ngoại quan cho đến khi hoàn thành nộp thuế.)"),
    ("turnkey solution", "/ˌtɜːnkiː səˈluːʃn/", "giải pháp chìa khóa trao tay hoàn chỉnh", "The contractor delivered a turnkey solution for our enterprise cloud migration. (Nhà thầu đã bàn giao một giải pháp chìa khóa trao tay cho quá trình chuyển đổi đám mây của chúng tôi.)"),
    ("outsourcing", "/ˈaʊtsɔːsɪŋ/", "thuê ngoài dịch vụ", "Outsourcing payroll processing frees internal staff for strategic HR work. (Thuê ngoài xử lý bảng lương giải phóng nhân viên nội bộ cho công việc nhân sự chiến lược.)"),
    ("vendor evaluation", "/ˈvendər ɪˌvæljuˈeɪʃn/", "đánh giá năng lực nhà thầu / nhà cung ứng", "Annual vendor evaluation relies on scoring metrics like lead time and defect rates. (Đánh giá nhà cung cấp hàng năm dựa trên các chỉ số như thời gian giao hàng và tỷ lệ lỗi.)"),
    ("non-disclosure agreement", "/ˌnɒn dɪsˈkləʊʒər əˌɡriːmənt/", "thỏa thuận bảo mật thông tin (NDA)", "Both negotiation teams signed a bilateral non-disclosure agreement. (Cả hai đội đàm phán đã ký thỏa thuận bảo mật song phương.)"),
    ("indemnification", "/ɪnˌdemnɪfɪˈkeɪʃn/", "điều khoản bồi hoàn thiệt hại", "The contract contains an indemnification clause against third-party patent suits. (Hợp đồng có điều khoản bồi thường cho các vụ kiện bằng sáng chế của bên thứ ba.)"),
    ("severability", "/ˌsevərəˈbɪləti/", "tính hiệu lực từng phần của hợp đồng", "A severability clause ensures remaining provisions stand if one is voided. (Điều khoản về tính hiệu lực từng phần đảm bảo các điều khoản còn lại vẫn có hiệu lực nếu một điều khoản bị vô hiệu.)"),
    ("jurisdiction", "/ˌdʒʊərɪsˈdɪkʃn/", "thẩm quyền tài phán của tòa án", "The agreement specifies Singapore courts as the exclusive legal jurisdiction. (Thỏa thuận chỉ định các tòa án Singapore là nơi có thẩm quyền xét xử độc quyền.)"),
    ("force majeure", "/ˌfɔːs mæˈʒɜː(r)/", "sự kiện bất khả kháng (thiên tai, chiến tranh)", "The carrier invoked the force majeure clause following the volcanic eruption. (Hãng vận tải đã viện dẫn điều khoản bất khả kháng sau vụ phun trào núi lửa.)"),
    ("key performance indicator", "/ˌkiː pəˈfɔːməns ˌɪndɪkeɪtə(r)/", "chỉ số đo lường hiệu quả công việc (KPI)", "Every executive's quarterly bonus is tied directly to key performance indicators. (Tiền thưởng hàng quý của mỗi giám đốc gắn liền trực tiếp với các chỉ số KPI.)"),
    ("strategic alignment", "/strəˈtiːdʒɪk əˌlaɪnmənt/", "sự gắn kết phù hợp với chiến lược tổng thể", "Project proposals require strategic alignment with five-year corporate visions. (Các đề xuất dự án đòi hỏi sự phù hợp chiến lược với tầm nhìn 5 năm của tập đoàn.)"),
    ("risk mitigation", "/ˈrɪsk ˌmɪtɪɡeɪʃn/", "giảm thiểu và hạn chế rủi ro", "Hedging currency exposures constitutes an integral risk mitigation practice. (Phòng ngừa rủi ro tỷ giá hối đoái tạo thành một thực hành giảm thiểu rủi ro thiết yếu.)"),
    ("core competency", "/ˌkɔː ˈkɒmpɪtənsi/", "năng lực cạnh tranh cốt lõi", "Proprietary algorithmic trading software is the hedge fund's core competency. (Phần mềm giao dịch thuật toán độc quyền là năng lực cạnh tranh cốt lõi của quỹ phòng hộ.)"),
    ("market capitalization", "/ˌmɑːkɪt ˌkæpɪtəlaɪˈzeɪʃn/", "giá trị vốn hóa thị trường", "The technology giant surpassed three trillion dollars in market capitalization. (Gã khổng lồ công nghệ đã vượt qua mức vốn hóa thị trường 3 nghìn tỷ đô la.)"),
    ("initial public offering", "/ɪˌnɪʃl ˈpʌblɪk ˌɒfərɪŋ/", "chào bán cổ phiếu lần đầu ra công chúng (IPO)", "The startup's long-anticipated initial public offering was oversubscribed. (Đợt IPO được mong đợi từ lâu của công ty khởi nghiệp đã có lượng đặt mua vượt mức.)"),
    ("securities exchange", "/sɪˈkjʊərətiːz ɪksˌtʃeɪndʒ/", "sở giao dịch chứng khoán", "Shares trade actively on the national securities exchange under ticker symbol ABC. (Cổ phiếu được giao dịch tích cực trên sở giao dịch chứng khoán quốc gia theo mã ABC.)"),
    ("fringe benefit", "/ˌfrɪndʒ ˈbenɪfɪt/", "phúc lợi phụ ngoài lương", "Competitive fringe benefits include private health insurance and wellness stipends. (Các phúc lợi phụ hấp dẫn bao gồm bảo hiểm y tế tư nhân và trợ cấp thể chất.)"),
    ("severance package", "/ˈsevərəns ˌpækɪdʒ/", "gói trợ cấp thôi việc", "Laid-off professionals received an equitable six-month severance package. (Những nhân viên bị sa thải đã nhận được gói trợ cấp thôi việc 6 tháng thỏa đáng.)"),
    ("succession planning", "/səkˈseʃn ˌplænɪŋ/", "hoạch định nhân sự kế thừa", "The nomination committee presented clear succession planning for the COO post. (Ủy ban đề cử đã trình bày kế hoạch nhân sự kế thừa rõ ràng cho vị trí COO.)"),
    ("talent acquisition", "/ˈtælənt ˌækwɪzɪʃn/", "hoạt động thu hút nhân tài", "Global remote hiring opened up boundless talent acquisition horizons. (Tuyển dụng từ xa toàn cầu mở ra những chân trời thu hút nhân tài không giới hạn.)"),
    ("collective bargaining", "/kəˌlektɪv ˈbɑːɡənɪŋ/", "thương lượng thỏa ước lao động tập thể", "Union representatives secured equitable hourly wages via collective bargaining. (Đại diện công đoàn đã đạt được mức lương theo giờ công bằng thông qua thương lượng tập thể.)"),
    ("whistleblower protection", "/ˈwɪslbləʊə prəˌtekʃn/", "chính sách bảo vệ người tố cáo sai phạm", "Corporate governance statutes guarantee rigorous whistleblower protection. (Các quy chế quản trị công ty đảm bảo việc bảo vệ nghiêm ngặt cho người tố giác.)"),
    ("intellectual property", "/ˌɪntəlektʃuəl ˈprɒpəti/", "quyền sở hữu trí tuệ", "Filing international patents safeguards valuable intellectual property assets. (Đăng ký bằng sáng chế quốc tế giúp bảo vệ các tài sản sở hữu trí tuệ quý giá.)"),
    ("trademark infringement", "/ˈtreɪdmɑːk ɪnˌfrɪndʒmənt/", "hành vi xâm phạm quyền nhãn hiệu", "Legal counsel served a cease-and-desist letter alleging trademark infringement. (Cố vấn pháp lý đã gửi thư yêu cầu chấm dứt hành vi cáo buộc xâm phạm nhãn hiệu.)"),
    ("royalty fee", "/ˈrɔɪəlti fiː/", "phí bản quyền / tiền tác quyền", "Franchisees remit monthly royalty fees based on gross retail turnover. (Bên nhận nhượng quyền nộp phí bản quyền hàng tháng dựa trên doanh thu bán lẻ gộp.)")
]

DECK_EXPANSIONS = [
    {
        "id": "020F5808",
        "name": "Từ Vựng Tiếng Anh Du Lịch Bỏ Túi",
        "new_cards": TRAVEL_EN_NEW
    },
    {
        "id": "09248963",
        "name": "Từ Vựng TOEIC Cốt Lõi - Văn Phòng & Công Sở",
        "new_cards": OFFICE_TOEIC_NEW
    },
    {
        "id": "1660EA44",
        "name": "Từ Vựng IELTS Academic Band 7.0+ - Môi Trường & Khoa Học",
        "new_cards": IELTS_ACADEMIC_NEW
    },
    {
        "id": "1B2F9FDB",
        "name": "Từ Vựng TOEIC Mục Tiêu 750+ - Quản Trị & Tài Chính",
        "new_cards": TOEIC_750_NEW
    }
]

def main():
    env = load_env()
    email = env.get('PUBLISHER_EMAIL')
    password = env.get('PUBLISHER_PASSWORD')
    
    token, user_id, user_name = login(email, password, API_BASE)
    if not token:
        print("[!] Đăng nhập thất bại!")
        sys.exit(1)
        
    registry = load_registry()
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }

    for item in DECK_EXPANSIONS:
        deck_id = item["id"]
        deck_name = item["name"]
        new_cards_raw = item["new_cards"]
        
        print(f"\n=======================================================")
        print(f"[*] Đang xử lý mở rộng: '{deck_name}' ({deck_id})")
        print(f"=======================================================")
        
        # 1. Fetch current flashcards from backend API
        res = requests.get(f"{API_BASE}/vocab/public-decks/{deck_id}/flashcards")
        if res.status_code != 200:
            print(f"[!] Không thể lấy thẻ hiện tại của deck {deck_id}: {res.status_code}")
            continue
            
        current_cards = res.json().get('data', [])
        print(f"[-] Số lượng thẻ hiện tại: {len(current_cards)}")
        
        # Lấy danh sách từ hiện tại trong deck
        existing_fronts = set(c.get('front', '').strip().lower() for c in current_cards)
        
        # Lọc thẻ mới chống trùng với thẻ đang có trong deck
        added_count = 0
        final_cards = list(current_cards)
        new_words_list = []
        
        for front, phonetic, back, ex in new_cards_raw:
            f_norm = front.strip().lower()
            if f_norm in existing_fronts:
                continue
            existing_fronts.add(f_norm)
            new_words_list.append(front.strip())
            final_cards.append({
                'front': front.strip(),
                'front_phonetic': phonetic.strip(),
                'back': back.strip(),
                'example': ex.strip(),
                'notes': '',
                'tags': [],
                'share_image': True
            })
            added_count += 1
            if len(final_cards) >= 100:
                break
                
        print(f"[-] Đã chọn thêm {added_count} thẻ mới. Tổng thẻ dự kiến: {len(final_cards)}")
        
        # 2. Kiểm tra trùng lặp trong registry
        dups, safe_words = check_words("en", new_words_list, registry)
        if dups:
            print(f"[!] Phát hiện {len(dups)} từ đã từng có trong các deck khác:")
            for w, sources in list(dups.items())[:5]:
                print(f"    • {w} -> {sources}")
        else:
            print("[+] Tuyệt vời: 100% từ mới không trùng lặp trong Registry!")
            
        # 3. Gửi PATCH cập nhật backend
        payload = {
            'flashcards': final_cards
        }
        patch_res = requests.patch(f"{API_BASE}/vocab/public-decks/{deck_id}", json=payload, headers=headers)
        if patch_res.status_code == 200:
            print(f"[🎉 THÀNH CÔNG] Đã cập nhật deck {deck_id} lên {len(final_cards)} thẻ trên Server!")
        else:
            print(f"[!] Lỗi khi PATCH deck {deck_id}: {patch_res.status_code} - {patch_res.text}")
            continue
            
        # 4. Cập nhật Registry
        all_fronts = [c.get('front', '').strip() for c in final_cards]
        for d in registry.get('decks', []):
            if d.get('id') == deck_id or d.get('name') == deck_name:
                d['card_count'] = len(final_cards)
                d['cards_sample'] = all_fronts
                break
                
        # Cập nhật vocabulary_index
        lang_idx = registry.get('vocabulary_index', {}).setdefault('en', {})
        for w in all_fronts:
            if w not in lang_idx:
                lang_idx[w] = []
            if deck_name not in lang_idx[w]:
                lang_idx[w].append(deck_name)

    save_registry(registry)
    update_markdown_catalog(registry)
    print("\n[🎉 HOÀN THÀNH TOÀN BỘ 4 DECK TIẾNG ANH ĐÃ LÊN 100 THẺ]")

if __name__ == "__main__":
    main()
