#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_batch2_en_ja_6_10.py - Sinh 5 bộ thẻ (Decks 6 -> 10):
- Deck 6: tmp/deck_06_toeic_supply_chain.json (en -> vi, 100 cards)
- Deck 7: tmp/deck_07_english_it_software.json (en -> vi, 100 cards)
- Deck 8: tmp/deck_08_english_idioms_slang.json (en -> vi, 80 cards)
- Deck 9: tmp/deck_09_jlpt_n5_foundation.json (ja -> vi, 120 cards)
- Deck 10: tmp/deck_10_jlpt_n1_advanced.json (ja -> vi, 100 cards)
"""

import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
TMP_DIR = os.path.join(SKILL_ROOT, "tmp")
COVERS_DIR = os.path.join(TMP_DIR, "covers")
REGISTRY_PATH = os.path.join(SKILL_ROOT, "references", "deck-registry.json")

os.makedirs(TMP_DIR, exist_ok=True)
os.makedirs(COVERS_DIR, exist_ok=True)


def make_cards(raw_items, default_tags):
    cards = []
    for item in raw_items:
        front, phonetic, back, example, subtag = item
        tags = list(dict.fromkeys(default_tags + [subtag]))
        cards.append({
            "front": front,
            "front_phonetic": phonetic,
            "back": back,
            "examples": [example],
            "tags": tags,
        })
    return cards


# ==============================================================================
# DECK 6: TOEIC Supply Chain, Logistics & Manufacturing (100 cards)
# ==============================================================================
deck_06_raw = [
    # Subtopic 1: Vận tải quốc tế & Thủ tục hải quan (25)
    ("cargo manifest", "/ˈkɑːɡəʊ ˈmænɪfest/", "bản kê khai hàng hóa trên tàu hoặc máy bay (cụm danh từ)", "The shipping agent submitted the cargo manifest to port authorities before arrival. (Đại lý tàu biển đã nộp bản kê khai hàng hóa cho cảng vụ trước khi tàu cập bến.)", "shipping"),
    ("sea waybill", "/siː ˈweɪbɪl/", "giấy gửi hàng đường biển (cụm danh từ)", "Using an express sea waybill speeds up cargo release at the destination port. (Việc sử dụng giấy gửi hàng đường biển giúp đẩy nhanh quá trình giải phóng hàng tại cảng đích.)", "shipping"),
    ("air waybill", "/eə ˈweɪbɪl/", "vận đơn hàng không (cụm danh từ)", "Please attach three copies of the air waybill to the outside of the crate. (Vui lòng đính kèm ba bản sao vận đơn hàng không bên ngoài kiện hàng.)", "shipping"),
    ("packing list", "/ˈpækɪŋ lɪst/", "phiếu đóng gói hàng hóa chi tiết (cụm danh từ)", "Customs inspectors compared the physical cartons against the itemized packing list. (Thanh tra hải quan đã đối chiếu các thùng hàng thực tế với phiếu đóng gói chi tiết.)", "customs"),
    ("certificate of origin", "/səˈtɪfɪkət əv ˈɒrɪdʒɪn/", "giấy chứng nhận xuất xứ hàng hóa - C/O (cụm danh từ)", "A valid certificate of origin is required to claim preferential tariff rates. (Cần có giấy chứng nhận xuất xứ hợp lệ để được hưởng mức thuế suất ưu đãi.)", "customs"),
    ("commercial invoice", "/kəˈmɜːʃl ˈɪnvɔɪs/", "hóa đơn thương mại quốc tế (cụm danh từ)", "The exporter must declare the exact transaction value on the commercial invoice. (Nhà xuất khẩu phải kê khai chính xác giá trị giao dịch trên hóa đơn thương mại.)", "customs"),
    ("proforma invoice", "/prəʊˈfɔːmə ˈɪnvɔɪs/", "hóa đơn chiếu lệ / hóa đơn tạm tính (cụm danh từ)", "We issued a proforma invoice so the buyer could apply for an import license. (Chúng tôi đã phát hành hóa đơn chiếu lệ để người mua có thể xin giấy phép nhập khẩu.)", "customs"),
    ("customs broker", "/ˈkʌstəmz ˈbrəʊkə(r)/", "đại lý làm thủ tục hải quan (cụm danh từ)", "Hiring a licensed customs broker prevented costly delays at the border. (Việc thuê đại lý hải quan được cấp phép đã giúp ngăn chặn sự chậm trễ tốn kém tại biên giới.)", "customs"),
    ("import tariff", "/ˈɪmpɔːt ˈtærɪf/", "biểu thuế nhập khẩu (cụm danh từ)", "The government announced a temporary reduction in import tariffs on industrial machinery. (Chính phủ đã công bố giảm tạm thời biểu thuế nhập khẩu đối với máy móc công nghiệp.)", "customs"),
    ("customs duty", "/ˈkʌstəmz ˈdjuːti/", "thuế hải quan / thuế xuất nhập khẩu (cụm danh từ)", "All applicable customs duties must be settled before the shipment leaves the terminal. (Mọi khoản thuế hải quan hiện hành phải được thanh toán trước khi lô hàng rời cảng.)", "customs"),
    ("demurrage", "/dɪˈmɜːrɪdʒ/", "phí lưu container tại bãi cảng quá hạn (danh từ)", "We incurred heavy demurrage charges because the import documents arrived late. (Chúng tôi phải chịu phí lưu bãi nặng nề vì chứng từ nhập khẩu đến muộn.)", "shipping"),
    ("detention fee", "/dɪˈtenʃn fiː/", "phí lưu giữ vỏ container quá hạn ngoài cảng (cụm danh từ)", "Returning the empty container within four days will help us avoid a detention fee. (Trả lại vỏ container rỗng trong vòng bốn ngày sẽ giúp chúng ta tránh bị phạt phí lưu vỏ.)", "shipping"),
    ("transshipment", "/trænsˈʃɪpmənt/", "sự chuyển tải hàng hóa sang phương tiện khác (danh từ)", "The cargo underwent transshipment in Singapore before heading to Rotterdam. (Lô hàng đã được chuyển tải tại Singapore trước khi hướng tới cảng Rotterdam.)", "shipping"),
    ("port of loading", "/pɔːt əv ˈləʊdɪŋ/", "cảng bốc hàng / cảng xếp hàng (cụm danh từ)", "All containers were inspected and sealed at the port of loading in Hai Phong. (Tất cả các container đã được kiểm tra và kẹp chì tại cảng xếp hàng ở Hải Phòng.)", "shipping"),
    ("port of discharge", "/pɔːt əv dɪsˈtʃɑːdʒ/", "cảng dỡ hàng (cụm danh từ)", "Damaged crates must be reported immediately upon arrival at the port of discharge. (Các kiện hàng bị hư hại phải được báo cáo ngay khi cập cảng dỡ hàng.)", "shipping"),
    ("incoterms", "/ˈɪŋkəʊtɜːmz/", "các điều kiện thương mại quốc tế (danh từ số nhiều)", "Both parties agreed to revise the contract in accordance with the latest Incoterms. (Hai bên đã đồng ý sửa đổi hợp đồng theo bộ quy tắc Incoterms mới nhất.)", "shipping"),
    ("free on board", "/friː ɒn bɔːd/", "giao hàng lên tàu - điều kiện FOB (cụm thuật ngữ)", "Under free on board terms, the buyer assumes risk once the goods pass the ship's rail. (Theo điều kiện FOB, người mua chịu rủi ro ngay khi hàng hóa được xếp qua lan can tàu.)", "shipping"),
    ("cost, insurance and freight", "/kɒst ɪnˈʃʊərəns ənd freɪt/", "tiền hàng, bảo hiểm và cước phí - điều kiện CIF (cụm thuật ngữ)", "The quotation was calculated on a cost, insurance and freight basis to Hamburg. (Báo giá được tính theo điều kiện CIF giao đến cảng Hamburg.)", "shipping"),
    ("containerization", "/kənˌteɪnəraɪˈzeɪʃn/", "sự đóng hàng vào container tiêu chuẩn (danh từ)", "Standardized containerization has dramatically lowered global maritime transport costs. (Việc đóng hàng vào container tiêu chuẩn đã làm giảm đáng kể chi phí vận tải biển toàn cầu.)", "shipping"),
    ("full container load", "/fʊl kənˈteɪnə ləʊd/", "hàng nguyên container - FCL (cụm danh từ)", "Booking a full container load is more economical for large-volume orders. (Đặt chỗ hàng nguyên container sẽ tiết kiệm hơn đối với các đơn hàng khối lượng lớn.)", "shipping"),
    ("less than container load", "/les ðæn kənˈteɪnə ləʊd/", "hàng lẻ ghép chung container - LCL (cụm danh từ)", "Small exporters often choose less than container load shipping to save freight costs. (Các nhà xuất khẩu nhỏ thường chọn hình thức gửi hàng lẻ ghép container để tiết kiệm cước phí.)", "shipping"),
    ("phytosanitary certificate", "/ˌfaɪtəʊˈsænɪtri səˈtɪfɪkət/", "giấy chứng nhận kiểm dịch thực vật (cụm danh từ)", "Fresh agricultural exports require a phytosanitary certificate issued by quarantine authorities. (Hàng nông sản tươi xuất khẩu bắt buộc phải có giấy chứng nhận kiểm dịch thực vật do cơ quan kiểm dịch cấp.)", "customs"),
    ("fumigation", "/ˌfjuːmɪˈɡeɪʃn/", "sự hun trùng khử mối mọt hàng hóa (danh từ)", "Wooden pallets must undergo heat treatment or fumigation prior to international shipping. (Các tấm nâng hàng bằng gỗ phải được xử lý nhiệt hoặc hun trùng trước khi vận chuyển quốc tế.)", "customs"),
    ("embargo", "/ɪmˈbɑːɡəʊ/", "lệnh cấm vận thương mại (danh từ)", "The trade embargo severely disrupted regional supply chains for raw materials. (Lệnh cấm vận thương mại đã làm gián đoạn nghiêm trọng chuỗi cung ứng nguyên liệu thô trong khu vực.)", "customs"),
    ("import quota", "/ˈɪmpɔːt ˈkwəʊtə/", "hạn ngạch nhập khẩu (cụm danh từ)", "Once the annual import quota is reached, higher tariff rates apply automatically. (Một khi chạm ngưỡng hạn ngạch nhập khẩu hàng năm, mức thuế suất cao hơn sẽ tự động được áp dụng.)", "customs"),

    # Subtopic 2: Quản lý kho bãi & Kiểm kê tồn kho (25)
    ("stocktaking", "/ˈstɒkteɪkɪŋ/", "sự kiểm kê hàng tồn kho thực tế (danh từ)", "The warehouse will close for two days next week for annual stocktaking. (Kho hàng sẽ đóng cửa trong hai ngày vào tuần tới để kiểm kê định kỳ hàng năm.)", "warehouse"),
    ("warehouse management system", "/ˈweəhaʊs ˈmænɪdʒmənt ˈsɪstəm/", "hệ thống phần mềm quản lý kho hàng - WMS (cụm danh từ)", "Upgrading our warehouse management system reduced order fulfillment errors by forty percent. (Việc nâng cấp hệ thống quản lý kho hàng đã giúp giảm 40% lỗi xử lý đơn hàng.)", "warehouse"),
    ("stockout", "/ˈstɒkaʊt/", "tình trạng hết hàng / đứt gãy tồn kho (danh từ)", "Accurate demand forecasting helps retailers prevent stockouts during peak holiday seasons. (Dự báo nhu cầu chính xác giúp các nhà bán lẻ ngăn ngừa tình trạng cháy hàng vào mùa lễ cao điểm.)", "warehouse"),
    ("overstock", "/ˈəʊvəstɒk/", "lượng hàng tồn kho dư thừa vượt mức (danh từ)", "We are offering steep discounts to clear out seasonal overstock before winter. (Chúng tôi đang giảm giá mạnh để xả lượng hàng tồn kho dư thừa theo mùa trước kỳ nghỉ đông.)", "warehouse"),
    ("safety stock", "/ˈseɪfti stɒk/", "lượng tồn kho an toàn dự phòng (cụm danh từ)", "Maintaining adequate safety stock buffers the factory against unexpected supplier delays. (Duy trì lượng tồn kho an toàn hợp lý giúp nhà máy chống đỡ được sự chậm trễ bất ngờ từ nhà cung cấp.)", "warehouse"),
    ("reorder point", "/riːˈɔːdə pɔɪnt/", "điểm đặt hàng lại khi tồn kho chạm ngưỡng tối thiểu (cụm danh từ)", "The software automatically triggers a purchase alert when inventory hits the reorder point. (Phần mềm sẽ tự động phát cảnh báo mua hàng khi lượng tồn kho chạm điểm đặt hàng lại.)", "warehouse"),
    ("stock keeping unit", "/stɒk ˈkiːpɪŋ ˈjuːnɪt/", "mã phân loại hàng hóa lưu kho - SKU (cụm danh từ)", "Each color and size variation is assigned a unique stock keeping unit in our catalog. (Mỗi biến thể màu sắc và kích cỡ đều được gán một mã phân loại SKU duy nhất trong danh mục của chúng tôi.)", "warehouse"),
    ("palletization", "/ˌpælɪtaɪˈzeɪʃn/", "việc chất xếp hàng hóa lên kệ pallet (danh từ)", "Proper palletization stabilizes heavy boxes and speeds up mechanical loading. (Việc chất hàng lên pallet đúng quy cách giúp cố định các thùng nặng và tăng tốc độ bốc xếp bằng máy.)", "warehouse"),
    ("forklift", "/ˈfɔːklɪft/", "xe nâng hàng chuyên dụng trong kho (danh từ)", "Only certified operators are permitted to drive electric forklifts inside the storage facility. (Chỉ những nhân viên vận hành có chứng chỉ mới được phép lái xe nâng điện bên trong kho lưu trữ.)", "warehouse"),
    ("loading dock", "/ˈləʊdɪŋ dɒk/", "khu vực bến bốc dỡ hàng của kho (cụm danh từ)", "Delivery trucks must back into bay three at the northern loading dock. (Xe tải giao hàng phải lùi vào ô số ba tại bến bốc dỡ phía bắc.)", "warehouse"),
    ("cross-docking", "/ˈkrɒs dɒkɪŋ/", "kỹ thuật phân phối hàng trực tiếp không qua lưu kho (danh từ)", "Cross-docking allows incoming shipments to be sorted and loaded onto outbound trucks immediately. (Kỹ thuật cross-docking cho phép các lô hàng mới đến được phân loại và bốc ngay lên xe tải đi giao.)", "warehouse"),
    ("distribution center", "/ˌdɪstrɪˈbjuːʃn ˈsentə(r)/", "trung tâm phân phối hàng hóa (cụm danh từ)", "The company opened a regional distribution center near the highway to shorten transit times. (Công ty đã mở một trung tâm phân phối khu vực gần đường cao tốc để rút ngắn thời gian vận chuyển.)", "warehouse"),
    ("fulfillment center", "/fʊlˈfɪlmənt ˈsentə(r)/", "trung tâm hoàn tất đơn hàng thương mại điện tử (cụm danh từ)", "Robotic sorters at our fulfillment center process over ten thousand parcels per hour. (Robot phân loại tại trung tâm hoàn tất đơn hàng của chúng tôi xử lý hơn mười nghìn bưu kiện mỗi giờ.)", "warehouse"),
    ("order picking", "/ˈɔːdə ˈpɪkɪŋ/", "quy trình nhặt hàng theo đơn tại kho (cụm danh từ)", "Voice-directed order picking has significantly improved warehouse staff productivity. (Quy trình nhặt hàng điều khiển bằng giọng nói đã cải thiện đáng kể năng suất của nhân viên kho.)", "warehouse"),
    ("shrinkage", "/ˈʃrɪŋkɪdʒ/", "sự hao hụt thất thoát hàng hóa trong kho (danh từ)", "Installing security cameras helped reduce inventory shrinkage caused by pilferage and damage. (Việc lắp đặt camera an ninh đã giúp giảm tỷ lệ hao hụt hàng tồn kho do mất cắp vặt và hư hỏng.)", "warehouse"),
    ("perishable goods", "/ˈperɪʃəbl ɡʊdz/", "hàng hóa dễ hư hỏng (thực phẩm tươi, dược phẩm) (cụm danh từ)", "Perishable goods must be stored in temperature-controlled chambers upon arrival. (Hàng hóa dễ hư hỏng phải được bảo quản trong buồng kiểm soát nhiệt độ ngay khi vừa đến kho.)", "warehouse"),
    ("cold chain", "/kəʊld tʃeɪn/", "chuỗi cung ứng lạnh bảo quản nhiệt độ thấp (cụm danh từ)", "Any break in the cold chain can compromise the efficacy of medical vaccines. (Bất kỳ sự đứt gãy nào trong chuỗi cung ứng lạnh đều có thể làm hỏng hiệu lực của vắc-xin y tế.)", "warehouse"),
    ("shelf life", "/ˈʃelf laɪf/", "thời hạn sử dụng / tuổi thọ lưu kho của sản phẩm (cụm danh từ)", "Vacuum packaging extends the shelf life of roasted coffee beans by several months. (Đóng gói hút chân không giúp kéo dài thời hạn bảo quản của hạt cà phê rang thêm vài tháng.)", "warehouse"),
    ("first in, first out", "/fɜːst ɪn fɜːst aʊt/", "nhập trước, xuất trước - nguyên tắc FIFO (cụm thuật ngữ)", "Food warehouses strictly follow the first in, first out method to prevent expiration waste. (Các kho thực phẩm tuân thủ nghiêm ngặt nguyên tắc nhập trước xuất trước để tránh lãng phí do hết hạn.)", "warehouse"),
    ("last in, first out", "/lɑːst ɪn fɜːst aʊt/", "nhập sau, xuất trước - nguyên tắc LIFO (cụm thuật ngữ)", "Bulk construction materials like sand and gravel are often managed using last in, first out. (Vật liệu xây dựng rời như cát và sỏi thường được quản lý theo nguyên tắc nhập sau xuất trước.)", "warehouse"),
    ("barcode scanner", "/ˈbɑːkəʊd ˈskænə(r)/", "máy quét mã vạch kiểm kho (cụm danh từ)", "Workers use handheld barcode scanners to log every pallet entering the storage zone. (Công nhân sử dụng máy quét mã vạch cầm tay để ghi nhận từng pallet đi vào khu vực lưu trữ.)", "warehouse"),
    ("radio-frequency identification", "/ˈreɪdiəʊ ˈfriːkwənsi aɪˌdentɪfɪˈkeɪʃn/", "công nghệ nhận dạng qua tần số vô tuyến - RFID (cụm danh từ)", "Radio-frequency identification tags allow instant tracking of crates without line-of-sight scanning. (Thẻ RFID cho phép theo dõi tức thì các kiện hàng mà không cần quét trực diện.)", "warehouse"),
    ("dead stock", "/ded stɒk/", "hàng tồn kho chết / hàng lỗi thời không bán được (cụm danh từ)", "Obsolete electronic accessories quickly turn into dead stock that occupies valuable shelf space. (Phụ kiện điện tử lỗi thời nhanh chóng biến thành hàng tồn kho chết chiếm dụng diện tích kệ quý giá.)", "warehouse"),
    ("backorder", "/ˈbækɔːdə(r)/", "đơn đặt hàng chờ giao sau do tạm hết hàng (danh từ)", "Temporarily out-of-stock items will be placed on backorder and shipped next Monday. (Các mặt hàng tạm hết sẽ được đưa vào danh sách chờ giao bổ sung và gửi đi vào thứ Hai tới.)", "warehouse"),
    ("inventory turnover", "/ˈɪnvəntri ˈtɜːnəʊvə(r)/", "hệ số vòng quay hàng tồn kho (cụm danh từ)", "A high inventory turnover ratio indicates strong sales and efficient stock management. (Hệ số vòng quay hàng tồn kho cao cho thấy doanh số bán hàng tốt và quản lý kho hiệu quả.)", "warehouse"),

    # Subtopic 3: Dây chuyền sản xuất & Kiểm định chất lượng (25)
    ("assembly line", "/əˈsembli laɪn/", "dây chuyền lắp ráp sản xuất (cụm danh từ)", "Technicians halted the assembly line immediately after detecting a sensor malfunction. (Các kỹ thuật viên đã cho dừng dây chuyền lắp ráp ngay sau khi phát hiện lỗi cảm biến.)", "manufacturing"),
    ("quality assurance", "/ˈkwɒləti əˈʃʊərəns/", "sự đảm bảo chất lượng theo quy trình - QA (cụm danh từ)", "Our quality assurance team audits supplier factories twice a year to ensure compliance. (Đội ngũ đảm bảo chất lượng của chúng tôi đánh giá nhà máy của nhà cung cấp hai lần mỗi năm để đảm bảo tuân thủ.)", "manufacturing"),
    ("quality control", "/ˈkwɒləti kənˈtrəʊl/", "sự kiểm soát chất lượng sản phẩm thực tế - QC (cụm danh từ)", "Every finished circuit board must pass rigorous quality control testing before packaging. (Mỗi bảng mạch hoàn thiện đều phải vượt qua khâu kiểm soát chất lượng nghiêm ngặt trước khi đóng gói.)", "manufacturing"),
    ("lean manufacturing", "/liːn ˌmænjuˈfæktʃərɪŋ/", "phương pháp sản xuất tinh gọn chống lãng phí (cụm danh từ)", "Adopting lean manufacturing principles helped the plant cut material waste by thirty percent. (Áp dụng các nguyên tắc sản xuất tinh gọn đã giúp nhà máy cắt giảm 30% lượng phế liệu.)", "manufacturing"),
    ("just-in-time production", "/dʒʌst ɪn taɪm prəˈdʌkʃn/", "mô hình sản xuất vừa đúng lúc - JIT (cụm danh từ)", "Just-in-time production minimizes storage costs by receiving parts only as they are needed. (Sản xuất vừa đúng lúc giúp giảm thiểu chi phí lưu kho bằng cách chỉ nhận linh kiện đúng khi cần lắp ráp.)", "manufacturing"),
    ("raw material", "/rɔː məˈtɪəriəl/", "nguyên vật liệu thô đầu vào (cụm danh từ)", "Rising steel prices have significantly increased our raw material expenses this quarter. (Giá thép tăng cao đã làm tăng đáng kể chi phí nguyên vật liệu thô của chúng tôi trong quý này.)", "manufacturing"),
    ("work in progress", "/wɜːk ɪn ˈprəʊɡres/", "bán thành phẩm đang sản xuất dở dang - WIP (cụm danh từ)", "Accountants valued the work in progress on the factory floor at the end of the fiscal period. (Kế toán viên đã định giá lượng bán thành phẩm đang làm dở tại xưởng vào cuối kỳ tài chính.)", "manufacturing"),
    ("finished goods", "/ˈfɪnɪʃt ɡʊdz/", "thành phẩm hoàn chỉnh sẵn sàng xuất xưởng (cụm danh từ)", "Once inspected, finished goods are transferred directly to the central dispatch warehouse. (Sau khi kiểm tra xong, thành phẩm hoàn chỉnh được chuyển thẳng tới kho điều vận trung tâm.)", "manufacturing"),
    ("bill of materials", "/bɪl əv məˈtɪəriəlz/", "bảng định mức nguyên vật liệu sản xuất - BOM (cụm danh từ)", "Engineers updated the bill of materials to include the new lithium battery module. (Các kỹ sư đã cập nhật bảng định mức nguyên vật liệu để đưa thêm mô-đun pin lithium mới vào.)", "manufacturing"),
    ("production capacity", "/prəˈdʌkʃn kəˈpæsəti/", "công suất sản xuất tối đa của nhà máy (cụm danh từ)", "Adding a night shift expanded the plant's monthly production capacity by twenty-five percent. (Việc mở thêm ca đêm đã giúp mở rộng công suất sản xuất hàng tháng của nhà máy thêm 25%.)", "manufacturing"),
    ("bottleneck", "/ˈbɒtlnek/", "điểm nghẽn cổ chai làm chậm dây chuyền (danh từ)", "Slow packaging machinery created a severe bottleneck at the end of the production line. (Máy đóng gói chậm chạp đã tạo ra một điểm nghẽn nghiêm trọng ở cuối dây chuyền sản xuất.)", "manufacturing"),
    ("downtime", "/ˈdaʊntaɪm/", "thời gian ngừng máy / ngưng hoạt động sản xuất (danh từ)", "Unscheduled equipment downtime cost the manufacturer thousands of dollars per hour. (Thời gian ngừng máy ngoài dự kiến đã khiến nhà sản xuất thiệt hại hàng nghìn đô la mỗi giờ.)", "manufacturing"),
    ("preventive maintenance", "/prɪˈventɪv ˈmeɪntənəns/", "bảo trì phòng ngừa định kỳ (cụm danh từ)", "Routine preventive maintenance keeps industrial turbines running at peak efficiency. (Bảo trì phòng ngừa định kỳ giúp các tua-bin công nghiệp luôn vận hành ở hiệu suất cao nhất.)", "manufacturing"),
    ("defect rate", "/ˈdiːfekt reɪt/", "tỷ lệ sản phẩm lỗi / tỷ lệ phế phẩm (cụm danh từ)", "Automated optical inspection lowered our solder defect rate to less than one percent. (Hệ thống kiểm tra quang học tự động đã kéo giảm tỷ lệ lỗi mối hàn của chúng tôi xuống dưới 1%.)", "manufacturing"),
    ("product recall", "/ˈprɒdʌkt ˈriːkɔːl/", "đợt thu hồi sản phẩm lỗi từ thị trường (cụm danh từ)", "The automaker issued a voluntary product recall due to a faulty airbag inflator. (Hãng xe hơi đã phát lệnh thu hồi sản phẩm tự nguyện do bộ bơm túi khí bị lỗi.)", "manufacturing"),
    ("batch number", "/bætʃ ˈnʌmbə(r)/", "số lô sản xuất in trên bao bì (cụm danh từ)", "Consumers should check the batch number stamped on the lid before returning defective jars. (Người tiêu dùng nên kiểm tra số lô sản xuất được dập trên nắp trước khi gửi trả các lọ bị lỗi.)", "manufacturing"),
    ("prototype", "/ˈprəʊtətaɪp/", "nguyên mẫu thử nghiệm đầu tiên (danh từ)", "The industrial design team unveiled a working prototype of the foldable monitor. (Nhóm thiết kế công nghiệp đã trình làng một nguyên mẫu hoạt động được của màn hình gập.)", "manufacturing"),
    ("mass production", "/mæs prəˈdʌkʃn/", "sự sản xuất hàng loạt quy mô công nghiệp (cụm danh từ)", "Mass production of the new electric scooter will commence in the third quarter. (Việc sản xuất hàng loạt mẫu xe máy điện mới sẽ bắt đầu vào quý ba.)", "manufacturing"),
    ("original equipment manufacturer", "/əˈrɪdʒənl ɪˈkwɪpmənt ˌmænjuˈfæktʃərə(r)/", "nhà sản xuất thiết bị gốc - OEM (cụm danh từ)", "Our factory serves as an original equipment manufacturer for several European appliance brands. (Nhà máy của chúng tôi đóng vai trò là nhà sản xuất thiết bị gốc cho nhiều thương hiệu gia dụng châu Âu.)", "manufacturing"),
    ("calibration", "/ˌkælɪˈbreɪʃn/", "sự hiệu chuẩn độ chính xác của thiết bị đo (danh từ)", "Precision scales require monthly calibration to guarantee accurate chemical mixing ratios. (Các cân tiểu ly độ chính xác cao cần được hiệu chuẩn hàng tháng để đảm bảo tỷ lệ pha trộn hóa chất chuẩn xác.)", "manufacturing"),
    ("iso certification", "/ˌaɪ es ˈəʊ ˌsɜːtɪfɪˈkeɪʃn/", "chứng nhận tiêu chuẩn quản lý quốc tế ISO (cụm danh từ)", "Achieving ISO certification helped our plant win lucrative aerospace supply contracts. (Việc đạt chứng nhận ISO đã giúp nhà máy của chúng tôi giành được các hợp đồng cung ứng hàng không giá trị lớn.)", "manufacturing"),
    ("non-compliance", "/ˌnɒn kəmˈplaɪəns/", "sự không tuân thủ quy chuẩn kỹ thuật hoặc an toàn (danh từ)", "The inspector cited the workshop for non-compliance with occupational noise regulations. (Thanh tra viên đã lập biên bản phân xưởng vì không tuân thủ quy định về tiếng ồn lao động.)", "manufacturing"),
    ("random sampling", "/ˈrændəm ˈsɑːmplɪŋ/", "phương pháp lấy mẫu kiểm tra ngẫu nhiên (cụm danh từ)", "Quality inspectors perform random sampling on five percent of every incoming shipment. (Các kiểm soát viên chất lượng thực hiện lấy mẫu ngẫu nhiên trên 5% mỗi lô hàng nhập kho.)", "manufacturing"),
    ("tolerance level", "/ˈtɒlərəns ˈlevl/", "mức dung sai kỹ thuật cho phép (cụm danh từ)", "Machined engine pistons must stay within a microscopic tolerance level of two microns. (Các pít-tông động cơ gia công cơ khí phải nằm trong mức dung sai siêu nhỏ là hai micromet.)", "manufacturing"),
    ("fabrication", "/ˌfæbrɪˈkeɪʃn/", "sự chế tạo / gia công kết cấu kim loại hoặc linh kiện (danh từ)", "Custom steel fabrication takes approximately三個 weeks from blueprint approval. -> Wait let's fix typo: Custom steel fabrication takes approximately three weeks from blueprint approval. (Việc gia công kết cấu thép theo yêu cầu mất khoảng ba tuần kể từ khi phê duyệt bản vẽ.)", "manufacturing"),

    # Subtopic 4: Đặt hàng, Đấu thầu & Bảo hiểm hàng hóa (25)
    ("purchase order", "/ˈpɜːtʃəs ˈɔːdə(r)/", "đơn đặt mua hàng chính thức - PO (cụm danh từ)", "Suppliers will not release any merchandise without an authorized purchase order number. (Nhà cung cấp sẽ không xuất bất kỳ lô hàng nào nếu không có mã số đơn đặt mua hàng được phê duyệt.)", "procurement"),
    ("purchase requisition", "/ˈpɜːtʃəs ˌrekwɪˈzɪʃn/", "phiếu đề nghị mua sắm vật tư nội bộ (cụm danh từ)", "Department heads must approve a purchase requisition before the buyer contacts vendors. (Trưởng bộ phận phải phê duyệt phiếu đề nghị mua hàng trước khi nhân viên thu mua liên hệ nhà cung cấp.)", "procurement"),
    ("request for quotation", "/rɪˈkwest fɔː kwəʊˈteɪʃn/", "yêu cầu báo giá gửi nhà cung cấp - RFQ (cụm danh từ)", "We sent a request for quotation to five packaging vendors to compare unit prices. (Chúng tôi đã gửi yêu cầu báo giá tới năm nhà cung cấp bao bì để so sánh đơn giá.)", "procurement"),
    ("request for proposal", "/rɪˈkwest fɔː prəˈpəʊzl/", "hồ sơ mời thầu / yêu cầu đề xuất giải pháp - RFP (cụm danh từ)", "The logistics director published a request for proposal for nationwide cold-storage transport. (Giám đốc logistics đã phát hành hồ sơ mời thầu cho dịch vụ vận tải kho lạnh toàn quốc.)", "procurement"),
    ("competitive bidding", "/kəmˈpetətɪv ˈbɪdɪŋ/", "đấu thầu cạnh tranh công khai (cụm danh từ)", "Public infrastructure materials are procured strictly through transparent competitive bidding. (Vật tư hạ tầng công cộng được mua sắm nghiêm ngặt thông qua đấu thầu cạnh tranh minh bạch.)", "procurement"),
    ("lead time", "/ˈliːd taɪm/", "thời gian chờ từ lúc đặt hàng đến khi nhận hàng (cụm danh từ)", "Imported semiconductor chips currently have a lead time of sixteen weeks. (Chip bán dẫn nhập khẩu hiện có thời gian chờ giao hàng lên tới mười sáu tuần.)", "procurement"),
    ("letter of credit", "/ˈletə əv ˈkredɪt/", "thư tín dụng ngân hàng bảo lãnh thanh toán - L/C (cụm danh từ)", "For first-time overseas buyers, we require payment via an irrevocable letter of credit. (Đối với người mua nước ngoài lần đầu, chúng tôi yêu cầu thanh toán bằng thư tín dụng không hủy ngang.)", "procurement"),
    ("telegraphic transfer", "/ˌtelɪˈɡræfɪk ˈtrænsfɜː(r)/", "chuyển tiền bằng điện báo ngân hàng - T/T (cụm danh từ)", "The contract stipulates a thirty percent deposit by telegraphic transfer upon order confirmation. (Hợp đồng quy định khoản đặt cọc 30% bằng hình thức điện chuyển tiền T/T ngay khi xác nhận đơn hàng.)", "procurement"),
    ("cash on delivery", "/kæʃ ɒn dɪˈlɪvəri/", "giao hàng thu tiền mặt tại chỗ - COD (cụm thuật ngữ)", "Local spare-parts couriers still accept cash on delivery for urgent workshop orders. (Các đơn vị giao phụ tùng nội địa vẫn chấp nhận hình thức giao hàng thu tiền mặt cho các đơn hàng xưởng khẩn cấp.)", "procurement"),
    ("marine cargo insurance", "/məˈriːn ˈkɑːɡəʊ ɪnˈʃʊərəns/", "bảo hiểm hàng hóa vận chuyển đường biển (cụm danh từ)", "Comprehensive marine cargo insurance covers losses from rough seas and vessel collisions. (Bảo hiểm hàng hóa đường biển toàn diện chi trả cho các tổn thất do biển động và va chạm tàu thuyền.)", "procurement"),
    ("general average", "/ˈdʒenrəl ˈævərɪdʒ/", "tổn thất chung trong vận tải hàng hải (cụm danh từ)", "When containers were jettisoned to save the ship, the carrier declared general average. (Khi các container bị buộc phải vứt xuống biển để cứu tàu, hãng tàu đã tuyên bố tổn thất chung.)", "procurement"),
    ("damage claim", "/ˈdæmɪdʒ kleɪm/", "yêu cầu bồi thường thiệt hại hàng hóa (cụm danh từ)", "Photographs of the crushed pallets were attached to the formal damage claim sent to the insurer. (Hình ảnh các pallet bị dập nát đã được đính kèm vào hồ sơ yêu cầu bồi thường thiệt hại gửi công ty bảo hiểm.)", "procurement"),
    ("salvage value", "/ˈsælvɪdʒ ˈvæljuː/", "giá trị thu hồi thanh lý của tài sản hoặc hàng hư hỏng (cụm danh từ)", "Even after water damage, the scrap metal retained a modest salvage value. (Ngay cả sau khi bị hư hại do ngấm nước, số kim loại phế liệu vẫn giữ được một phần giá trị thanh lý thu hồi.)", "procurement"),
    ("volume discount", "/ˈvɒljuːm ˈdɪskaʊnt/", "chiết khấu giảm giá theo số lượng mua lớn (cụm danh từ)", "By consolidating orders across three branches, we negotiated a twelve percent volume discount. (Bằng cách gom đơn hàng của cả ba chi nhánh, chúng tôi đã đàm phán được mức chiết khấu số lượng 12%.)", "procurement"),
    ("framework agreement", "/ˈfreɪmwɜːk əˈɡriːmənt/", "hợp đồng khung dài hạn với nhà cung cấp (cụm danh từ)", "Signing a two-year framework agreement locked in fixed unit prices for aluminum sheets. (Việc ký kết hợp đồng khung hai năm đã giúp cố định đơn giá cho mặt hàng tấm nhôm.)", "procurement"),
    ("service level agreement", "/ˈsɜːvɪs ˈlevl əˈɡriːmənt/", "thỏa thuận cam kết chất lượng dịch vụ - SLA (cụm danh từ)", "Our service level agreement guarantees ninety-nine percent on-time delivery across metropolitan zones. (Thỏa thuận cam kết chất lượng dịch vụ của chúng tôi đảm bảo tỷ lệ giao hàng đúng hạn đạt 99% tại các khu đô thị.)", "procurement"),
    ("liquidated damages", "/ˈlɪkwɪdeɪtɪd ˈdæmɪdʒɪz/", "khoản tiền phạt bồi thường vi phạm hợp đồng định trước (cụm danh từ)", "Late delivery of the turbines will trigger liquidated damages of five thousand dollars per day. (Việc giao tua-bin trễ hạn sẽ kích hoạt điều khoản phạt vi phạm hợp đồng ở mức năm nghìn đô la mỗi ngày.)", "procurement"),
    ("strategic sourcing", "/strəˈtiːdʒɪk ˈsɔːsɪŋ/", "hoạt động tìm nguồn cung ứng chiến lược (cụm danh từ)", "Strategic sourcing focuses on total lifecycle cost rather than just the lowest initial bid. (Tìm nguồn cung ứng chiến lược tập trung vào tổng chi phí vòng đời hơn là chỉ nhìn vào giá chào thầu thấp nhất ban đầu.)", "procurement"),
    ("single sourcing", "/ˈsɪŋɡl ˈsɔːsɪŋ/", "việc mua hàng từ một nhà cung cấp độc quyền duy nhất (cụm danh từ)", "Relying on single sourcing leaves the assembly plant vulnerable to regional strikes. (Việc phụ thuộc vào một nhà cung cấp duy nhất khiến nhà máy lắp ráp dễ bị tổn thương khi có đình công khu vực.)", "procurement"),
    ("third-party logistics", "/θɜːd ˈpɑːti ləˈdʒɪstɪks/", "dịch vụ logistics bên thứ ba - 3PL (cụm danh từ)", "Partnering with a third-party logistics provider allowed us to scale regional distribution rapidly. (Hợp tác với nhà cung cấp dịch vụ logistics bên thứ ba đã cho phép chúng tôi mở rộng mạng lưới phân phối khu vực một cách nhanh chóng.)", "procurement"),
    ("last-mile delivery", "/lɑːst maɪl dɪˈlɪvəri/", "giao hàng chặng cuối tới tận tay người nhận (cụm danh từ)", "Electric vans are increasingly deployed for urban last-mile delivery to reduce emissions. (Xe tải điện ngày càng được triển khai nhiều cho chặng giao hàng cuối trong đô thị nhằm giảm khí thải.)", "procurement"),
    ("reverse logistics", "/rɪˈvɜːs ləˈdʒɪstɪks/", "quy trình logistics ngược (thu hồi hàng đổi trả/tái chế) (cụm danh từ)", "Efficient reverse logistics streamlines the refurbishment and resale of returned electronics. (Quy trình logistics ngược hiệu quả giúp tối ưu hóa việc tân trang và bán lại các thiết bị điện tử bị hoàn trả.)", "procurement"),
    ("freight collect", "/freɪt kəˈlekt/", "cước phí vận chuyển trả sau tại cảng đến (cụm thuật ngữ)", "The sample machinery was dispatched on a freight collect basis at the consignee's request. (Máy móc mẫu đã được gửi đi theo hình thức cước phí trả sau theo yêu cầu của người nhận hàng.)", "procurement"),
    ("freight prepaid", "/freɪt ˌpriːˈpeɪd/", "cước phí vận chuyển trả trước tại cảng đi (cụm thuật ngữ)", "All export documents must clearly state freight prepaid before the vessel departs. (Mọi chứng từ xuất khẩu phải ghi rõ cước phí đã trả trước trước khi tàu khởi hành.)", "procurement"),
    ("traceability", "/ˌtreɪsəˈbɪləti/", "khả năng truy xuất nguồn gốc chuỗi cung ứng (danh từ)", "Blockchain ledgers provide end-to-end traceability for organic coffee shipments from farm to cup. (Sổ cái chuỗi khối cung cấp khả năng truy xuất nguồn gốc toàn diện cho các lô hàng cà phê hữu cơ từ nông trại tới tách cà phê.)", "procurement"),
]
# Fix the one sentence in fabrication just in case:
deck_06_raw[74] = (
    "fabrication",
    "/ˌfæbrɪˈkeɪʃn/",
    "sự chế tạo / gia công kết cấu kim loại hoặc linh kiện (danh từ)",
    "Custom steel fabrication takes approximately three weeks from blueprint approval. (Việc gia công kết cấu thép theo yêu cầu mất khoảng ba tuần kể từ khi phê duyệt bản vẽ.)",
    "manufacturing",
)


# ==============================================================================
# DECK 7: English for IT & Software Engineering (100 cards)
# ==============================================================================
deck_07_raw = [
    # Subtopic 1: Phát triển phần mềm & Kiến trúc hệ thống (25)
    ("microservices architecture", "/ˌmaɪkrəʊˈsɜːvɪsɪz ˈɑːkɪtektʃə(r)/", "kiến trúc vi dịch vụ (cụm danh từ)", "Migrating to a microservices architecture allowed each engineering squad to deploy independently. (Việc chuyển đổi sang kiến trúc vi dịch vụ cho phép từng nhóm kỹ sư triển khai phần mềm độc lập.)", "architecture"),
    ("monolithic application", "/ˌmɒnəˈlɪθɪk ˌæplɪˈkeɪʃn/", "ứng dụng nguyên khối (cụm danh từ)", "Maintaining a massive monolithic application became difficult as the engineering team doubled in size. (Việc bảo trì một ứng dụng nguyên khối khổng lồ trở nên khó khăn khi quy mô đội ngũ kỹ sư tăng gấp đôi.)", "architecture"),
    ("application programming interface", "/ˌæplɪˈkeɪʃn ˈprəʊɡræmɪŋ ˈɪntəfeɪs/", "giao diện lập trình ứng dụng - API (cụm danh từ)", "Our public application programming interface processes millones of payment requests every day. (Giao diện lập trình ứng dụng công khai của chúng tôi xử lý hàng triệu yêu cầu thanh toán mỗi ngày.)", "architecture"),
    ("software development kit", "/ˈsɒftweə dɪˈveləpmənt kɪt/", "bộ công cụ phát triển phần mềm - SDK (cụm danh từ)", "Developers can integrate biometric login in minutes using our mobile software development kit. (Lập trình viên có thể tích hợp đăng nhập sinh trắc học chỉ trong vài phút bằng bộ công cụ SDK di động của chúng tôi.)", "architecture"),
    ("refactoring", "/ˌriːˈfæktərɪŋ/", "việc tái cấu trúc mã nguồn cho sạch và tối ưu hơn (danh từ)", "Continuous code refactoring keeps the system maintainable without altering external behavior. (Việc tái cấu trúc mã nguồn liên tục giúp hệ thống dễ bảo trì mà không làm thay đổi hành vi bên ngoài.)", "coding"),
    ("backward compatibility", "/ˈbækwəd kəmˌpætəˈbɪləti/", "khả năng tương thích ngược với phiên bản cũ (cụm danh từ)", "Version 3.0 maintains full backward compatibility with legacy client plugins. (Phiên bản 3.0 duy trì khả năng tương thích ngược hoàn toàn với các tiện ích mở rộng của khách hàng cũ.)", "architecture"),
    ("version control", "/ˈvɜːʃn kənˈtrəʊl/", "hệ thống quản lý phiên bản mã nguồn (cụm danh từ)", "Distributed version control enables hundreds of developers to collaborate on the same codebase. (Hệ thống quản lý phiên bản phân tán cho phép hàng trăm lập trình viên cùng cộng tác trên một kho mã nguồn.)", "git"),
    ("pull request", "/pʊl rɪˈkwest/", "yêu cầu gộp nhánh mã nguồn (cụm danh từ)", "Please link the issue ticket in your pull request description before asking for a review. (Vui lòng đính kèm mã thẻ công việc vào phần mô tả pull request trước khi yêu cầu duyệt mã.)", "git"),
    ("merge conflict", "/mɜːdʒ ˈkɒnflɪkt/", "xung đột khi gộp nhánh mã nguồn (cụm danh từ)", "Editing the same configuration file on two branches caused a complex merge conflict. (Việc chỉnh sửa cùng một tệp cấu hình trên hai nhánh đã gây ra xung đột gộp mã phức tạp.)", "git"),
    ("code review", "/kəʊd rɪˈvjuː/", "quy trình duyệt và đánh giá mã nguồn đồng cấp (cụm danh từ)", "Thorough peer code reviews catch logic flaws early and spread domain knowledge across the team. (Quy trình duyệt mã kỹ lưỡng giữa các đồng nghiệp giúp phát hiện sớm lỗi logic và lan tỏa kiến thức chuyên môn trong nhóm.)", "git"),
    ("dependency injection", "/dɪˈpendənsi ɪnˈdʒekʃn/", "kỹ thuật tiêm phụ thuộc trong lập trình (cụm danh từ)", "Using dependency injection makes our service classes much easier to mock during unit testing. (Sử dụng kỹ thuật tiêm phụ thuộc giúp các lớp dịch vụ của chúng ta dễ dàng tạo giả lập hơn nhiều khi kiểm thử đơn vị.)", "architecture"),
    ("asynchronous programming", "/eɪˈsɪŋkrənəs ˈprəʊɡræmɪŋ/", "lập trình bất đồng bộ (cụm danh từ)", "Asynchronous programming prevents the user interface from freezing during heavy network calls. (Lập trình bất đồng bộ ngăn giao diện người dùng bị đơ trong lúc thực hiện các tác vụ gọi mạng nặng.)", "coding"),
    ("concurrency", "/kənˈkʌrənsi/", "tính đồng thời / khả năng xử lý nhiều tác vụ cùng lúc (danh từ)", "Go's lightweight routines are designed to handle high concurrency with minimal memory overhead. (Các luồng nhẹ của ngôn ngữ Go được thiết kế để xử lý tính đồng thời cao với chi phí bộ nhớ tối thiểu.)", "coding"),
    ("multithreading", "/ˌmʌltiˈθredɪŋ/", "kỹ thuật xử lý đa luồng (danh từ)", "Proper synchronization locks are essential when implementing multithreading on shared data structures. (Các khóa đồng bộ hóa chuẩn xác là yếu tố thiết yếu khi triển khai đa luồng trên các cấu trúc dữ liệu dùng chung.)", "coding"),
    ("middleware", "/ˈmɪdlweə(r)/", "phần mềm hoặc lớp trung gian xử lý luồng request (danh từ)", "Authentication middleware verifies the JSON Web Token before routing requests to the controller. (Lớp trung gian xác thực sẽ kiểm tra mã JWT trước khi điều hướng yêu cầu vào bộ điều khiển.)", "architecture"),
    ("object-oriented programming", "/ˈɒbdʒɪkt ˈɔːrientɪd ˈprəʊɡræmɪŋ/", "lập trình hướng đối tượng - OOP (cụm danh từ)", "Encapsulation and polymorphism are foundational pillars of object-oriented programming. (Tính đóng gói và tính đa hình là những trụ cột nền tảng của lập trình hướng đối tượng.)", "coding"),
    ("design pattern", "/dɪˈzaɪn ˈpætn/", "mẫu thiết kế phần mềm chuẩn mực (cụm danh từ)", "The factory design pattern decouples object creation from the underlying class implementation. (Mẫu thiết kế Factory giúp tách biệt việc khởi tạo đối tượng khỏi phần cài đặt lớp bên dưới.)", "architecture"),
    ("legacy code", "/ˈleɡəsi kəʊd/", "mã nguồn cũ kỹ kế thừa từ hệ thống đời trước (cụm danh từ)", "Wrapping legacy code in automated characterization tests makes modernization safer. (Bao bọc mã nguồn cũ bằng các bài kiểm thử đặc tả tự động giúp quá trình hiện đại hóa an toàn hơn.)", "coding"),
    ("deprecation", "/ˌdeprəˈkeɪʃn/", "trạng thái ngừng khuyến khích sử dụng tính năng sắp loại bỏ (danh từ)", "The console logged a deprecation warning for the old authentication endpoint. (Bảng điều khiển đã ghi nhận cảnh báo ngừng sử dụng đối với điểm cuối xác thực cũ.)", "coding"),
    ("boilerplate code", "/ˈbɔɪləpleɪt kəʊd/", "đoạn mã khuôn mẫu lặp đi lặp lại (cụm danh từ)", "Modern annotations eliminate hundreds of lines of repetitive boilerplate code. (Các chú thích hiện đại giúp loại bỏ hàng trăm dòng mã khuôn mẫu lặp đi lặp lại.)", "coding"),
    ("open-source repository", "/ˌəʊpən ˈsɔːs rɪˈpɒzətri/", "kho lưu trữ mã nguồn mở (cụm danh từ)", "Contributors from around the world submitted patches to the open-source repository. (Những người đóng góp từ khắp nơi trên thế giới đã gửi các bản vá lỗi lên kho mã nguồn mở.)", "git"),
    ("event-driven architecture", "/ɪˈvent ˈdrɪvn ˈɑːkɪtektʃə(r)/", "kiến trúc hệ thống hướng sự kiện (cụm danh từ)", "An event-driven architecture decouples producers and consumers using message brokers. (Kiến trúc hướng sự kiện giúp tách rời bên phát và bên nhận thông qua các hệ thống môi giới tin nhắn.)", "architecture"),
    ("rate limiting", "/reɪt ˈlɪmɪtɪŋ/", "cơ chế giới hạn tần suất gửi yêu cầu truy cập (cụm danh từ)", "Strict rate limiting protects our public API gateway from abusive traffic spikes. (Cơ chế giới hạn tần suất truy cập nghiêm ngặt bảo vệ cổng API công khai của chúng tôi khỏi các đợt lưu lượng truy cập bất thường.)", "architecture"),
    ("webhook", "/ˈwebhʊk/", "cơ chế gọi lại HTTP tự động khi có sự kiện phát sinh (danh từ)", "Stripe sends a webhook notification to our server whenever a customer subscription renews. (Stripe gửi thông báo qua webhook tới máy chủ của chúng tôi mỗi khi gói đăng ký của khách hàng được gia hạn.)", "architecture"),
    ("serialization", "/ˌsɪəriəlaɪˈzeɪʃn/", "quá trình tuần tự hóa đối tượng thành định dạng lưu trữ/truyền tải (danh từ)", "Binary serialization formats like Protocol Buffers reduce network payload size significantly. (Các định dạng tuần tự hóa nhị phân như Protocol Buffers làm giảm đáng kể kích thước gói dữ liệu qua mạng.)", "coding"),

    # Subtopic 2: Quy trình Agile/Scrum & Quản lý sản phẩm (25)
    ("product backlog", "/ˈprɒdʌkt ˈbæklɒɡ/", "danh sách tồn đọng các tính năng và yêu cầu sản phẩm (cụm danh từ)", "The product owner reprioritized the product backlog based on enterprise customer feedback. (Product Owner đã sắp xếp lại thứ tự ưu tiên của danh sách công việc sản phẩm dựa trên phản hồi từ khách hàng doanh nghiệp.)", "agile"),
    ("sprint planning", "/sprɪnt ˈplænɪŋ/", "buổi họp lập kế hoạch cho chu kỳ Sprint (cụm danh từ)", "During sprint planning, the engineering team commits to a realistic set of user stories. (Trong buổi họp lập kế hoạch Sprint, nhóm kỹ sư cam kết thực hiện một tập hợp các yêu cầu người dùng khả thi.)", "agile"),
    ("daily stand-up", "/ˈdeɪli ˈstænd ʌp/", "buổi họp đứng cập nhật tiến độ nhanh hàng ngày (cụm danh từ)", "We keep our daily stand-up under fifteen minutes to highlight progress and surface blockers. (Chúng tôi giữ buổi họp đứng hàng ngày dưới mười lăm phút để điểm nhanh tiến độ và nêu các vướng mắc.)", "agile"),
    ("sprint retrospective", "/sprɪnt ˌretrəˈspektɪv/", "buổi họp nhìn lại và cải tiến quy trình sau mỗi Sprint (cụm danh từ)", "Action items from the sprint retrospective helped streamline our deployment pipeline. (Các đầu việc rút ra từ buổi họp nhìn lại Sprint đã giúp tối ưu hóa đường ống triển khai phần mềm của chúng tôi.)", "agile"),
    ("user story", "/ˈjuːzə ˈstɔːri/", "câu chuyện mô tả nhu cầu tính năng từ góc nhìn người dùng (cụm danh từ)", "Every user story should clearly articulate who the user is and what value they gain. (Mỗi câu chuyện người dùng cần diễn đạt rõ người dùng là ai và họ nhận được giá trị gì.)", "agile"),
    ("acceptance criteria", "/əkˈseptəns kraɪˈtɪəriə/", "tiêu chí nghiệm thu tính năng hoàn thành (cụm danh từ)", "QA engineers write automated test cases directly from the ticket's acceptance criteria. (Các kỹ sư kiểm thử viết kịch bản kiểm thử tự động trực tiếp từ tiêu chí nghiệm thu của thẻ công việc.)", "agile"),
    ("minimum viable product", "/ˈmɪnɪməm ˈvaɪəbl ˈprɒdʌkt/", "sản phẩm khả dụng tối thiểu để kiểm chứng thị trường - MVP (cụm danh từ)", "Launching a minimum viable product allowed the startup to validate user demand within six weeks. (Việc tung ra sản phẩm khả dụng tối thiểu đã cho phép công ty khởi nghiệp kiểm chứng nhu cầu người dùng trong vòng sáu tuần.)", "agile"),
    ("proof of concept", "/pruːf əv ˈkɒnsept/", "bản thử nghiệm chứng minh tính khả thi kỹ thuật - PoC (cụm danh từ)", "We built a quick proof of concept to verify whether the AI model could run on edge devices. (Chúng tôi đã xây dựng nhanh một bản thử nghiệm PoC để kiểm chứng liệu mô hình AI có thể chạy trên thiết bị biên hay không.)", "agile"),
    ("technical debt", "/ˈteknɪkl det/", "nợ kỹ thuật phát sinh do chọn giải pháp làm nhanh tạm thời (cụm danh từ)", "Allocating twenty percent of each sprint to pay down technical debt prevents long-term slowdown. (Dành 20% thời lượng mỗi Sprint để giải quyết nợ kỹ thuật giúp ngăn ngừa tình trạng trì trệ về lâu dài.)", "agile"),
    ("scope creep", "/skəʊp kriːp/", "tình trạng phình to phạm vi dự án ngoài tầm kiểm soát (cụm danh từ)", "Adding unapproved visual tweaks mid-sprint led to severe scope creep and missed deadlines. (Việc thêm thắt các chỉnh sửa giao diện chưa được duyệt vào giữa Sprint đã dẫn đến tình trạng phình phạm vi nghiêm trọng và trễ hạn.)", "agile"),
    ("story point", "/ˈstɔːri pɔɪnt/", "đơn vị ước lượng độ phức tạp tương đối của công việc (cụm danh từ)", "The team assigned eight story points to the payment gateway integration due to its complexity. (Nhóm đã gán tám điểm độ phức tạp cho tác vụ tích hợp cổng thanh toán vì tính chất phức tạp của nó.)", "agile"),
    ("burndown chart", "/ˈbɜːndaʊn tʃɑːt/", "biểu đồ theo dõi khối lượng công việc còn lại trong Sprint (cụm danh từ)", "A flat line on the burndown chart indicated that several tasks were stuck in code review. (Đường nằm ngang trên biểu đồ burndown cho thấy nhiều tác vụ đang bị kẹt ở khâu duyệt mã.)", "agile"),
    ("scrum master", "/skrʌm ˈmɑːstə(r)/", "người điều phối quy trình Scrum và tháo gỡ rào cản cho nhóm (cụm danh từ)", "Our scrum master facilitated a cross-team meeting to resolve the API dependency issue. (Scrum Master của chúng tôi đã điều phối một cuộc họp liên nhóm để giải quyết vấn đề phụ thuộc API.)", "agile"),
    ("product owner", "/ˈprɒdʌkt ˈəʊnə(r)/", "người làm chủ định hướng và tối đa hóa giá trị sản phẩm - PO (cụm danh từ)", "The product owner demoed the new analytics dashboard to key executives on Friday. (Product Owner đã trình diễn bảng điều khiển phân tích mới cho các lãnh đạo chủ chốt vào thứ Sáu.)", "agile"),
    ("kanban board", "/ˈkænbæn bɔːd/", "bảng trực quan hóa luồng trạng thái công việc Kanban (cụm danh từ)", "Limiting work-in-progress columns on the kanban board improved our overall cycle time. (Việc giới hạn số lượng thẻ đang làm dở trên bảng Kanban đã cải thiện tổng thời gian hoàn thành công việc của chúng tôi.)", "agile"),
    ("feature flag", "/ˈfiːtʃə flæɡ/", "công tắc bật/tắt tính năng từ xa không cần triển khai lại code (cụm danh từ)", "Wrapping the new checkout flow in a feature flag lets us enable it gradually for ten percent of users. (Bọc luồng thanh toán mới trong một công tắc tính năng cho phép chúng tôi bật thử nghiệm dần cho 10% người dùng.)", "agile"),
    ("release notes", "/rɪˈliːs nəʊts/", "ghi chú thông tin chi tiết về bản phát hành phần mềm (cụm danh từ)", "Technical writers compiled comprehensive release notes detailing all bug fixes and security patches. (Đội ngũ viết tài liệu kỹ thuật đã biên soạn bản ghi chú phát hành toàn diện nêu rõ mọi lỗi đã sửa và bản vá bảo mật.)", "agile"),
    ("product roadmap", "/ˈprɒdʌkt ˈrəʊdmæp/", "lộ trình phát triển sản phẩm chiến lược (cụm danh từ)", "The quarterly product roadmap outlines our upcoming enterprise security and reporting milestones. (Lộ trình sản phẩm hàng quý phác thảo các cột mốc bảo mật doanh nghiệp và báo cáo sắp tới của chúng tôi.)", "agile"),
    ("wireframe", "/ˈwaɪəfreɪm/", "bản phác thảo khung xương giao diện người dùng (danh từ)", "Designers shared low-fidelity wireframes to gather early feedback on page layout and navigation. (Các nhà thiết kế đã chia sẻ bản phác thảo khung giao diện cơ bản để thu thập phản hồi sớm về bố cục trang và điều hướng.)", "agile"),
    ("user onboarding", "/ˈjuːzə ˈɒnbɔːdɪŋ/", "quy trình hướng dẫn người dùng mới làm quen ứng dụng (cụm danh từ)", "Simplifying the user onboarding tutorial boosted seven-day retention rates by fifteen percent. (Đơn giản hóa phần hướng dẫn người dùng mới đã thúc đẩy tỷ lệ giữ chân sau bảy ngày tăng thêm 15%.)", "agile"),
    ("blocker", "/ˈblɒkə(r)/", "trở ngại nghiêm trọng làm đình trệ tiến độ công việc (danh từ)", "Missing sandbox credentials became a major blocker for the third-party shipping integration. (Việc thiếu thông tin đăng nhập môi trường thử nghiệm đã trở thành một rào cản lớn cho việc tích hợp giao hàng bên thứ ba.)", "agile"),
    ("backlog grooming", "/ˈbæklɒɡ ˈɡruːmɪŋ/", "buổi làm mịn, ước lượng và làm rõ danh sách công việc tồn đọng (cụm danh từ)", "Regular backlog grooming ensures that upcoming tickets are well-defined before sprint planning. (Việc làm mịn danh sách công việc thường xuyên đảm bảo các thẻ sắp tới đều được định nghĩa rõ ràng trước buổi lập kế hoạch Sprint.)", "agile"),
    ("velocity", "/vəˈlɒsəti/", "tốc độ hoàn thành điểm công việc trung bình của nhóm qua các Sprint (danh từ)", "Tracking team velocity over six sprints helped us predict the release date with high confidence. (Theo dõi tốc độ làm việc của nhóm qua sáu kỳ Sprint đã giúp chúng tôi dự đoán ngày phát hành với độ tin cậy cao.)", "agile"),
    ("milestone", "/ˈmaɪlstəʊn/", "cột mốc quan trọng trong tiến độ dự án (danh từ)", "Completing the cloud database migration marked a major milestone in our digital transformation. (Hoàn thành việc dịch chuyển cơ sở dữ liệu lên đám mây đã đánh dấu một cột mốc lớn trong quá trình chuyển đổi số của chúng tôi.)", "agile"),
    ("go-live", "/ˈɡəʊ laɪv/", "thời điểm đưa hệ thống vào vận hành thực tế chính thức (danh từ)", "The engineering support team remained on standby throughout the weekend go-live window. (Đội ngũ hỗ trợ kỹ thuật đã túc trực xuyên suốt khung giờ đưa hệ thống vào vận hành chính thức dịp cuối tuần.)", "agile"),

    # Subtopic 3: Hạ tầng Cloud, DevOps & Cơ sở dữ liệu (25)
    ("continuous integration", "/kənˈtɪnjuəs ˌɪntɪˈɡreɪʃn/", "tích hợp mã nguồn và chạy kiểm thử tự động liên tục - CI (cụm danh từ)", "Our continuous integration server runs over two thousand unit tests on every commit. (Máy chủ tích hợp liên tục của chúng tôi chạy hơn hai nghìn bài kiểm thử đơn vị trên mỗi lần đẩy mã.)", "cloud"),
    ("continuous deployment", "/kənˈtɪnjuəs dɪˈplɔɪmənt/", "triển khai tự động liên tục lên môi trường thực tế - CD (cụm danh từ)", "Automated continuous deployment pipelines deliver verified code changes to production within minutes. (Đường ống triển khai liên tục tự động đưa các thay đổi mã nguồn đã xác thực lên môi trường thực tế chỉ trong vài phút.)", "cloud"),
    ("load balancer", "/ləʊd ˈbælənsə(r)/", "bộ cân bằng tải phân phối lưu lượng giữa các máy chủ (cụm danh từ)", "The cloud load balancer distributes incoming HTTPS traffic evenly across healthy application instances. (Bộ cân bằng tải đám mây phân phối lưu lượng HTTPS đến một cách đồng đều giữa các máy chủ ứng dụng đang hoạt động tốt.)", "cloud"),
    ("auto-scaling", "/ˈɔːtəʊ ˈskeɪlɪŋ/", "khả năng tự động co giãn số lượng máy chủ theo tải thực tế (danh từ)", "Configuring auto-scaling policies saved thirty percent on our monthly cloud infrastructure bill. (Thiết lập chính sách tự động co giãn tài nguyên đã giúp tiết kiệm 30% hóa đơn hạ tầng đám mây hàng tháng của chúng tôi.)", "cloud"),
    ("virtual machine", "/ˈvɜːtʃuəl məˈʃiːn/", "máy ảo chạy trên nền tảng ảo hóa - VM (cụm danh từ)", "Each legacy workload runs inside an isolated virtual machine with dedicated CPU cores. (Mỗi tác vụ hệ thống cũ chạy bên trong một máy ảo cô lập với số nhân CPU dành riêng.)", "cloud"),
    ("container orchestration", "/kənˈteɪnə ˌɔːkɪˈstreɪʃn/", "điều phối và quản lý cụm container tự động (Kubernetes) (cụm danh từ)", "Kubernetes has become the industry standard for enterprise container orchestration. (Kubernetes đã trở thành tiêu chuẩn công nghiệp cho việc điều phối container trong doanh nghiệp.)", "cloud"),
    ("infrastructure as code", "/ˈɪnfrəstrʌktʃə æz kəʊd/", "quản lý và cấp phát hạ tầng mạng/máy chủ bằng mã lệnh - IaC (cụm danh từ)", "Using Terraform for infrastructure as code prevents configuration drift across environments. (Sử dụng Terraform để quản lý hạ tầng bằng mã lệnh giúp ngăn chặn sự sai lệch cấu hình giữa các môi trường.)", "cloud"),
    ("serverless computing", "/ˈsɜːvələs kəmˈpjuːtɪŋ/", "điện toán phi máy chủ (chỉ trả tiền theo thời gian hàm thực thi) (cụm danh từ)", "Serverless computing eliminates the need to provision or patch underlying operating systems. (Điện toán phi máy chủ loại bỏ nhu cầu phải cấp phát hay vá lỗi hệ điều hành bên dưới.)", "cloud"),
    ("content delivery network", "/ˈkɒntent dɪˈlɪvəri ˈnetwɜːk/", "mạng lưới phân phối nội dung toàn cầu - CDN (cụm danh từ)", "Serving static images through a content delivery network drastically reduced page load times. (Phục vụ hình ảnh tĩnh thông qua mạng lưới phân phối nội dung CDN đã làm giảm mạnh thời gian tải trang.)", "cloud"),
    ("high availability", "/haɪ əˌveɪləˈbɪləti/", "tính sẵn sàng hoạt động liên tục cao của hệ thống - HA (cụm danh từ)", "Deploying database nodes across multiple availability zones ensures high availability during power outages. (Triển khai các nút cơ sở dữ liệu trên nhiều vùng sẵn sàng khác nhau giúp đảm bảo tính sẵn sàng cao khi xảy ra sự cố mất điện.)", "cloud"),
    ("disaster recovery", "/dɪˈzɑːstə rɪˈkʌvəri/", "kế hoạch khôi phục hệ thống và dữ liệu sau thảm họa - DR (cụm danh từ)", "We conduct bi-annual disaster recovery drills to verify our backup restoration speed. (Chúng tôi tiến hành diễn tập khôi phục sau thảm họa hai lần mỗi năm để kiểm chứng tốc độ phục hồi bản sao lưu.)", "cloud"),
    ("relational database", "/rɪˈleɪʃənl ˈdeɪtəbeɪs/", "cơ sở dữ liệu quan hệ (SQL) (cụm danh từ)", "Financial ledger transactions are stored in a relational database to guarantee ACID compliance. (Các giao dịch sổ cái tài chính được lưu trữ trong cơ sở dữ liệu quan hệ để đảm bảo tuân thủ nguyên tắc toàn vẹn ACID.)", "database"),
    ("database migration", "/ˈdeɪtəbeɪs maɪˈɡreɪʃn/", "việc cập nhật cấu trúc bảng hoặc dịch chuyển cơ sở dữ liệu (cụm danh từ)", "Always test your database migration scripts on a staging clone before running them in production. (Hãy luôn chạy thử các kịch bản cập nhật cấu trúc cơ sở dữ liệu trên bản sao thử nghiệm trước khi thực thi trên môi trường thật.)", "database"),
    ("database indexing", "/ˈdeɪtəbeɪs ˈɪndeksɪŋ/", "kỹ thuật đánh chỉ mục giúp tăng tốc độ truy vấn cơ sở dữ liệu (cụm danh từ)", "Proper database indexing reduced the customer search query execution time from four seconds to ten milliseconds. (Việc đánh chỉ mục cơ sở dữ liệu hợp lý đã giảm thời gian thực thi truy vấn tìm kiếm khách hàng từ bốn giây xuống còn mười mili giây.)", "database"),
    ("sharding", "/ˈʃɑːdɪŋ/", "kỹ thuật phân mảnh cơ sở dữ liệu ngang ra nhiều máy chủ (danh từ)", "Horizontal database sharding distributes billions of user records across independent storage clusters. (Kỹ thuật phân mảnh cơ sở dữ liệu theo chiều ngang giúp phân tán hàng tỷ bản ghi người dùng trên các cụm lưu trữ độc lập.)", "database"),
    ("replication", "/ˌreplɪˈkeɪʃn/", "cơ chế nhân bản sao lưu dữ liệu đồng bộ giữa các máy chủ (danh từ)", "Read-replica database replication offloads heavy reporting queries from the primary master node. (Cơ chế nhân bản cơ sở dữ liệu sang các máy chủ chỉ đọc giúp giảm tải các truy vấn báo cáo nặng khỏi máy chủ chính.)", "database"),
    ("in-memory caching", "/ɪn ˈmeməri ˈkæʃɪŋ/", "lưu bộ nhớ đệm tốc độ cao trực tiếp trên RAM (Redis/Memcached) (cụm danh từ)", "Implementing Redis for in-memory caching slashed database read load by seventy percent. (Triển khai Redis để lưu bộ nhớ đệm trên RAM đã cắt giảm 70% tải đọc vào cơ sở dữ liệu.)", "database"),
    ("latency", "/ˈleɪtnsi/", "độ trễ phản hồi của mạng hoặc hệ thống (danh từ)", "High-frequency trading platforms optimize network routing to achieve sub-millisecond latency. (Các nền tảng giao dịch tần suất cao tối ưu hóa định tuyến mạng để đạt độ trễ dưới một mili giây.)", "cloud"),
    ("throughput", "/ˈθruːpʊt/", "thông lượng / khối lượng dữ liệu xử lý được trong một đơn vị thời gian (danh từ)", "Batching database inserts significantly increased our data ingestion throughput. (Việc gom nhóm các lệnh chèn cơ sở dữ liệu đã làm tăng đáng kể thông lượng thu nhận dữ liệu của chúng tôi.)", "cloud"),
    ("bandwidth", "/ˈbændwɪdθ/", "băng thông đường truyền mạng (danh từ)", "Video streaming services compress media files to conserve network bandwidth on mobile connections. (Các dịch vụ phát video trực tuyến nén tệp đa phương tiện để tiết kiệm băng thông mạng trên kết nối di động.)", "cloud"),
    ("reverse proxy", "/rɪˈvɜːs ˈprɒksi/", "máy chủ proxy đảo ngược đứng trước bảo vệ và điều phối vào máy chủ đích (cụm danh từ)", "Nginx acts as a reverse proxy that handles SSL termination and static file compression. (Nginx đóng vai trò là một máy chủ proxy đảo ngược xử lý giải mã SSL và nén tệp tĩnh.)", "cloud"),
    ("staging environment", "/ˈsteɪdʒɪŋ ɪnˈvaɪrənmənt/", "môi trường tiền sản xuất mô phỏng hệ thống thật để kiểm thử (cụm danh từ)", "Every release candidate must soak in the staging environment for twenty-four hours before launch. (Mỗi bản ứng viên phát hành phải chạy thử nghiệm ổn định trên môi trường staging trong 24 giờ trước khi ra mắt.)", "cloud"),
    ("production environment", "/prəˈdʌkʃn ɪnˈvaɪrənmənt/", "môi trường vận hành thực tế trực tiếp phục vụ người dùng cuối (cụm danh từ)", "Direct manual edits to the production environment are strictly prohibited by security policy. (Mọi thao tác chỉnh sửa thủ công trực tiếp trên môi trường vận hành thực tế đều bị nghiêm cấm theo chính sách bảo mật.)", "cloud"),
    ("rollback", "/ˈrəʊlbæk/", "thao tác quay lui hệ thống về phiên bản ổn định trước đó khi có lỗi (danh từ)", "When error rates spiked after deployment, the DevOps engineer triggered an immediate rollback. (Khi tỷ lệ lỗi tăng vọt sau khi triển khai, kỹ sư DevOps đã kích hoạt thao tác quay lui phiên bản ngay lập tức.)", "cloud"),
    ("zero-downtime deployment", "/ˈzɪərəʊ ˈdaʊntaɪm dɪˈplɔɪmənt/", "kỹ thuật triển khai phiên bản mới không gây gián đoạn dịch vụ (cụm danh từ)", "Blue-green routing enables zero-downtime deployment during peak business hours. (Kỹ thuật định tuyến xanh-lam/xanh-lục cho phép triển khai phần mềm không gián đoạn ngay trong giờ hành chính cao điểm.)", "cloud"),

    # Subtopic 4: Kiểm thử, Bảo mật & Xử lý sự cố (Debugging) (25)
    ("unit testing", "/ˈjuːnɪt ˈtestɪŋ/", "kiểm thử đơn vị từng hàm hoặc module độc lập (cụm danh từ)", "Comprehensive unit testing ensures that complex tax calculation functions handle all inputs accurately. (Kiểm thử đơn vị toàn diện đảm bảo các hàm tính thuế phức tạp xử lý chính xác mọi dữ liệu đầu vào.)", "testing"),
    ("integration testing", "/ˌɪntɪˈɡreɪʃn ˈtestɪŋ/", "kiểm thử tích hợp sự tương tác giữa các thành phần hệ thống (cụm danh từ)", "Integration testing revealed a schema mismatch between the billing service and the notification queue. (Kiểm thử tích hợp đã phát hiện sự lệch chuẩn cấu trúc dữ liệu giữa dịch vụ thanh toán và hàng đợi thông báo.)", "testing"),
    ("end-to-end testing", "/end tuː end ˈtestɪŋ/", "kiểm thử toàn diện luồng người dùng từ đầu đến cuối - E2E (cụm danh từ)", "Automated end-to-end testing simulates real browser interactions from login to checkout. (Kiểm thử đầu-cuối tự động mô phỏng các tương tác trình duyệt thực tế từ lúc đăng nhập đến khi thanh toán.)", "testing"),
    ("regression testing", "/rɪˈɡreʃn ˈtestɪŋ/", "kiểm thử hồi quy nhằm đảm bảo bản sửa lỗi không làm hỏng tính năng cũ (cụm danh từ)", "Running the full regression testing suite confirmed that the patch did not break existing workflows. (Chạy toàn bộ bộ kiểm thử hồi quy đã xác nhận rằng bản vá không làm hỏng các luồng công việc hiện có.)", "testing"),
    ("test coverage", "/test ˈkʌvərɪdʒ/", "tỷ lệ phần trăm mã nguồn được bao phủ bởi các bài kiểm thử (cụm danh từ)", "Our repository enforces a minimum test coverage threshold of eighty percent on all new pull requests. (Kho mã nguồn của chúng tôi áp dụng ngưỡng độ bao phủ kiểm thử tối thiểu 80% đối với mọi yêu cầu gộp mã mới.)", "testing"),
    ("stack trace", "/stæk treɪs/", "vết ngăn xếp hiển thị chuỗi lời gọi hàm dẫn tới dòng phát sinh lỗi (cụm danh từ)", "Analyzing the exception stack trace pinpointed the exact line where the null pointer occurred. (Phân tích vết ngăn xếp của ngoại lệ đã chỉ ra chính xác dòng lệnh xảy ra lỗi con trỏ rỗng.)", "debugging"),
    ("memory leak", "/ˈmeməri liːk/", "lỗi rò rỉ bộ nhớ không được giải phóng làm cạn kiệt RAM (cụm danh từ)", "Unclosed event listeners caused a gradual memory leak that crashed the worker process overnight. (Các bộ lắng nghe sự kiện không được đóng đã gây ra lỗi rò rỉ bộ nhớ dần dần làm sập tiến trình xử lý sau một đêm.)", "debugging"),
    ("race condition", "/reɪs kənˈdɪʃn/", "lỗi tranh chấp dữ liệu khi nhiều luồng cùng truy cập không đồng bộ (cụm danh từ)", "A subtle race condition allowed two concurrent requests to deduct the same wallet balance twice. (Một lỗi tranh chấp luồng tinh vi đã khiến hai yêu cầu đồng thời trừ tiền cùng một số dư ví tới hai lần.)", "debugging"),
    ("deadlock", "/ˈdedlɒk/", "tình trạng khóa chết khi hai tiến trình chờ tài nguyên của nhau vô tận (danh từ)", "Acquiring database row locks in a consistent order prevents transaction deadlocks. (Việc chiếm giữ khóa dòng cơ sở dữ liệu theo một thứ tự nhất quán giúp ngăn ngừa tình trạng khóa chết giao dịch.)", "debugging"),
    ("edge case", "/edʒ keɪs/", "trường hợp biên hiếm gặp hoặc cực đoan dễ gây lỗi phần mềm (cụm danh từ)", "Testing leap-year birthdates uncovered an edge case in our age verification algorithm. (Kiểm thử ngày sinh vào năm nhuận đã phát hiện ra một trường hợp biên gây lỗi trong thuật toán xác minh độ tuổi của chúng tôi.)", "debugging"),
    ("hotfix", "/ˈhɒtfɪks/", "bản vá lỗi khẩn cấp được đẩy thẳng lên môi trường thực tế (danh từ)", "Engineers deployed an emergency hotfix to resolve the broken password reset link. (Các kỹ sư đã triển khai một bản vá khẩn cấp để khắc phục liên kết đặt lại mật khẩu bị hỏng.)", "debugging"),
    ("root cause analysis", "/ruːt kɔːz əˈnæləsɪs/", "quá trình phân tích tìm nguyên nhân gốc rễ của sự cố - RCA (cụm danh từ)", "The root cause analysis revealed that an expired TLS certificate triggered the outage. (Báo cáo phân tích nguyên nhân gốc rễ chỉ ra rằng chứng chỉ bảo mật TLS hết hạn đã gây ra vụ sập hệ thống.)", "debugging"),
    ("json web token", "/ˌdʒeɪsən web ˈtəʊkən/", "mã thông báo xác thực định dạng JSON - JWT (cụm danh từ)", "The server signs a JSON Web Token upon login so stateless APIs can verify user identity. (Máy chủ ký phát hành một mã JSON Web Token khi đăng nhập để các API phi trạng thái có thể xác minh danh tính người dùng.)", "security"),
    ("role-based access control", "/rəʊl beɪst ˈækses kənˈtrəʊl/", "cơ chế kiểm soát quyền truy cập dựa trên vai trò - RBAC (cụm danh từ)", "Role-based access control ensures that junior support agents cannot view sensitive billing records. (Kiểm soát truy cập dựa trên vai trò đảm bảo nhân viên hỗ trợ cấp dưới không thể xem hồ sơ thanh toán nhạy cảm.)", "security"),
    ("public key infrastructure", "/ˈpʌblɪk kiː ˈɪnfrəstrʌktʃə(r)/", "hạ tầng khóa công khai quản lý chứng chỉ số bảo mật - PKI (cụm danh từ)", "Enterprise networks rely on public key infrastructure to issue and revoke digital TLS certificates. (Mạng doanh nghiệp dựa vào hạ tầng khóa công khai để cấp phát và thu hồi các chứng chỉ bảo mật số TLS.)", "security"),
    ("vulnerability assessment", "/ˌvʌlnərəˈbɪləti əˈsesmənt/", "quy trình rà soát và đánh giá lỗ hổng bảo mật hệ thống (cụm danh từ)", "Automated vulnerability assessments scan our container images for outdated libraries every night. (Quy trình đánh giá lỗ hổng tự động quét các ảnh container của chúng tôi hàng đêm để tìm thư viện lỗi thời.)", "security"),
    ("penetration testing", "/ˌpenɪˈtreɪʃn ˈtestɪŋ/", "kiểm thử xâm nhập giả lập tấn công để tìm điểm yếu bảo mật - Pentest (cụm danh từ)", "An external cybersecurity firm conducted penetration testing prior to our banking app launch. (Một công ty an ninh mạng độc lập đã tiến hành kiểm thử xâm nhập trước khi ứng dụng ngân hàng của chúng tôi ra mắt.)", "security"),
    ("sql injection", "/ˌes kjuː ˈel ɪnˈdʒekʃn/", "lỗ hổng tấn công chèn mã lệnh SQL độc hại vào câu truy vấn (cụm danh từ)", "Using parameterized queries completely neutralizes the risk of SQL injection attacks. (Sử dụng câu truy vấn tham số hóa giúp vô hiệu hóa hoàn toàn nguy cơ tấn công chèn mã SQL.)", "security"),
    ("cross-site scripting", "/krɒs saɪt ˈskrɪptɪŋ/", "lỗ hổng tấn công chèn mã kịch bản độc hại qua trang web - XSS (cụm danh từ)", "Sanitizing user-submitted HTML comments prevents malicious cross-site scripting exploits. (Làm sạch các bình luận HTML do người dùng gửi lên giúp ngăn chặn hành vi khai thác lỗ hổng XSS độc hại.)", "security"),
    ("denial-of-service attack", "/dɪˈnaɪəl əv ˈsɜːvɪs əˈtæk/", "cuộc tấn công từ chối dịch vụ làm tê liệt máy chủ - DoS/DDoS (cụm danh từ)", "Cloudflare mitigated a massive distributed denial-of-service attack targeting our login portal. (Cloudflare đã chặn đứng một cuộc tấn công từ chối dịch vụ phân tán quy mô lớn nhắm vào cổng đăng nhập của chúng tôi.)", "security"),
    ("single sign-on", "/ˈsɪŋɡl ˈsaɪn ɒn/", "cơ chế đăng nhập một lần cho nhiều hệ thống liên kết - SSO (cụm danh từ)", "Enterprise clients prefer single sign-on integration so employees can log in with corporate credentials. (Khách hàng doanh nghiệp ưa chuộng tích hợp đăng nhập một lần SSO để nhân viên có thể đăng nhập bằng tài khoản công ty.)", "security"),
    ("payload", "/ˈpeɪləʊd/", "phần dữ liệu thực tế được truyền tải trong gói tin hoặc yêu cầu API (danh từ)", "Compressing the JSON payload with Gzip cut mobile API response sizes in half. (Việc nén dữ liệu JSON payload bằng Gzip đã cắt giảm một nửa kích thước phản hồi API trên di động.)", "debugging"),
    ("breakpoint", "/ˈbreɪkpɔɪnt/", "điểm dừng tạm thời đặt trong trình gỡ lỗi để kiểm tra trạng thái biến (danh từ)", "Set a conditional breakpoint inside the loop to inspect the array values on the fifth iteration. (Hãy đặt một điểm dừng có điều kiện bên trong vòng lặp để kiểm tra giá trị mảng ở lần lặp thứ năm.)", "debugging"),
    ("sandbox environment", "/ˈsændbɒks ɪnˈvaɪrənmənt/", "môi trường hộp cát cô lập để thử nghiệm mã hoặc thanh toán an toàn (cụm danh từ)", "Developers can simulate credit card declines safely using the payment provider's sandbox environment. (Lập trình viên có thể mô phỏng các giao dịch thẻ tín dụng bị từ chối một cách an toàn bằng môi trường hộp cát của nhà cung cấp thanh toán.)", "testing"),
    ("post-mortem report", "/ˌpəʊst ˈmɔːtəm rɪˈpɔːt/", "báo cáo mổ xẻ phân tích và rút kinh nghiệm sau sự cố hệ thống (cụm danh từ)", "A blameless post-mortem report focuses on strengthening system resilience rather than punishing individuals. (Một báo cáo phân tích sau sự cố trên tinh thần không đổ lỗi sẽ tập trung vào việc củng cố sức chịu đựng của hệ thống hơn là trừng phạt cá nhân.)", "debugging"),
]

# Fix typo in card 3 of Deck 7 ("milliones" -> "millions"):
deck_07_raw[2] = (
    "application programming interface",
    "/ˌæplɪˈkeɪʃn ˈprəʊɡræmɪŋ ˈɪntəfeɪs/",
    "giao diện lập trình ứng dụng - API (cụm danh từ)",
    "Our public application programming interface processes millions of payment requests every day. (Giao diện lập trình ứng dụng công khai của chúng tôi xử lý hàng triệu yêu cầu thanh toán mỗi ngày.)",
    "architecture",
)


# ==============================================================================
# DECK 8: Modern English Idioms & Slang (80 cards)
# ==============================================================================
deck_08_raw = [
    # Subtopic 1: Thành ngữ cảm xúc & Tình huống đời thường (20)
    ("bite the bullet", "/baɪt ðə ˈbʊlɪt/", "cắn răng chịu đựng đối mặt với việc khó tránh (thành ngữ)", "I finally decided to bite the bullet and pay for the expensive dental surgery. (Cuối cùng tôi đã quyết định cắn răng chịu đựng chi trả cho ca phẫu thuật nha khoa đắt đỏ đó.)", "daily-idioms"),
    ("throw in the towel", "/θrəʊ ɪn ðə ˈtaʊəl/", "chấp nhận bỏ cuộc, đầu hàng sau khi đã cố hết sức (thành ngữ)", "After three years of losing money, the restaurant owners finally decided to throw in the towel. (Sau ba năm thua lỗ liên tiếp, những người chủ nhà hàng cuối cùng đã quyết định bỏ cuộc.)", "daily-idioms"),
    ("spill the beans", "/spɪl ðə biːnz/", "lỡ miệng làm lộ bí mật (thành ngữ)", "Don't spill the beans about Sarah's surprise birthday party tomorrow night! (Đừng có lỡ miệng làm lộ bí mật về bữa tiệc sinh nhật bất ngờ của Sarah tối mai nhé!)", "daily-idioms"),
    ("under the weather", "/ˈʌndə ðə ˈweðə(r)/", "cảm thấy mệt mỏi, hơi ốm trong người (thành ngữ)", "I'm feeling a bit under the weather today, so I'll work from home. (Hôm nay tôi cảm thấy hơi mệt trong người nên sẽ làm việc tại nhà.)", "daily-idioms"),
    ("over the moon", "/ˈəʊvə ðə muːn/", "vui sướng tột độ / hạnh phúc ngập tràn (thành ngữ)", "She was over the moon when she received her scholarship acceptance letter. (Cô ấy đã vui sướng tột độ khi nhận được thư báo trúng tuyển học bổng.)", "daily-idioms"),
    ("walk on eggshells", "/wɔːk ɒn ˈeɡʃelz/", "đi nhẹ nói khẽ, dè dặt vì sợ làm ai phật lòng (thành ngữ)", "Everyone in the office has been walking on eggshells since the director lost his temper. (Mọi người trong văn phòng đều phải đi nhẹ nói khẽ từ lúc giám đốc nổi nóng.)", "daily-idioms"),
    ("cold feet", "/kəʊld fiːt/", "sự chùn bước, hồi hộp lo sợ ngay trước sự kiện trọng đại (thành ngữ)", "He almost got cold feet the night before signing the mortgage contract. (Anh ấy suýt chút nữa đã chùn bước vào đêm trước ngày ký hợp đồng thế chấp mua nhà.)", "daily-idioms"),
    ("blessing in disguise", "/ˈblesɪŋ ɪn dɪsˈɡaɪz/", "trong cái rủi có cái may (thành ngữ)", "Missing that flight turned out to be a blessing in disguise because I met my future business partner at the airport lounge. (Việc lỡ chuyến bay đó hóa ra lại là trong cái rủi có cái may vì tôi đã gặp đối tác kinh doanh tương lai của mình tại phòng chờ sân bay.)", "daily-idioms"),
    ("burn the midnight oil", "/bɜːn ðə ˈmɪdnaɪt ɔɪl/", "thức khuya cày cuốc học tập hoặc làm việc (thành ngữ)", "Medical students often burn the midnight oil during final exam weeks. (Sinh viên y khoa thường xuyên thức khuya đèn sách trong những tuần thi cuối kỳ.)", "daily-idioms"),
    ("hit the nail on the head", "/hɪt ðə neɪl ɒn ðə hed/", "nói trúng phóc bản chất vấn đề (thành ngữ)", "You really hit the nail on the head when you said our team lacks clear communication channels. (Bạn thực sự đã nói trúng phóc vấn đề khi nhận xét nhóm chúng ta thiếu các kênh giao tiếp rõ ràng.)", "daily-idioms"),
    ("let the cat out of the bag", "/let ðə kæt aʊt əv ðə bæɡ/", "vô tình để lộ chuyện bí mật (thành ngữ)", "Tim accidentally let the cat out of the bag about their upcoming wedding in Bali. (Tim đã vô tình để lộ bí mật về đám cưới sắp tới của họ tại Bali.)", "daily-idioms"),
    ("butterflies in one's stomach", "/ˈbʌtəflaɪz ɪn wʌnz ˈstʌmək/", "cảm giác bồn chồn, hồi hộp trong bụng (thành ngữ)", "I always get butterflies in my stomach right before stepping onto the stage. (Tôi luôn cảm thấy bồn chồn hồi hộp trong bụng ngay trước khi bước lên sân khấu.)", "daily-idioms"),
    ("cry over spilt milk", "/kraɪ ˈəʊvə spɪlt mɪlk/", "tiếc nuối vô ích chuyện đã lỡ không thể cứu vãn (thành ngữ)", "There's no use crying over spilt milk; let's focus on fixing the presentation for tomorrow. (Tiếc nuối chuyện đã lỡ cũng chẳng ích gì; hãy tập trung sửa lại bài thuyết trình cho ngày mai thôi.)", "daily-idioms"),
    ("sit on the fence", "/sɪt ɒn ðə fens/", "giữ thái độ trung lập, chần chừ chưa nghiêng về bên nào (thành ngữ)", "You can't sit on the fence forever—eventually you have to vote on the proposal. (Bạn không thể giữ thái độ lưỡng lự mãi được—cuối cùng bạn vẫn phải bỏ phiếu cho đề xuất này.)", "daily-idioms"),
    ("add fuel to the fire", "/æd ˈfjuːəl tuː ðə ˈfaɪə(r)/", "đổ thêm dầu vào lửa làm tình hình căng thẳng hơn (thành ngữ)", "Arguing back in public will only add fuel to the fire, so stay calm. (Cãi lại ở nơi đông người chỉ như đổ thêm dầu vào lửa thôi, vì vậy hãy giữ bình tĩnh.)", "daily-idioms"),
    ("cost an arm and a leg", "/kɒst ən ɑːm ənd ə leɡ/", "đắt cắt cổ / tốn một khoản tiền khổng lồ (thành ngữ)", "Renting a studio apartment in central London nowadays costs an arm and a leg. (Thuê một căn hộ khép kín ở trung tâm Luân Đôn ngày nay đắt cắt cổ.)", "daily-idioms"),
    ("once in a blue moon", "/wʌns ɪn ə bluː muːn/", "hiếm hoi lắm mới xảy ra một lần (thành ngữ)", "My brother lives in Canada now, so we only see each other once in a blue moon. (Anh trai tôi hiện sống ở Canada nên hiếm hoi lắm anh em tôi mới gặp nhau một lần.)", "daily-idioms"),
    ("beat around the bush", "/biːt əˈraʊnd ðə bʊʃ/", "nói vòng vo tam quốc, né tránh vấn đề chính (thành ngữ)", "Stop beating around the bush and tell me honestly what happened to my car. (Đừng nói vòng vo nữa, hãy nói thật cho tôi biết chuyện gì đã xảy ra với chiếc xe của tôi đi.)", "daily-idioms"),
    ("pull someone's leg", "/pʊl ˈsʌmwʌnz leɡ/", "trêu chọc, nói đùa cho ai đó tưởng thật (thành ngữ)", "Relax, I didn't really quit my job—I'm just pulling your leg! (Thư giãn đi, tôi không thực sự nghỉ việc đâu—tôi chỉ đang trêu bạn chút thôi!)", "daily-idioms"),
    ("a piece of cake", "/ə piːs əv keɪk/", "chuyện nhỏ như ăn kẹo, dễ như trở bàn tay (thành ngữ)", "After months of intensive practice, passing the driving test was a piece of cake. (Sau nhiều tháng luyện tập cao độ, việc vượt qua kỳ thi sát hạch lái xe dễ như trở bàn tay.)", "daily-idioms"),

    # Subtopic 2: Idioms chốn công sở & Kinh doanh (20)
    ("think outside the box", "/θɪŋk ˌaʊtsaɪd ðə bɒks/", "tư duy đột phá, sáng tạo vượt khỏi lối mòn (thành ngữ)", "To beat larger competitors, our marketing team needs to think outside the box. (Để đánh bại các đối thủ lớn hơn, đội ngũ tiếp thị của chúng ta cần phải tư duy đột phá vượt khỏi lối mòn.)", "business-idioms"),
    ("go the extra mile", "/ɡəʊ ði ˈekstrə maɪl/", "nỗ lực vượt mức mong đợi để đạt kết quả tốt nhất (thành ngữ)", "Our account manager always goes the extra mile to resolve client emergencies promptly. (Quản lý khách hàng của chúng tôi luôn nỗ lực vượt mức mong đợi để giải quyết nhanh chóng các sự cố khẩn cấp của đối tác.)", "business-idioms"),
    ("cut corners", "/kʌt ˈkɔːnəz/", "làm ăn đốt cháy giai đoạn, bớt xén gây giảm chất lượng (thành ngữ)", "If we cut corners on safety inspections, we risk a catastrophic product failure later. (Nếu chúng ta làm ẩu đốt cháy giai đoạn ở khâu kiểm tra an toàn, chúng ta sẽ đối mặt với nguy cơ hỏng hóc sản phẩm thảm khốc về sau.)", "business-idioms"),
    ("back to the drawing board", "/bæk tuː ðə ˈdrɔːɪŋ bɔːd/", "bắt đầu làm lại từ đầu vì kế hoạch trước thất bại (thành ngữ)", "The client rejected our initial concept, so it's back to the drawing board for the design team. (Khách hàng đã từ chối ý tưởng ban đầu của chúng ta, vì vậy nhóm thiết kế đành phải quay lại làm từ đầu.)", "business-idioms"),
    ("get the ball rolling", "/ɡet ðə bɔːl ˈrəʊlɪŋ/", "khởi động một dự án, hoạt động hoặc cuộc thảo luận (thành ngữ)", "Let's get the ball rolling by reviewing the third-quarter sales figures. (Hãy bắt đầu khởi động cuộc họp bằng việc điểm lại các số liệu bán hàng quý ba.)", "business-idioms"),
    ("call it a day", "/kɔːl ɪt ə deɪ/", "nghỉ tay, kết thúc công việc trong ngày (thành ngữ)", "We've been debugging this server for ten hours straight—let's call it a day and resume tomorrow. (Chúng ta đã gỡ lỗi máy chủ này suốt mười tiếng liên tục rồi—hãy nghỉ tay kết thúc ngày làm việc và mai làm tiếp nhé.)", "business-idioms"),
    ("on the same page", "/ɒn ðə seɪm peɪdʒ/", "đồng quan điểm, thống nhất cách hiểu với nhau (thành ngữ)", "Before we sign the partnership deal, let's make sure both legal teams are on the same page. (Trước khi ký thỏa thuận hợp tác, hãy đảm bảo rằng đội ngũ pháp lý hai bên đã hoàn toàn thống nhất quan điểm với nhau.)", "business-idioms"),
    ("keep someone in the loop", "/kiːp ˈsʌmwʌn ɪn ðə luːp/", "giữ cho ai đó luôn được cập nhật thông tin nội bộ (thành ngữ)", "Please copy me on those emails so you can keep me in the loop regarding the merger. (Vui lòng gửi bản sao các email đó cho tôi để tôi luôn được cập nhật thông tin về thương vụ sáp nhập.)", "business-idioms"),
    ("touch base", "/tʌtʃ beɪs/", "liên hệ trao đổi nhanh để cập nhật tình hình (thành ngữ)", "I'll touch base with the regional sales director on Monday to confirm the launch date. (Tôi sẽ liên hệ trao đổi nhanh với giám đốc bán hàng khu vực vào thứ Hai để xác nhận ngày ra mắt.)", "business-idioms"),
    ("by the book", "/baɪ ðə bʊk/", "làm đúng theo quy trình, nguyên tắc nghiêm ngặt (thành ngữ)", "Our compliance department insists on handling every financial audit strictly by the book. (Bộ phận tuân thủ của chúng tôi kiên quyết xử lý mọi cuộc kiểm toán tài chính đúng theo quy định nghiêm ngặt.)", "business-idioms"),
    ("bite off more than one can chew", "/baɪt ɒf mɔː ðæn wʌn kæn tʃuː/", "ôm đồm quá nhiều việc vượt quá khả năng (thành ngữ)", "Accepting three major client projects simultaneously made him realize he had bitten off more than he could chew. (Việc nhận làm ba dự án khách hàng lớn cùng lúc khiến anh ấy nhận ra mình đã ôm đồm quá sức.)", "business-idioms"),
    ("learn the ropes", "/lɜːn ðə rəʊps/", "học việc, nắm bắt các quy trình cơ bản của công việc mới (thành ngữ)", "It usually takes new hires about a month to learn the ropes at our agency. (Nhân viên mới thường mất khoảng một tháng để quen việc và nắm bắt quy trình tại công ty chúng tôi.)", "business-idioms"),
    ("burn bridges", "/bɜːn ˈbrɪdʒɪz/", "cắt đứt quan hệ không còn đường lui (thành ngữ)", "Even when leaving a stressful job, stay professional and never burn bridges with former colleagues. (Ngay cả khi rời bỏ một công việc áp lực, hãy luôn giữ sự chuyên nghiệp và đừng bao giờ cắt đứt quan hệ với đồng nghiệp cũ.)", "business-idioms"),
    ("put all one's eggs in one basket", "/pʊt ɔːl wʌnz eɡz ɪn wʌn ˈbɑːskɪt/", "bỏ hết trứng vào một giỏ, dồn hết nguồn lực vào một nơi rủi ro (thành ngữ)", "Smart investors diversify their assets instead of putting all their eggs in one basket. (Các nhà đầu tư thông minh luôn đa dạng hóa tài sản thay vì bỏ hết trứng vào một giỏ.)", "business-idioms"),
    ("ballpark figure", "/ˈbɔːlpɑːk ˈfɪɡə(r)/", "con số ước tính phỏng chừng (thành ngữ)", "I don't need an exact quote right now—just give me a ballpark figure for the renovation budget. (Tôi chưa cần báo giá chính xác ngay lúc này—chỉ cần cho tôi một con số ước chừng cho ngân sách cải tạo thôi.)", "business-idioms"),
    ("red tape", "/red teɪp/", "thủ tục hành chính rườm rà, quan liêu (thành ngữ)", "Excessive bureaucratic red tape delayed the construction permit for over six months. (Thủ tục hành chính rườm rà quá mức đã làm trì hoãn giấy phép xây dựng suốt hơn sáu tháng.)", "business-idioms"),
    ("elephant in the room", "/ˈelɪfənt ɪn ðə ruːm/", "vấn đề lớn hiển nhiên nhưng ai cũng né tránh nhắc tới (thành ngữ)", "The impending budget cuts were the elephant in the room during the entire staff meeting. (Đợt cắt giảm ngân sách sắp tới là vấn đề nhạy cảm hiển nhiên mà ai cũng né tránh trong suốt buổi họp toàn thể nhân viên.)", "business-idioms"),
    ("play it by ear", "/pleɪ ɪt baɪ ɪə(r)/", "tùy cơ ứng biến theo tình hình thực tế (thành ngữ)", "We don't know how long the client negotiation will take, so let's just play it by ear. (Chúng ta chưa biết cuộc đàm phán với khách hàng sẽ kéo dài bao lâu, nên cứ tùy cơ ứng biến vậy.)", "business-idioms"),
    ("up in the air", "/ʌp ɪn ði eə(r)/", "còn bỏ ngỏ, chưa được quyết định dứt khoát (thành ngữ)", "Our expansion plans for the Tokyo branch are still up in the air due to currency fluctuations. (Kế hoạch mở rộng chi nhánh Tokyo của chúng tôi vẫn còn đang bỏ ngỏ do biến động tỷ giá tiền tệ.)", "business-idioms"),
    ("the ball is in your court", "/ðə bɔːl ɪz ɪn jɔː kɔːt/", "quyền quyết định bước tiếp theo thuộc về bạn (thành ngữ)", "We've submitted our best final offer, so now the ball is in your court. (Chúng tôi đã gửi lời đề nghị cuối cùng tốt nhất của mình, giờ thì quyền quyết định thuộc về phía bạn.)", "business-idioms"),

    # Subtopic 3: Tiếng lóng hiện đại & Văn hóa mạng xã hội (20)
    ("spill the tea", "/spɪl ðə tiː/", "kể chuyện hậu trường nóng hổi / buôn chuyện drama (tiếng lóng)", "Come sit with us and spill the tea about what happened at the after-party! (Lại đây ngồi với tụi mình và kể hết chuyện hậu trường nóng hổi ở buổi tiệc đêm qua đi!)", "modern-slang"),
    ("low-key", "/ˌləʊ ˈkiː/", "kín đáo, âm thầm hoặc hơi hơi (tiếng lóng)", "I'm low-key excited about moving to a new city next month, even though I haven't told anyone. (Mình âm thầm hào hứng lắm về chuyện chuyển tới thành phố mới vào tháng sau, dù chưa kể với ai cả.)", "modern-slang"),
    ("high-key", "/ˌhaɪ ˈkiː/", "công khai, rõ rệt, cực kỳ (tiếng lóng)", "That indie film was high-key the best movie I've watched all year. (Bộ phim độc lập đó thực sự rõ rệt là bộ phim hay nhất mình từng xem trong cả năm nay.)", "modern-slang"),
    ("ghost someone", "/ɡəʊst ˈsʌmwʌn/", "cắt đứt liên lạc đột ngột không một lời giải thích (tiếng lóng)", "After three great interviews, the recruiter completely ghosted me for a month. (Sau ba vòng phỏng vấn rất suôn sẻ, nhà tuyển dụng bỗng dưng cắt đứt liên lạc hoàn toàn với tôi suốt một tháng.)", "modern-slang"),
    ("gaslight", "/ˈɡæslaɪt/", "thao túng tâm lý khiến đối phương tự nghi ngờ trí nhớ/nhận thức của mình (tiếng lóng)", "Toxic managers often try to gaslight employees into thinking systemic failures are their personal fault. (Những người quản lý độc hại thường tìm cách thao túng tâm lý nhân viên để họ tự nghĩ rằng lỗi hệ thống là do lỗi cá nhân của mình.)", "modern-slang"),
    ("clout chaser", "/klaʊt ˈtʃeɪsə(r)/", "kẻ bất chấp chiêu trò để câu fame, kiếm sự nổi tiếng trên mạng (tiếng lóng)", "People quickly realized he was just a clout chaser staging fake pranks for views. (Mọi người nhanh chóng nhận ra anh ta chỉ là kẻ hám danh dàn dựng các trò đùa giả tạo để câu lượt xem.)", "modern-slang"),
    ("main character energy", "/meɪn ˈkærəktə ˈenədʒi/", "thần thái tự tin làm chủ cuộc sống như nhân vật chính (tiếng lóng)", "Walking into the conference in that tailored blazer gave her total main character energy. (Bước vào hội nghị trong chiếc áo vest may đo chuẩn chỉnh giúp cô ấy toát lên thần thái rạng ngời như nhân vật chính.)", "modern-slang"),
    ("live rent-free in someone's head", "/lɪv rent friː ɪn ˈsʌmwʌnz hed/", "ám ảnh tâm trí ai đó không ngừng nghỉ (tiếng lóng)", "That catchy chorus has been living rent-free in my head all week. (Đoạn điệp khúc bắt tai đó cứ văng vẳng ám ảnh trong đầu tôi suốt cả tuần nay.)", "modern-slang"),
    ("throw shade", "/θrəʊ ʃeɪd/", "đá xéo, cà khịa bóng gió một cách tinh vi (tiếng lóng)", "Did you notice how the rival CEO threw subtle shade at their competitor's battery life during the keynote? (Bạn có để ý cách vị CEO đối thủ khéo léo đá xéo thời lượng pin của hãng cạnh tranh trong bài phát biểu chính không?)", "modern-slang"),
    ("flex on someone", "/fleks ɒn ˈsʌmwʌn/", "khoe mẽ tài sản hoặc thành tích trước mặt ai đó (tiếng lóng)", "He bought a limited-edition mechanical keyboard just to flex on his developer friends. (Anh ấy mua chiếc bàn phím cơ phiên bản giới hạn chỉ để khoe với hội bạn lập trình viên.)", "modern-slang"),
    ("vibe check", "/vaɪb tʃek/", "sự kiểm tra nhanh tâm trạng hoặc mức độ hợp rơ của một người/nhóm (tiếng lóng)", "His friendly sense of humor immediately passed the team's vibe check on his first day. (Khiếu hài hước thân thiện của anh ấy đã lập tức vượt qua bài kiểm tra độ hợp rơ của cả nhóm ngay trong ngày đầu đi làm.)", "modern-slang"),
    ("no cap", "/nəʊ kæp/", "nói thật trăm phần trăm, không hề nói điêu (tiếng lóng)", "That street stall serves the best Pho in town, no cap. (Quán vỉa hè đó bán phở ngon nhất thành phố đấy, nói thật không điêu chút nào.)", "modern-slang"),
    ("hit different", "/hɪt ˈdɪfrənt/", "mang lại cảm giác đặc biệt, cuốn hút khác hẳn bình thường (tiếng lóng)", "A hot cup of drip coffee on a rainy mountain morning really hits different. (Một tách cà phê phin nóng hổi vào buổi sáng mưa trên núi thực sự mang lại cảm giác tuyệt vời khác hẳn.)", "modern-slang"),
    ("touch grass", "/tʌtʃ ɡrɑːs/", "rời màn hình mạng xã hội để ra ngoài hòa nhập với đời thực đi (tiếng lóng)", "If you're getting angry over internet comment threads, it's time to log off and touch grass. (Nếu bạn đang nổi cáu vì mấy luồng bình luận trên mạng thì đã đến lúc đăng xuất và ra ngoài sống thực tế rồi đấy.)", "modern-slang"),
    ("fear of missing out", "/fɪə əv ˈmɪsɪŋ aʊt/", "hội chứng sợ bỏ lỡ cuộc vui hoặc cơ hội - FOMO (cụm từ lóng)", "Limited-time flash sales exploit consumers' fear of missing out to drive impulse purchases. (Các đợt giảm giá chớp nhoáng giới hạn thời gian đánh vào tâm lý sợ bỏ lỡ của người tiêu dùng để thúc đẩy mua sắm bốc đồng.)", "modern-slang"),
    ("gatekeep", "/ˈɡeɪtkiːp/", "giấu nhẹm thông tin hay địa điểm tốt không muốn chia sẻ cho nhiều người biết (tiếng lóng)", "Please don't gatekeep that quiet study cafe—share the address with us! (Đừng có giấu nhẹm quán cà phê học bài yên tĩnh đó làm của riêng nữa—chia sẻ địa chỉ cho tụi mình với!)", "modern-slang"),
    ("doomscrolling", "/ˈduːmskrəʊlɪŋ/", "thói quen lướt đọc tin tức tiêu cực trên điện thoại hàng giờ không dứt (tiếng lóng)", "Late-night doomscrolling before bed ruins your sleep quality and spikes anxiety. (Thói quen lướt đọc tin tức tiêu cực đêm khuya trước khi ngủ sẽ phá hỏng chất lượng giấc ngủ và làm tăng nỗi lo âu của bạn.)", "modern-slang"),
    ("read the room", "/riːd ðə ruːm/", "tinh ý nắm bắt bầu không khí và tâm trạng chung của mọi người xung quanh (thành ngữ hiện đại)", "He failed to read the room and started cracking jokes right after the layoff announcement. (Anh ta chẳng biết nhìn sắc mặt mọi người trong phòng gì cả mà lại đi pha trò ngay sau thông báo cắt giảm nhân sự.)", "modern-slang"),
    ("binge-watch", "/ˈbɪndʒ wɒtʃ/", "cày liên tục nhiều tập phim trong một lần xem (động từ thông dụng)", "We stayed up all Sunday to binge-watch the entire final season of the detective series. (Chúng tôi đã thức suốt ngày Chủ nhật để cày trọn mùa cuối cùng của bộ phim trinh thám.)", "modern-slang"),
    ("side hustle", "/ˈsaɪd ˌhʌsl/", "nghề tay trái kiếm thêm thu nhập ngoài công việc chính (cụm từ lóng)", "Her weekend photography side hustle eventually grew into a profitable full-time studio. (Nghề tay trái chụp ảnh cuối tuần của cô ấy cuối cùng đã phát triển thành một studio toàn thời gian có lợi nhuận cao.)", "modern-slang"),

    # Subtopic 4: Cụm từ phản xạ tự nhiên của người bản xứ (20)
    ("give someone the benefit of the doubt", "/ɡɪv ˈsʌmwʌn ðə ˈbenɪfɪt əv ðə daʊt/", "tạm tin tưởng lời giải thích của ai đó khi chưa có bằng chứng ngược lại (thành ngữ)", "Since he has always been punctual, let's give him the benefit of the doubt about the traffic jam. (Vì trước giờ anh ấy luôn đúng giờ nên chúng ta hãy tạm tin tưởng lời giải thích của anh ấy về vụ kẹt xe.)", "native-reflex"),
    ("take it with a grain of salt", "/teɪk ɪt wɪð ə ɡreɪn əv sɔːlt/", "nghe có chọn lọc, chỉ bán tín bán nghi chứ không tin tuyệt đối (thành ngữ)", "Online product reviews can be biased, so always take them with a grain of salt. (Các đánh giá sản phẩm trên mạng có thể mang tính thiên vị, vì vậy hãy luôn đón nhận chúng một cách có chọn lọc.)", "native-reflex"),
    ("wrap one's head around", "/ræp wʌnz hed əˈraʊnd/", "hiểu thấu đáo hoặc chấp nhận một vấn đề phức tạp, khó tin (thành ngữ)", "It took me a while to wrap my head around how quantum entanglement actually works. (Tôi đã mất một khoảng thời gian mới có thể hiểu thấu được cách hiện tượng vướng víu lượng tử thực sự vận hành.)", "native-reflex"),
    ("cut someone some slack", "/kʌt ˈsʌmwʌn sʌm slæk/", "nương tay, thông cảm đừng quá khắt khe với ai đó (thành ngữ)", "Cut her some slack—it's only her second day managing the customer service desk. (Hãy thông cảm nương tay cho cô ấy chút đi—hôm nay mới là ngày thứ hai cô ấy quản lý quầy dịch vụ khách hàng thôi.)", "native-reflex"),
    ("rule of thumb", "/ruːl əv θʌm/", "quy tắc kinh nghiệm thực tế dễ nhớ và dễ áp dụng (thành ngữ)", "As a general rule of thumb, you should save at least six months of living expenses for emergencies. (Theo quy tắc kinh nghiệm chung, bạn nên tiết kiệm ít nhất sáu tháng chi phí sinh hoạt cho các trường hợp khẩn cấp.)", "native-reflex"),
    ("second wind", "/ˈsekənd wɪnd/", "luồng sinh lực mới giúp tỉnh táo trở lại sau cơn mệt mỏi (thành ngữ)", "Around midnight I got a second wind and finished writing the entire research chapter. (Khoảng nửa đêm tôi bỗng lấy lại được luồng sinh lực mới và viết xong toàn bộ chương nghiên cứu.)", "native-reflex"),
    ("silver lining", "/ˌsɪlvə ˈlaɪnɪŋ/", "tia hy vọng hoặc mặt tích cực ẩn sau một nghịch cảnh (thành ngữ)", "Every cloud has a silver lining—losing that client freed up time to build our own product. (Trong cái khó luôn ló cái may—việc mất khách hàng đó lại giúp chúng tôi có thời gian rảnh để tự xây dựng sản phẩm riêng.)", "native-reflex"),
    ("rain check", "/reɪn tʃek/", "lời hẹn khất sang một dịp khác (thành ngữ)", "I have to finish an urgent report tonight, but can I take a rain check on dinner? (Tối nay tôi phải hoàn thành một báo cáo khẩn, nhưng tôi xin khất bữa tối sang dịp khác được không?)", "native-reflex"),
    ("sleep on it", "/sliːp ɒn ɪt/", "suy nghĩ kỹ thêm qua một đêm trước khi đưa ra quyết định lớn (thành ngữ)", "You don't have to accept the job offer today; go home and sleep on it first. (Bạn không cần phải nhận lời mời làm việc ngay hôm nay đâu; cứ về nhà suy nghĩ kỹ qua đêm nay trước đã.)", "native-reflex"),
    ("call the shots", "/kɔːl ðə ʃɒts/", "nắm quyền chỉ huy, ra quyết định tối cao (thành ngữ)", "In a family-owned conglomerate, the founder usually continues to call the shots behind the scenes. (Trong một tập đoàn gia đình, người sáng lập thường tiếp tục nắm quyền quyết định tối cao ở phía sau hậu trường.)", "native-reflex"),
    ("give someone the cold shoulder", "/ɡɪv ˈsʌmwʌn ðə kəʊld ˈʃəʊldə(r)/", "tỏ thái độ lạnh nhạt, thờ ơ phớt lờ ai đó (thành ngữ)", "Ever since our disagreement at the meeting, she has been giving me the cold shoulder. (Kể từ sau cuộc bất đồng của chúng tôi tại buổi họp, cô ấy cứ tỏ thái độ lạnh nhạt phớt lờ tôi.)", "native-reflex"),
    ("go cold turkey", "/ɡəʊ kəʊld ˈtɜːki/", "cai đứt điểm một thói quen xấu ngay lập tức (thành ngữ)", "Instead of cutting back gradually, he decided to quit smoking by going cold turkey. (Thay vì giảm dần từng chút một, anh ấy đã quyết định cai thuốc lá đứt điểm ngay lập tức.)", "native-reflex"),
    ("off the top of one's head", "/ɒf ðə tɒp əv wʌnz hed/", "nói ngay theo trí nhớ tức thời mà không cần tra cứu tài liệu (thành ngữ)", "Off the top of my head, I'd say our active user base grew by roughly eighteen percent last month. (Nếu nhẩm nhanh trong đầu không cần tra số liệu thì tôi ước tính lượng người dùng hoạt động của chúng ta đã tăng khoảng 18% trong tháng trước.)", "native-reflex"),
    ("see eye to eye", "/siː aɪ tuː aɪ/", "hoàn toàn đồng thuận, có cùng góc nhìn với nhau (thành ngữ)", "Although the co-founders don't always see eye to eye on marketing, they share the same core vision. (Mặc dù các nhà đồng sáng lập không phải lúc nào cũng đồng thuận hoàn toàn về mảng tiếp thị, họ vẫn chia sẻ chung tầm nhìn cốt lõi.)", "native-reflex"),
    ("weather the storm", "/ˈweðə ðə stɔːm/", "kiên cường trụ vững vượt qua giai đoạn khủng hoảng sóng gió (thành ngữ)", "Strong cash reserves helped the local bakery weather the storm during the economic downturn. (Nguồn dự trữ tiền mặt vững mạnh đã giúp tiệm bánh địa phương kiên cường vượt qua sóng gió trong đợt suy thoái kinh tế.)", "native-reflex"),
    ("steal someone's thunder", "/stiːl ˈsʌmwʌnz ˈθʌndə(r)/", "chiếm mất sự chú ý, hào quang hoặc công trạng của người khác (thành ngữ)", "He stole my thunder by announcing our team's breakthrough to the director before I arrived. (Anh ta đã cướp mất công trạng của tôi bằng cách thông báo bước đột phá của nhóm cho giám đốc trước khi tôi kịp đến.)", "native-reflex"),
    ("better late than never", "/ˈbetə leɪt ðæn ˈnevə(r)/", "thà muộn còn hơn không (tục ngữ giao tiếp)", "The train arrived forty minutes behind schedule, but hey, better late than never! (Chuyến tàu đến trễ bốn mươi phút so với lịch trình, nhưng thôi, thà muộn còn hơn không!)", "native-reflex"),
    ("actions speak louder than words", "/ˈækʃnz spiːk ˈlaʊdə ðæn wɜːdz/", "hành động thực tế có giá trị hơn lời nói suông (tục ngữ giao tiếp)", "Stop promising to improve customer support—actions speak louder than words. (Đừng chỉ hứa hẹn suông về việc cải thiện dịch vụ hỗ trợ khách hàng nữa—hành động thực tế luôn giá trị hơn lời nói.)", "native-reflex"),
    ("cross that bridge when one comes to it", "/krɒs ðæt brɪdʒ wen wʌn kʌmz tuː ɪt/", "nước đến chân mới nhảy, chuyện tới đâu giải quyết tới đó đừng lo xa (thành ngữ)", "We don't know if the server will hit capacity next year, so let's cross that bridge when we come to it. (Chúng ta chưa biết liệu năm sau máy chủ có chạm ngưỡng quá tải hay không, nên đến lúc đó hãy tính tiếp.)", "native-reflex"),
    ("get something off one's chest", "/ɡet ˈsʌmθɪŋ ɒf wʌnz tʃest/", "giãi bày hết tâm sự chất chứa trong lòng cho nhẹ nhõm (thành ngữ)", "I needed to talk to you and get this worry off my chest before the trip. (Tôi cần nói chuyện với bạn để giãi bày hết nỗi lo lắng chất chứa trong lòng này trước chuyến đi.)", "native-reflex"),
]


# ==============================================================================
# DECK 9: JLPT N5 Foundation (120 cards)
# ==============================================================================
deck_09_raw = [
    # Subtopic 1: Con người, Gia đình & Trường học (30)
    ("学生", "がくせい", "Học sinh, sinh viên [Hán Việt: HỌC SINH]", "私は日本語の学生です。 (Tôi là sinh viên ngành tiếng Nhật.)", "school"),
    ("先生", "せんせい", "Thầy cô giáo, bác sĩ [Hán Việt: TIÊN SINH]", "田中先生はとても親切な先生です。 (Thầy Tanaka là một giáo viên rất thân thiện.)", "school"),
    ("会社員", "かいしゃいん", "Nhân viên công ty [Hán Việt: HỘI XÃ VIÊN]", "兄は東京のIT会社員です。 (Anh trai tôi là nhân viên một công ty IT ở Tokyo.)", "people"),
    ("医者", "いしゃ", "Bác sĩ [Hán Việt: Y GIẢ]", "将来、小児科の医者になりたいです。 (Trong tương lai tôi muốn trở thành bác sĩ nhi khoa.)", "people"),
    ("家族", "かぞく", "Gia đình [Hán Việt: GIA TỘC]", "私の家族は四人です。 (Gia đình tôi có bốn người.)", "family"),
    ("両親", "りょうしん", "Bố mẹ, song thân [Hán Việt: LƯỠNG THÂN]", "週末は両親と一緒に食事をします。 (Cuối tuần tôi dùng bữa cùng với bố mẹ.)", "family"),
    ("父", "ちち", "Bố (của mình) [Hán Việt: PHỤ]", "父は毎朝六時に起きて新聞を読みます。 (Bố tôi thức dậy lúc sáu giờ mỗi sáng và đọc báo.)", "family"),
    ("母", "はは", "Mẹ (của mình) [Hán Việt: MẪU]", "母が作った料理が一番好きです。 (Tôi thích nhất là những món ăn do mẹ tôi nấu.)", "family"),
    ("兄", "あに", "Anh trai (của mình) [Hán Việt: HUYNH]", "兄は大学で経済を勉強しています。 (Anh trai tôi đang học ngành kinh tế tại trường đại học.)", "family"),
    ("姉", "あね", "Chị gái (của mình) [Hán Việt: TỶ]", "姉は銀行で働いています。 (Chị gái tôi đang làm việc tại ngân hàng.)", "family"),
    ("弟", "おとうと", "Em trai [Hán Việt: ĐỆ]", "弟はサッカーがとても上手です。 (Em trai tôi chơi bóng đá rất giỏi.)", "family"),
    ("妹", "いもうと", "Em gái [Hán Việt: MUỘI]", "妹は今年高校生になりました。 (Em gái tôi năm nay đã trở thành học sinh cấp ba.)", "family"),
    ("友達", "ともだち", "Bạn bè [Hán Việt: HỮU ĐẠT]", "日曜日に友達と映画を見に行きます。 (Chủ nhật tôi sẽ đi xem phim cùng với bạn bè.)", "people"),
    ("大人", "おとな", "Người lớn, người trưởng thành [Hán Việt: ĐẠI NHÂN]", "大人の入場料は千円です。 (Giá vé vào cửa dành cho người lớn là một nghìn yên.)", "people"),
    ("子供", "こども", "Trẻ em, con cái [Hán Việt: TỬ CUNG]", "公園で子供たちが元気に遊んでいます。 (Lũ trẻ đang vui chơi khỏe khoắn ở trong công viên.)", "people"),
    ("男の子", "おとこのこ", "Bé trai, cậu bé [Hán Việt: NAM TỬ]", "あそこにいる男の子は私の甥です。 (Cậu bé đang đứng ở đằng kia là cháu trai của tôi.)", "people"),
    ("女の子", "おんなのこ", "Bé gái, cô bé [Hán Việt: NỮ TỬ]", "赤い帽子をかぶっている女の子は誰ですか。 (Cô bé đang đội chiếc mũ màu đỏ là ai vậy?)", "people"),
    ("留学生", "りゅうがくせい", "Du học sinh [Hán Việt: LƯU HỌC SINH]", "この大学にはベトナム人の留学生が多いです。 (Trường đại học này có nhiều du học sinh người Việt Nam.)", "school"),
    ("学校", "がっこう", "Trường học [Hán Việt: HỌC HIỆU]", "毎日バスで学校へ行きます。 (Mỗi ngày tôi đều đi đến trường bằng xe buýt.)", "school"),
    ("大学", "だいがく", "Trường đại học [Hán Việt: ĐẠI HỌC]", "日本の大学でコンピュータを学びたいです。 (Tôi muốn học về máy tính tại một trường đại học của Nhật Bản.)", "school"),
    ("教室", "きょうしつ", "Phòng học, lớp học [Hán Việt: GIÁO THẤT]", "教室の中に学生が二十人います。 (Trong phòng học có hai mươi học sinh.)", "school"),
    ("図書館", "としょかん", "Thư viện [Hán Việt: ĐỒ THƯ QUÁN]", "図書館で日本語の本を借りました。 (Tôi đã mượn sách tiếng Nhật ở thư viện.)", "school"),
    ("授業", "じゅぎょう", "Giờ học, tiết học [Hán Việt: THỤ NGHIỆP]", "午後の授業は一時半から始まります。 (Giờ học buổi chiều bắt đầu từ lúc một giờ rưỡi.)", "school"),
    ("宿題", "しゅくだい", "Bài tập về nhà [Hán Việt: TÚC ĐỀ]", "寝る前に今日の宿題を全部やりました。 (Tôi đã làm xong toàn bộ bài tập về nhà của ngày hôm nay trước khi đi ngủ.)", "school"),
    ("試験", "しけん", "Kỳ thi, bài kiểm tra [Hán Việt: THÍ NGHIỆM]", "来週、日本語能力試験があります。 (Tuần sau sẽ có kỳ thi năng lực tiếng Nhật.)", "school"),
    ("質問", "しつもん", "Câu hỏi, sự thắc mắc [Hán Việt: CHẤT VẤN]", "何か質問があれば、いつでも聞いてください。 (Nếu có bất kỳ câu hỏi nào, xin hãy hỏi bất cứ lúc nào.)", "school"),
    ("辞書", "じしょ", "Từ điển [Hán Việt: TỪ THƯ]", "わからない言葉は電子辞書で調べます。 (Những từ không hiểu tôi đều tra bằng từ điển điện tử.)", "school"),
    ("鉛筆", "えんぴつ", "Bút chì [Hán Việt: DUYÊN BÚT]", "解答用紙には鉛筆で書いてください。 (Vui lòng viết bằng bút chì vào tờ phiếu trả lời.)", "school"),
    ("万年筆", "まんねんひつ", "Bút máy [Hán Việt: VẠN NIÊN BÚT]", "誕生日に父から黒い万年筆をもらいました。 (Tôi đã được bố tặng một cây bút máy màu đen vào ngày sinh nhật.)", "school"),
    ("雑誌", "ざっし", "Tạp chí [Hán Việt: TẠP CHÍ]", "本屋でファッションの雑誌を買いました。 (Tôi đã mua một cuốn tạp chí thời trang ở hiệu sách.)", "school"),

    # Subtopic 2: Động từ sinh hoạt hàng ngày cốt lõi (30)
    ("食べる", "たべる", "Ăn [Hán Việt: THỰC - Động từ nhóm 2]", "毎朝パンと卵を食べます。 (Mỗi buổi sáng tôi đều ăn bánh mì và trứng.)", "verbs"),
    ("飲む", "のむ", "Uống [Hán Việt: ẨM - Động từ nhóm 1]", "仕事の前にコーヒーを一杯飲みます。 (Tôi uống một tách cà phê trước giờ làm việc.)", "verbs"),
    ("見る", "みる", "Nhìn, xem, ngắm [Hán Việt: KIẾN - Động từ nhóm 2]", "夜、家族と一緒にテレビを見ます。 (Buổi tối tôi xem tivi cùng với gia đình.)", "verbs"),
    ("聞く", "きく", "Nghe, hỏi [Hán Việt: VĂN - Động từ nhóm 1]", "電車の中でよく音楽を聞きます。 (Tôi thường nghe nhạc khi ở trên tàu điện.)", "verbs"),
    ("読む", "よむ", "Đọc [Hán Việt: ĐỘC - Động từ nhóm 1]", "寝る前に小説を少し読みます。 (Tôi đọc một chút tiểu thuyết trước khi đi ngủ.)", "verbs"),
    ("書く", "かく", "Viết, vẽ [Hán Việt: THƯ - Động từ nhóm 1]", "ノートに新しい漢字をきれいに書きます。 (Tôi viết nắn nót những chữ Hán mới vào trong vở.)", "verbs"),
    ("話す", "はなす", "Nói chuyện, trò chuyện [Hán Việt: THOẠI - Động từ nhóm 1]", "毎日日本人の友達と日本語で話します。 (Mỗi ngày tôi đều trò chuyện bằng tiếng Nhật với người bạn Nhật Bản.)", "verbs"),
    ("買う", "かう", "Mua [Hán Việt: MÃI - Động từ nhóm 1]", "スーパーで新鮮な野菜と果物を買いました。 (Tôi đã mua rau củ và trái cây tươi ở siêu thị.)", "verbs"),
    ("売る", "うる", "Bán [Hán Việt: MẠI - Động từ nhóm 1]", "この店では全国の有名な切手を売っています。 (Cửa hàng này có bán các loại tem nổi tiếng trên toàn quốc.)", "verbs"),
    ("行く", "いく", "Đi [Hán Việt: HÀNH - Động từ nhóm 1]", "来月、京都へ旅行に行きます。 (Tháng sau tôi sẽ đi du lịch đến Kyoto.)", "verbs"),
    ("来る", "くる", "Đến [Hán Việt: LAI - Động từ nhóm 3]", "明日、友達が私の家へ来ます。 (Ngày mai bạn tôi sẽ đến chơi nhà tôi.)", "verbs"),
    ("帰る", "かえる", "Về nhà, trở về [Hán Việt: QUY - Động từ nhóm 1]", "仕事が終わったらすぐ家に帰ります。 (Sau khi tan làm tôi lập tức trở về nhà ngay.)", "verbs"),
    ("起きる", "おきる", "Thức dậy [Hán Việt: KHỞI - Động từ nhóm 2]", "休みの日でも朝七時に起きます。 (Kể cả vào ngày nghỉ tôi vẫn thức dậy lúc bảy giờ sáng.)", "verbs"),
    ("寝る", "ねる", "Ngủ, đi ngủ [Hán Việt: TẨM - Động từ nhóm 2]", "明日は早いので、十時に寝ます。 (Vì ngày mai phải dậy sớm nên tôi sẽ đi ngủ lúc mười giờ.)", "verbs"),
    ("働く", "はたらく", "Làm việc, lao động [Hán Việt: ĐỘNG - Động từ nhóm 1]", "月曜日から金曜日まで会社で働きます。 (Tôi làm việc ở công ty từ thứ Hai đến thứ Sáu.)", "verbs"),
    ("休む", "やすむ", "Nghỉ ngơi, xin nghỉ [Hán Việt: HƯU - Động từ nhóm 1]", "熱があるので、今日は学校を休みます。 (Vì bị sốt nên hôm nay tôi xin nghỉ học ở trường.)", "verbs"),
    ("勉強する", "べんきょうする", "Học tập [Hán Việt: MIỄN CƯỠNG - Động từ nhóm 3]", "毎日二時間ぐらい日本語を勉強します。 (Mỗi ngày tôi học tiếng Nhật khoảng hai tiếng đồng hồ.)", "verbs"),
    ("散歩する", "さんぽする", "Đi dạo bộ [Hán Việt: TẢN BỘ - Động từ nhóm 3]", "夕方、犬と一緒に公園を散歩します。 (Buổi chiều tối, tôi đi dạo trong công viên cùng với chú chó nhỏ.)", "verbs"),
    ("洗濯する", "せんたくする", "Giặt giũ quần áo [Hán Việt: TẨY TRẠC - Động từ nhóm 3]", "天気がいい日に服を洗濯します。 (Tôi giặt giũ quần áo vào những ngày thời tiết đẹp.)", "verbs"),
    ("掃除する", "そうじする", "Dọn dẹp, quét dọn [Hán Việt: TẢO TRỪ - Động từ nhóm 3]", "日曜日の朝、自分の部屋を掃除します。 (Sáng Chủ nhật tôi dọn dẹp căn phòng của mình.)", "verbs"),
    ("料理する", "りょうりする", "Nấu ăn, chế biến món ăn [Hán Việt: LIỆU LÝ - Động từ nhóm 3]", "週末は家でベトナム料理を料理します。 (Cuối tuần tôi nấu món ăn Việt Nam tại nhà.)", "verbs"),
    ("乗る", "のる", "Lên xe, đi phương tiện giao thông [Hán Việt: THỪA - Động từ nhóm 1]", "毎朝、東京駅から地下鉄に乗ります。 (Mỗi sáng tôi đều lên tàu điện ngầm từ ga Tokyo.)", "verbs"),
    ("降りる", "おりる", "Xuống xe [Hán Việt: GIÁNG - Động từ nhóm 2]", "次の駅で電車を降りてください。 (Xin hãy xuống tàu ở nhà ga tiếp theo.)", "verbs"),
    ("開ける", "あける", "Mở (cửa, cửa sổ, hộp) [Hán Việt: KHAI - Động từ nhóm 2]", "部屋が暑いので、窓を開けました。 (Vì căn phòng nóng bức nên tôi đã mở cửa sổ ra.)", "verbs"),
    ("待つ", "まつ", "Chờ đợi [Hán Việt: ĐÃI - Động từ nhóm 1]", "駅の改札口の前で友達を待っています。 (Tôi đang đợi bạn ở phía trước cổng soát vé nhà ga.)", "verbs"),
    ("持つ", "もつ", "Cầm, nắm, mang theo [Hán Việt: TRÌ - Động từ nhóm 1]", "雨が降りそうですから、傘を持って行きます。 (Vì trời có vẻ sắp mưa nên tôi mang theo ô đi.)", "verbs"),
    ("作る", "つくる", "Làm, chế tạo, nấu [Hán Việt: TÁC - Động từ nhóm 1]", "母は誕生日に美味しいケーキを作ってくれました。 (Mẹ đã làm cho tôi một chiếc bánh kem thật ngon vào ngày sinh nhật.)", "verbs"),
    ("使う", "つかう", "Sử dụng, dùng [Hán Việt: SỬ - Động từ nhóm 1]", "レポートを書くためにパソコンを使います。 (Tôi sử dụng máy tính cá nhân để viết báo cáo.)", "verbs"),
    ("教える", "おしえる", "Dạy học, chỉ bảo [Hán Việt: GIÁO - Động từ nhóm 2]", "子どもたちに英語の歌を教えています。 (Tôi đang dạy các bài hát tiếng Anh cho trẻ nhỏ.)", "verbs"),
    ("習う", "ならう", "Học (từ thầy cô, người hướng dẫn) [Hán Việt: TẬP - Động từ nhóm 1]", "週に一回、先生にピアノを習っています。 (Mỗi tuần một lần tôi học đàn piano từ cô giáo.)", "verbs"),

    # Subtopic 3: Tính từ đuôi い và đuôi な sơ cấp (30)
    ("大きい", "おおきい", "To, lớn [Hán Việt: ĐẠI - Tính từ đuôi い]", "駅の前に大きいデパートがあります。 (Ở phía trước nhà ga có một trung tâm thương mại lớn.)", "adjectives"),
    ("小さい", "ちいさい", "Nhỏ, bé [Hán Việt: TIỂU - Tính từ đuôi い]", "この辞書は小さくて持ち運びに便利です。 (Cuốn từ điển này nhỏ gọn nên rất tiện mang theo bên mình.)", "adjectives"),
    ("新しい", "あたらしい", "Mới [Hán Việt: TÂN - Tính từ đuôi い]", "先週、新しいスマートフォンを買いました。 (Tuần trước tôi đã mua một chiếc điện thoại thông minh mới.)", "adjectives"),
    ("古い", "ふるい", "Cũ, cổ kính [Hán Việt: CỔ - Tính từ đuôi い]", "京都には古いお寺や神社がたくさんあります。 (Ở Kyoto có rất nhiều ngôi chùa và đền thờ cổ kính.)", "adjectives"),
    ("高い", "たかい", "Cao, đắt đỏ [Hán Việt: CAO - Tính từ đuôi い]", "富士山は日本で一番高い山です。 (Núi Phú Sĩ là ngọn núi cao nhất tại Nhật Bản.)", "adjectives"),
    ("安い", "やすい", "Rẻ [Hán Việt: AN - Tính từ đuôi い]", "このスーパーは果物がとても安いです。 (Siêu thị này bán trái cây rất rẻ.)", "adjectives"),
    ("低い", "ひくい", "Thấp [Hán Việt: ĐÊ - Tính từ đuôi い]", "この部屋には低いテーブルが置いてあります。 (Trong căn phòng này có đặt một chiếc bàn thấp.)", "adjectives"),
    ("長い", "ながい", "Dài [Hán Việt: TRƯỜNG - Tính từ đuôi い]", "彼女は長い黒髪がとてもきれいです。 (Cô ấy có mái tóc đen dài rất đẹp.)", "adjectives"),
    ("短い", "みじかい", "Ngắn [Hán Việt: ĐOẢN - Tính từ đuôi い]", "冬は昼の時間が短くなります。 (Vào mùa đông, thời gian ban ngày trở nên ngắn lại.)", "adjectives"),
    ("広い", "ひろい", "Rộng rãi [Hán Việt: QUẢNG - Tính từ đuôi い]", "新しいアパートのリビングはとても広いです。 (Phòng khách của căn hộ mới rất rộng rãi.)", "adjectives"),
    ("狭い", "せまい", "Chật hẹp [Hán Việt: HIỆP - Tính từ đuôi い]", "この道は狭いので、車に気をつけてください。 (Con đường này hẹp nên xin hãy cẩn thận xe cộ.)", "adjectives"),
    ("明るい", "あかるい", "Sáng sủa, tươi sáng [Hán Việt: MINH - Tính từ đuôi い]", "南向きの部屋は昼間とても明るいです。 (Căn phòng hướng Nam vào ban ngày rất sáng sủa.)", "adjectives"),
    ("暗い", "くらい", "Tối tăm [Hán Việt: ÁM - Tính từ đuôi い]", "外が暗くなってきたので、電気をつけました。 (Vì bên ngoài trời đã tối dần nên tôi bật đèn lên.)", "adjectives"),
    ("暑い", "あつい", "Nóng bức (thời tiết) [Hán Việt: THỬ - Tính từ đuôi い]", "今年の夏は去年よりずっと暑いです。 (Mùa hè năm nay nóng bức hơn hẳn năm ngoái.)", "adjectives"),
    ("寒い", "さむい", "Lạnh giá (thời tiết) [Hán Việt: HÀN - Tính từ đuôi い]", "北海道の冬はとても寒くて雪が多いです。 (Mùa đông ở Hokkaido rất lạnh và có nhiều tuyết.)", "adjectives"),
    ("暖かい", "あたたかい", "Ấm áp [Hán Việt: NOÃN - Tính từ đuôi い]", "春になって、だんだん暖かくなりました。 (Sang xuân, thời tiết đã dần trở nên ấm áp hơn.)", "adjectives"),
    ("涼しい", "すずしい", "Mát mẻ [Hán Việt: LƯƠNG - Tính từ đuôi い]", "朝晩は涼しい風が吹いて気持ちがいいです。 (Sáng sớm và tối muộn có làn gió mát mẻ thổi qua rất dễ chịu.)", "adjectives"),
    ("忙しい", "いそがしい", "Bận rộn [Hán Việt: MANG - Tính từ đuôi い]", "月末は仕事が多くて毎日忙しいです。 (Cuối tháng nhiều việc nên ngày nào tôi cũng bận rộn.)", "adjectives"),
    ("楽しい", "たのしい", "Vui vẻ, thú vị [Hán Việt: LẠC - Tính từ đuôi い]", "友達との沖縄旅行はとても楽しかったです。 (Chuyến du lịch Okinawa cùng bạn bè đã diễn ra vô cùng vui vẻ.)", "adjectives"),
    ("面白い", "おもしろい", "Hay, thú vị, hấp dẫn [Hán Việt: DIỆN BẠCH - Tính từ đuôi い]", "昨日見た日本のアニメは本当に面白かったです。 (Bộ phim hoạt hình Nhật Bản xem hôm qua thực sự rất thú vị.)", "adjectives"),
    ("美味しい", "おいしい", "Ngon miệng [Hán Việt: MỸ VỊ - Tính từ đuôi い]", "この店のラーメンはスープが美味しいです。 (Món mì Ramen của quán này có phần nước dùng rất ngon.)", "adjectives"),
    ("難しい", "むずかしい", "Khó khăn [Hán Việt: NAN - Tính từ đuôi い]", "日本語の漢字は多いですが、難しくありません。 (Chữ Hán tiếng Nhật tuy nhiều nhưng không quá khó.)", "adjectives"),
    ("易しい", "やさしい", "Dễ dàng, dễ hiểu [Hán Việt: DỊ - Tính từ đuôi い]", "この本は易しい言葉で書かれています。 (Cuốn sách này được viết bằng những từ ngữ dễ hiểu.)", "adjectives"),
    ("静か", "しずか", "Yên tĩnh [Hán Việt: TĨNH - Tính từ đuôi な]", "私の住んでいる町は緑が多くて静かです。 (Khu phố nơi tôi đang sống có nhiều cây xanh và rất yên tĩnh.)", "adjectives"),
    ("賑やか", "にぎやか", "Nhộn nhịp, náo nhiệt [Hán Việt: CHẤN - Tính từ đuôi な]", "週末の新宿駅周辺はとても賑やかです。 (Khu vực quanh ga Shinjuku vào dịp cuối tuần rất nhộn nhịp.)", "adjectives"),
    ("有名", "ゆうめい", "Nổi tiếng [Hán Việt: HỮU DANH - Tính từ đuôi な]", "ダナンは美しい海で有名な都市です。 (Đà Nẵng là thành phố nổi tiếng với biển đẹp.)", "adjectives"),
    ("便利", "べんり", "Tiện lợi, thuận tiện [Hán Việt: TIỆN LỢI - Tính từ đuôi な]", "駅から近いので、このアパートはとても便利です。 (Vì gần nhà ga nên căn hộ này rất thuận tiện.)", "adjectives"),
    ("元気", "げんき", "Khỏe mạnh, tràn đầy năng lượng [Hán Việt: NGUYÊN KHÍ - Tính từ đuôi な]", "祖母は八十歳ですが、毎日とても元気です。 (Bà tôi đã tám mươi tuổi nhưng ngày nào cũng rất khỏe mạnh.)", "adjectives"),
    ("暇", "ひま", "Rảnh rỗi [Hán Việt: NHÀN - Tính từ đuôi な]", "日曜日の午後は暇ですから、遊びに来てください。 (Chiều Chủ nhật tôi rảnh rỗi nên bạn hãy ghé chơi nhé.)", "adjectives"),
    ("綺麗", "きれい", "Đẹp, sạch sẽ [Hán Việt: KỲ LỆ - Tính từ đuôi な]", "桜の花が咲いて、公園がとても綺麗です。 (Hoa anh đào nở rộ khiến công viên trở nên vô cùng đẹp đẽ.)", "adjectives"),

    # Subtopic 4: Thời gian, Địa điểm & Đếm số lượng (30)
    ("今日", "きょう", "Hôm nay [Hán Việt: KIM NHẬT]", "今日は朝からいい天気ですね。 (Hôm nay thời tiết đẹp ngay từ sáng nhỉ.)", "time"),
    ("明日", "あした", "Ngày mai [Hán Việt: MINH NHẬT]", "明日の午前十時に会議があります。 (Mười giờ sáng ngày mai sẽ có một cuộc họp.)", "time"),
    ("昨日", "きのう", "Hôm qua [Hán Việt: TẠC NHẬT]", "昨日は遅くまで残業しました。 (Hôm qua tôi đã làm thêm giờ đến tận khuya.)", "time"),
    ("毎日", "まいにち", "Mỗi ngày, hàng ngày [Hán Việt: MỖI NHẬT]", "健康のために毎日三十分ジョギングします。 (Vì sức khỏe nên mỗi ngày tôi đều chạy bộ ba mươi phút.)", "time"),
    ("今週", "こんしゅう", "Tuần này [Hán Việt: KIM CHU]", "今週の金曜日に会社の飲み会があります。 (Thứ Sáu tuần này có buổi liên hoan của công ty.)", "time"),
    ("来週", "らいしゅう", "Tuần sau [Hán Việt: LAI CHU]", "来週から新しい学期が始まります。 (Học kỳ mới sẽ bắt đầu từ tuần sau.)", "time"),
    ("先週", "せんしゅう", "Tuần trước [Hán Việt: TIÊN CHU]", "先週、家族と一緒に箱根へ行きました。 (Tuần trước tôi đã đi Hakone cùng với gia đình.)", "time"),
    ("今月", "こんげつ", "Tháng này [Hán Việt: KIM NGUYỆT]", "今月は出張が二回あります。 (Tháng này tôi có hai chuyến đi công tác.)", "time"),
    ("来月", "らいげつ", "Tháng sau [Hán Việt: LAI NGUYỆT]", "来月の初めに新しい家へ引っ越します。 (Đầu tháng sau tôi sẽ chuyển sang ngôi nhà mới.)", "time"),
    ("先月", "せんげつ", "Tháng trước [Hán Việt: TIÊN NGUYỆT]", "先月、日本へ来たばかりです。 (Tôi vừa mới đặt chân đến Nhật Bản vào tháng trước.)", "time"),
    ("今年", "ことし", "Năm nay [Hán Việt: KIM NIÊN]", "今年は絶対にN5に合格したいです。 (Năm nay tôi nhất định muốn thi đỗ chứng chỉ N5.)", "time"),
    ("来年", "らいねん", "Năm sau [Hán Việt: LAI NIÊN]", "来年、大学を卒業して就職します。 (Năm sau tôi sẽ tốt nghiệp đại học và đi làm.)", "time"),
    ("去年", "きょねん", "Năm ngoái [Hán Việt: KHỨ NIÊN]", "去年の冬は雪があまり降りませんでした。 (Mùa đông năm ngoái tuyết không rơi nhiều lắm.)", "time"),
    ("朝", "あさ", "Buổi sáng [Hán Việt: TRIỀU]", "朝ご飯をしっかり食べてから出かけます。 (Tôi ăn sáng đầy đủ rồi mới ra khỏi nhà.)", "time"),
    ("昼", "ひる", "Buổi trưa, ban ngày [Hán Việt: TRÚ]", "昼休みに同僚と近くの食堂へ行きます。 (Vào giờ nghỉ trưa tôi đi tới quán ăn gần đó cùng đồng nghiệp.)", "time"),
    ("晩", "ばん", "Buổi tối [Hán Việt: VÃN]", "晩ご飯のあとで果物を食べます。 (Sau bữa cơm tối tôi thường ăn trái cây.)", "time"),
    ("午前", "ごぜん", "Buổi sáng (trước 12 giờ trưa) [Hán Việt: NGỌ TIỀN]", "銀行の窓口は午前九時から開きます。 (Quầy giao dịch ngân hàng mở cửa từ chín giờ sáng.)", "time"),
    ("午後", "ごご", "Buổi chiều (sau 12 giờ trưa) [Hán Việt: NGỌ HẬU]", "午後は図書館でレポートを書きます。 (Buổi chiều tôi sẽ viết báo cáo ở thư viện.)", "time"),
    ("銀行", "ぎんこう", "Ngân hàng [Hán Việt: NGÂN HÀNG]", "銀行でお金を下ろしてから買い物に行きます。 (Tôi rút tiền ở ngân hàng rồi mới đi mua sắm.)", "places"),
    ("郵便局", "ゆうびんきょく", "Bưu điện [Hán Việt: BƯU TIỆN CỤC]", "郵便局へ行ってベトナムへ荷物を送りました。 (Tôi đã đi đến bưu điện để gửi kiện hàng về Việt Nam.)", "places"),
    ("病院", "びょういん", "Bệnh viện [Hán Việt: BỆNH VIỆN]", "風邪を引いたので、近くの病院へ行きました。 (Vì bị cảm lạnh nên tôi đã đi khám ở bệnh viện gần nhà.)", "places"),
    ("公園", "こうえん", "Công viên [Hán Việt: CÔNG VIÊN]", "休日は公園のベンチで本を読みます。 (Vào ngày nghỉ tôi thường ngồi đọc sách trên ghế dài ở công viên.)", "places"),
    ("喫茶店", "きっさてん", "Quán giải khát, quán cà phê truyền thống [Hán Việt: KHIẾT TRÀ ĐIẾM]", "駅前の喫茶店で友達とお茶を飲みました。 (Tôi đã uống trà cùng bạn tại quán cà phê trước nhà ga.)", "places"),
    ("部屋", "へや", "Căn phòng [Hán Việt: BỘ ỐC]", "私の部屋は二階の奥にあります。 (Căn phòng của tôi nằm ở phía bên trong tầng hai.)", "places"),
    ("台所", "だいどころ", "Nhà bếp [Hán Việt: ĐÀI SỞ]", "母は今、台所で晩ご飯を作っています。 (Mẹ tôi hiện đang nấu bữa tối ở trong bếp.)", "places"),
    ("階段", "かいだん", "Cầu thang bộ [Hán Việt: GIAI ĐOẠN]", "エレベーターが混んでいるので、階段で上がります。 (Vì thang máy đang đông người nên tôi đi bộ lên bằng cầu thang.)", "places"),
    ("玄関", "げんかん", "Sảnh hiên lối vào nhà (nơi cởi giày) [Hán Việt: HUYỀN QUAN]", "日本の家では玄関で靴を脱ぎます。 (Ở nhà của người Nhật, mọi người đều cởi giày tại sảnh hiên lối vào.)", "places"),
    ("半分", "はんぶん", "Một nửa, phân nửa [Hán Việt: BÁN PHẦN]", "大きなりんごを半分に切って分けました。 (Tôi đã bổ đôi quả táo lớn và chia thành hai phần.)", "numbers"),
    ("一人", "ひとり", "Một người, một mình [Hán Việt: NHẤT NHÂN]", "週末は一人で静かに映画を見るのが好きです。 (Cuối tuần tôi thích ngồi xem phim một mình trong không gian yên tĩnh.)", "numbers"),
    ("二人", "ふたり", "Hai người [Hán Việt: NHỊ NHÂN]", "姉と私の二人で母の誕生日プレゼントを選びました。 (Hai chị em tôi đã cùng nhau chọn quà sinh nhật cho mẹ.)", "numbers"),
]


# ==============================================================================
# DECK 10: JLPT N1 Advanced Press, Politics & Abstract Thought (100 cards)
# ==============================================================================
deck_10_raw = [
    # Subtopic 1: Thuật ngữ Báo chí, Chính trị & Pháp luật (25)
    ("弾劾", "だんがい", "Sự luận tội, đàn hặc quan chức cấp cao [Hán Việt: ĐÀN HẶC]", "野党は大統領に対する弾劾決議案を議会に提出した。 (Đảng đối lập đã đệ trình dự thảo nghị quyết luận tội Tổng thống lên Quốc hội.)", "politics"),
    ("批准", "ひじゅん", "Sự phê chuẩn hiệp ước quốc tế [Hán Việt: PHÊ CHUẨN]", "両国議会は自由貿易協定の早期批准を目指している。 (Quốc hội hai nước đang hướng tới việc sớm phê chuẩn hiệp định thương mại tự do.)", "politics"),
    ("罷免", "ひめん", "Sự bãi miễn, cách chức quan chức [Hán Việt: BÃI MIỄN]", "首相は不祥事を起こした閣僚をただちに罷免した。 (Thủ tướng đã lập tức bãi miễn vị bộ trưởng gây ra vụ bê bối.)", "politics"),
    ("解散", "かいさん", "Sự giải tán (Hạ viện, tổ chức) [Hán Việt: GIẢI TÁN]", "内閣総理大臣は衆議院の解散に踏み切った。 (Thủ tướng Nội các đã quyết định tiến hành giải tán Hạ viện.)", "politics"),
    ("公聴会", "こうちょうかい", "Phiên điều trần công khai tại nghị viện [Hán Việt: CÔNG THÍNH HỘI]", "都市再開発計画について住民を交えた公聴会が開かれた。 (Một phiên điều trần công khai có sự tham gia của người dân đã được tổ chức về kế hoạch tái thiết đô thị.)", "politics"),
    ("世論", "よろん", "Dư luận xã hội, công luận [Hán Việt: THẾ LUẬN]", "政府は世論の強い反発を受けて法案の修正を余儀なくされた。 (Chính phủ đã buộc phải sửa đổi dự luật trước sự phản đối mạnh mẽ của dư luận.)", "press"),
    ("主権", "しゅけん", "Chủ quyền quốc gia hoặc chủ quyền nhân dân [Hán Việt: CHỦ QUYỀN]", "領空侵犯は国家の主権に対する重大な侵害である。 (Xâm phạm không phận là sự xâm hại nghiêm trọng đối với chủ quyền quốc gia.)", "politics"),
    ("憲法", "けんぽう", "Hiến pháp [Hán Việt: HIẾN PHÁP]", "基本的人権の尊重は憲法の根幹をなす原則だ。 (Tôn trọng nhân quyền cơ bản là nguyên tắc cốt lõi tạo nên nền tảng của Hiến pháp.)", "law"),
    ("法案", "ほうあん", "Dự thảo luật, dự luật [Hán Việt: PHÁP ÁN]", "今国会で重要法案の審議が本格的に始まった。 (Việc thẩm tra các dự luật quan trọng đã chính thức bắt đầu tại kỳ họp Quốc hội lần này.)", "law"),
    ("可決", "かけつ", "Sự thông qua, biểu quyết tán thành dự luật [Hán Việt: KHẢ QUYẾT]", "来年度予算案は賛成多数で可決された。 (Dự thảo ngân sách năm tài khóa tới đã được thông qua với đa số phiếu tán thành.)", "politics"),
    ("否決", "ひけつ", "Sự bác bỏ, biểu quyết phủ quyết [Hán Việt: PHỦ QUYẾT]", "内閣不信任決議案は与党の反対により否決された。 (Dự thảo nghị quyết bất tín nhiệm Nội các đã bị bác bỏ do sự phản đối của đảng cầm quyền.)", "politics"),
    ("公布", "こうふ", "Sự công bố chính thức đạo luật mới [Hán Việt: CÔNG BỐ]", "改正された法律は官報をもって広く公布された。 (Đạo luật sửa đổi đã được công bố rộng rãi thông qua công báo.)", "law"),
    ("施行", "しこう", "Sự thi hành, có hiệu lực thực thi của luật pháp [Hán Việt: THI HÀNH]", "新しい個人情報保護法は来月一日から施行される。 (Luật bảo vệ thông tin cá nhân mới sẽ chính thức có hiệu lực thi hành từ ngày mùng một tháng sau.)", "law"),
    ("訴訟", "そしょう", "Vụ kiện tụng, tố tụng pháp lý [Hán Việt: TỐ TỤNG]", "住民グループは工場の操業差し止めを求める訴訟を起こした。 (Nhóm cư dân đã đệ đơn khởi kiện yêu cầu đình chỉ hoạt động của nhà máy.)", "law"),
    ("判決", "はんけつ", "Phán quyết cuối cùng của tòa án [Hán Việt: PHÁN QUYẾT]", "最高裁判所は原告の訴えを棄却する判決を下した。 (Tòa án Tối cao đã đưa ra phán quyết bác bỏ đơn kháng cáo của nguyên đơn.)", "law"),
    ("控訴", "こうそ", "Sự kháng cáo lên tòa phúc thẩm [Hán Việt: KHỐNG TỐ]", "被告側は一審の有罪判決を不服として直ちに控訴した。 (Phía bị cáo không phục phán quyết có tội của tòa sơ thẩm nên đã lập tức kháng cáo.)", "law"),
    ("恩赦", "おんしゃ", "Sự ân xá đặc biệt của nhà nước [Hán Việt: ÂN XÁ]", "国家的な慶事に際して特別恩赦が実施された。 (Đợt ân xá đặc biệt đã được thực hiện nhân dịp đại lễ của quốc gia.)", "law"),
    ("亡命", "ぼうめい", "Sự tị nạn chính trị, lưu vong sang nước khác [Hán Việt: VONG MỆNH]", "反体制派の指導者は隣国への政治亡命を求めた。 (Nhà lãnh đạo phe đối lập đã xin tị nạn chính trị sang quốc gia láng giềng.)", "politics"),
    ("制裁", "せいさい", "Lệnh trừng phạt, chế tài kinh tế hoặc ngoại giao [Hán Việt: CHẾ TÀI]", "国際社会は違反国に対して厳しい経済制裁を科した。 (Cộng đồng quốc tế đã áp đặt các lệnh trừng phạt kinh tế khắc nghiệt đối với quốc gia vi phạm.)", "politics"),
    ("覇権", "はけん", "Quyền bá chủ, sự thống trị bá quyền [Hán Việt: BÁ QUYỀN]", "次世代半導体の覇権をめぐる国家間の競争が激化している。 (Cuộc cạnh tranh giữa các quốc gia nhằm giành quyền bá chủ về bán dẫn thế hệ mới đang ngày càng gay gắt.)", "politics"),
    ("癒着", "ゆちゃく", "Sự cấu kết, móc ngoặc lợi ích ngầm giữa quan chức và doanh nghiệp [Hán Việt: DŨ TRƯỚC]", "政界と建設業界の根深い癒着構造が明るみに出た。 (Cấu trúc cấu kết lợi ích ăn sâu bám rễ giữa giới chính trị và ngành xây dựng đã bị phơi bày ra ánh sáng.)", "press"),
    ("汚職", "おしょく", "Nạn tham nhũng, hối lộ chức quyền [Hán Việt: Ô CHỨC]", "大型公共事業をめぐる汚職事件で複数の高官が逮捕された。 (Nhiều quan chức cấp cao đã bị bắt giữ trong vụ án tham nhũng xoay quanh dự án công trình công cộng lớn.)", "press"),
    ("隠蔽", "いんぺい", "Sự che đậy, bưng bít chứng cứ hoặc sự thật [Hán Việt: ẨN TỆ]", "組織的なデータ改ざんと事実の隠蔽が厳しく追及された。 (Hành vi làm giả dữ liệu có tổ chức và bưng bít sự thật đã bị truy cứu gay gắt.)", "press"),
    ("糾弾", "きゅうだん", "Sự lên án kịch liệt, vạch trần sai phạm [Hán Việt: CỨU ĐÀN]", "人権団体は不当な労働環境を国際会議で強く糾弾した。 (Các tổ chức nhân quyền đã lên án mạnh mẽ môi trường lao động bất công tại hội nghị quốc tế.)", "press"),
    ("更迭", "こうてつ", "Sự thay thế, cách chức nhân sự cấp cao [Hán Việt: CANH ĐIỆT]", "失言を繰り返した大臣が事実上の更迭となった。 (Vị bộ trưởng liên tục vạ miệng đã thực chất bị thay thế chức vụ.)", "politics"),

    # Subtopic 2: Động từ & Danh từ trừu tượng cấp độ N1 (25)
    ("醸成", "じょうせい", "Sự gây dựng, nuôi dưỡng dần bầu không khí hoặc sự đồng thuận [Hán Việt: NHƯỠNG THÀNH]", "地域全体で防災意識を醸成する取り組みが進められている。 (Các hoạt động nhằm nuôi dưỡng ý thức phòng chống thiên tai trong toàn cộng đồng đang được thúc đẩy.)", "abstract"),
    ("帰結", "きけつ", "Kết cục tất yếu, hệ quả suy luận logic [Hán Việt: QUY KẾT]", "今回の市場崩壊は過剰な投機の当然の帰結と言える。 (Sự sụp đổ thị trường lần này có thể nói là kết cục tất yếu của nạn đầu cơ quá mức.)", "abstract"),
    ("乖離", "かいり", "Sự xa rời, chênh lệch lớn giữa lý thuyết và thực tế [Hán Việt: QUAI LY]", "政府の経済見通しと国民の生活実感には大きな乖離がある。 (Có một sự chênh lệch lớn giữa dự báo kinh tế của chính phủ và cảm nhận đời sống thực tế của người dân.)", "abstract"),
    ("形骸化", "けいがいか", "Sự hình thức hóa, chỉ còn cái vỏ mà mất đi ý nghĩa cốt lõi [Hán Việt: HÌNH HÀI HÓA]", "長年続いた安全点検のルールが形骸化していたことが判明した。 (Người ta phát hiện ra rằng các quy tắc kiểm tra an toàn duy trì nhiều năm qua đã bị hình thức hóa.)", "abstract"),
    ("空洞化", "くうどうか", "Sự rỗng ruột, suy giảm năng lực sản xuất trong nước [Hán Việt: KHÔNG ĐỘNG HÓA]", "工場の海外移転に伴い、国内産業の空洞化が深刻化している。 (Cùng với việc dịch chuyển nhà máy ra nước ngoài, tình trạng rỗng ruột của nền công nghiệp trong nước đang trở nên trầm trọng.)", "abstract"),
    ("払拭", "ふっしょく", "Sự xóa bỏ, gạt sạch mối nghi ngờ hoặc định kiến [Hán Việt: PHẤT THỨC]", "新経営陣は消費者の不信感を払拭するために透明性を高めた。 (Ban lãnh đạo mới đã nâng cao tính minh bạch nhằm xóa bỏ tâm lý mất lòng tin của người tiêu dùng.)", "abstract"),
    ("網羅", "もうら", "Sự bao quát, thu thập đầy đủ mọi khía cạnh không bỏ sót [Hán Việt: VÕNG LA]", "この事典は古今の重要な判例を網羅している。 (Bộ từ điển này bao quát đầy đủ các án lệ quan trọng từ xưa đến nay.)", "abstract"),
    ("凌駕", "りょうが", "Sự vượt trội, lấn lướt hoàn toàn đối thủ đi trước [Hán Việt: LĂNG GIÁ]", "新興企業の技術力が既存の業界大手を凌駕しつつある。 (Năng lực công nghệ của các doanh nghiệp mới nổi đang dần vượt mặt các ông lớn hiện có trong ngành.)", "abstract"),
    ("踏襲", "とうしゅう", "Sự kế thừa nguyên vẹn đường lối, phương châm của người tiền nhiệm [Hán Việt: ĐẠP TẬP]", "新社長は前任者の経営方針を基本的に踏襲すると表明した。 (Tân giám đốc tuyên bố về cơ bản sẽ kế thừa nguyên vẹn phương châm kinh doanh của người tiền nhiệm.)", "abstract"),
    ("逸脱", "いつだつ", "Sự đi chệch hướng, vượt quá khuôn khổ cho phép [Hán Việt: DẬT THOÁT]", "職務権限を逸脱した行為として厳しい処分が下された。 (Hình thức kỷ luật nghiêm khắc đã được đưa ra đối với hành vi vượt quá thẩm quyền chức vụ.)", "abstract"),
    ("蹂躙", "じゅうりん", "Sự chà đạp thô bạo (nhân quyền, chủ quyền) [Hán Việt: NHU LỊN]", "武力による他国の領土蹂躙は断じて容認できない。 (Hành vi dùng vũ lực chà đạp lãnh thổ nước khác là tuyệt đối không thể chấp nhận.)", "abstract"),
    ("瓦解", "がかい", "Sự sụp đổ hoàn toàn của một liên minh hoặc hệ thống [Hán Việt: NGÕA GIẢI]", "内部対立の激化により、連立政権はわずか半年で瓦解した。 (Do mâu thuẫn nội bộ gay gắt, chính quyền liên minh đã sụp đổ hoàn toàn chỉ sau nửa năm.)", "abstract"),
    ("淘汰", "とうた", "Sự đào thải, sàng lọc khắc nghiệt [Hán Việt: ĐÀO THẢI]", "デジタル化の波に乗り遅れた企業は市場から淘汰されるだろう。 (Những doanh nghiệp chậm chân trước làn sóng số hóa chắc chắn sẽ bị đào thải khỏi thị trường.)", "abstract"),
    ("触発", "しょくはつ", "Sự truyền cảm hứng, khơi gợi ý tưởng sáng tạo [Hán Việt: XÚC PHÁT]", "彼の斬新な論文に触発されて、新たな研究テーマに着手した。 (Được truyền cảm hứng từ bài luận văn độc đáo của anh ấy, tôi đã bắt tay vào một đề tài nghiên cứu mới.)", "abstract"),
    ("懐柔", "かいじゅう", "Sự mua chuộc, lôi kéo đối phương bằng sự mềm mỏng [Hán Việt: HOÀI NHU]", "経営陣は好条件を提示して反対派の懐柔を図った。 (Ban giám đốc đã đưa ra các điều kiện hậu hĩnh nhằm tìm cách lôi kéo phe phản đối.)", "abstract"),
    ("牽制", "けんせい", "Sự kiềm chế, dằn mặt nhằm kìm hãm hành động của đối phương [Hán Việt: KHIÊN CHẾ]", "両国は軍事演習を通じて互いの動きを激しく牽制し合った。 (Hai nước đã kiềm chế gay gắt động thái của nhau thông qua các cuộc tập trận quân sự.)", "abstract"),
    ("打開", "だかい", "Sự khai thông, tháo gỡ tình thế bế tắc [Hán Việt: ĐẢ KHAI]", "膠着した交渉の局面を打開するため、首脳会談が提案された。 (Để khai thông cục diện đàm phán đang bế tắc, một cuộc hội đàm thượng đỉnh đã được đề xuất.)", "abstract"),
    ("邁進", "まいしん", "Sự tiến bước dũng mãnh hướng tới mục tiêu [Hán Việt: MÃI TIẾN]", "我が社は脱炭素社会の実現に向けて全社一丸となって邁進します。 (Công ty chúng tôi sẽ đồng lòng tiến bước hướng tới việc hiện thực hóa một xã hội phi carbon.)", "abstract"),
    ("打破", "だは", "Sự đập tan, phá vỡ hủ tục hay hiện trạng trì trệ [Hán Việt: ĐẢ PHÁ]", "年功序列の古い慣習を打破し、実力主義の評価制度を導入した。 (Chúng tôi đã phá vỡ tập quán thâm niên cũ kỹ và áp dụng chế độ đánh giá trọng dụng thực lực.)", "abstract"),
    ("擁護", "ようご", "Sự bảo vệ, bênh vực quyền lợi hoặc hiến pháp [Hán Việt: ỦNG HỘ]", "弁護士は社会的弱者の権利を擁護するために奔走した。 (Vị luật sư đã bôn ba hoạt động hết mình để bảo vệ quyền lợi cho những người yếu thế trong xã hội.)", "abstract"),
    ("蔑視", "べっし", "Sự khinh miệt, coi thường [Hán Việt: MIỆT THỊ]", "いかなる理由があろうとも、他民族への蔑視は許されない。 (Dù với bất kỳ lý do gì đi nữa, sự khinh miệt đối với dân tộc khác đều không được phép.)", "abstract"),
    ("錯覚", "さっかく", "Ảo giác, sự ngộ nhận lầm tưởng [Hán Việt: THÁC GIÁC]", "肩書きが立派だと、自分の実力まで上がったような錯覚に陥りやすい。 (Khi có chức danh hào nhoáng, con người ta rất dễ rơi vào ảo giác rằng thực lực của bản thân cũng đã tăng lên.)", "abstract"),
    ("葛藤", "かっとう", "Sự giằng xé nội tâm hoặc xung đột giữa các luồng tư tưởng [Hán Việt: CÁT ĐẰNG]", "理想と現実の狭間で激しい心の葛藤を経験した。 (Tôi đã trải qua sự giằng xé nội tâm dữ dội giữa ranh giới của lý tưởng và thực tại.)", "abstract"),
    ("ジレンマ", "じれんま", "Tình thế tiến thoái lưỡng nan, khó xử đôi bề [Danh từ ngoại lai]", "経済成長と環境保護のジレンマに多くの途上国が直面している。 (Nhiều quốc gia đang phát triển đang phải đối mặt với bài toán tiến thoái lưỡng nan giữa tăng trưởng kinh tế và bảo vệ môi trường.)", "abstract"),
    ("パラダイム", "ぱらだいむ", "Hệ hình tư duy, khuôn mẫu nhận thức chủ đạo của một thời đại [Danh từ ngoại lai]", "生成AIの登場は知的労働のパラダイムを根底から変革した。 (Sự xuất hiện của AI tạo sinh đã làm thay đổi tận gốc rễ hệ hình tư duy về lao động trí óc.)", "abstract"),

    # Subtopic 3: Tính từ & Phó từ sắc thái học thuật cao (25)
    ("顕在的", "けんざいてき", "Mang tính hiện hữu, bộc lộ rõ rệt ra bên ngoài [Hán Việt: HIỂN TẠI ĐÍCH - Tính từ đuôi な]", "少子化による労働力不足がいよいよ顕在的な危機となって現れた。 (Tình trạng thiếu hụt lao động do tỷ lệ sinh giảm cuối cùng đã bộc lộ thành một cuộc khủng hoảng hiện hữu rõ rệt.)", "academic-modifiers"),
    ("潜在的", "せんざいてき", "Mang tính tiềm ẩn, tiềm tàng bên trong [Hán Việt: TIỀM TẠI ĐÍCH - Tính từ đuôi な]", "新興国市場の潜在的な需要を掘り起こす戦略が求められている。 (Cần có một chiến lược nhằm khai phá nhu cầu tiềm năng của thị trường các nước mới nổi.)", "academic-modifiers"),
    ("普遍的", "ふへんてき", "Mang tính phổ quát, đúng với mọi không gian và thời gian [Hán Việt: PHỔ BIẾN ĐÍCH - Tính từ đuôi な]", "自由と平等の理念は人類にとって普遍的な価値を持つ。 (Lý tưởng về tự do và bình đẳng mang giá trị phổ quát đối với toàn nhân loại.)", "academic-modifiers"),
    ("排他的", "はいたてき", "Mang tính bài ngoại, độc quyền loại trừ người ngoài [Hán Việt: BÀI THA ĐÍCH - Tính từ đuôi な]", "排他的な商慣行が外国企業の参入障壁となっている。 (Tập quán thương mại mang tính khép kín bài ngoại đang trở thành rào cản gia nhập đối với các doanh nghiệp nước ngoài.)", "academic-modifiers"),
    ("恣意的", "しいてき", "Mang tính tùy tiện, áp đặt chủ quan duy ý chí [Hán Việt: TỨ Ý ĐÍCH - Tính từ đuôi な]", "統計データを恣意的に解釈して結論を誘導してはならない。 (Không được phép diễn giải dữ liệu thống kê một cách tùy tiện chủ quan để dẫn dắt kết luận.)", "academic-modifiers"),
    ("懐疑的", "かいぎてき", "Mang thái độ hoài nghi, ngờ vực tính xác thực [Hán Việt: HOÀI NGHI ĐÍCH - Tính từ đuôi な]", "その新薬の長期的な安全性について専門家は懐疑的な見方を示している。 (Các chuyên gia đang bày tỏ cái nhìn hoài nghi về độ an toàn dài hạn của loại thuốc mới đó.)", "academic-modifiers"),
    ("画一的", "かくいつてき", "Mang tính rập khuôn, đồng nhất cứng nhắc [Hán Việt: HOẠCH NHẤT ĐÍCH - Tính từ đuôi な]", "画一的な教育システムでは生徒一人ひとりの独創性を伸ばせない。 (Một hệ thống giáo dục rập khuôn cứng nhắc sẽ không thể phát huy tính sáng tạo riêng của từng học sinh.)", "academic-modifiers"),
    ("漸進的", "ぜんしんてき", "Mang tính tiệm tiến, cải cách từng bước vững chắc [Hán Việt: TIỆM TIẾN ĐÍCH - Tính từ đuôi な]", "急激な変化を避け、制度の漸進的な見直しを進める方針だ。 (Phương châm là tránh những thay đổi đột ngột mà tiến hành rà soát sửa đổi chế độ từng bước một.)", "academic-modifiers"),
    ("喫緊", "きっきん", "Cấp bách, khẩn thiết phải giải quyết ngay [Hán Việt: KHIẾT KHẨN - Tính từ đuôi な]", "老朽化したインフラの改修は自治体にとって喫緊の課題である。 (Việc cải tạo cơ sở hạ tầng xuống cấp là bài toán cấp bách đối với chính quyền địa phương.)", "academic-modifiers"),
    ("不可欠", "ふかけつ", "Thiết yếu, không thể thiếu được [Hán Việt: BẤT KHẢ KHUYẾT - Tính từ đuôi な]", "持続的な成長にはデジタル人材の育成が不可欠だ。 (Để tăng trưởng bền vững thì việc đào tạo nhân lực số là yếu tố không thể thiếu.)", "academic-modifiers"),
    ("稀有", "けう", "Hiếm có, vô cùng hy hữu trên đời [Hán Việt: HY HỮU - Tính từ đuôi な]", "彼は研究者としての洞察力と経営手腕を兼ね備えた稀有な存在だ。 (Ông ấy là một nhân vật hiếm có khi hội tụ cả nhãn quan sâu sắc của nhà nghiên cứu lẫn tài năng điều hành kinh doanh.)", "academic-modifiers"),
    ("秀逸", "しゅういつ", "Xuất sắc, kiệt xuất vượt trội hơn hẳn [Hán Việt: TÚ DẬT - Tính từ đuôi な]", "今回の広告キャンペーンはキャッチコピーの表現が実に秀逸だ。 (Chiến dịch quảng cáo lần này có cách diễn đạt câu khẩu hiệu thực sự xuất sắc.)", "academic-modifiers"),
    ("緻密", "ちみつ", "Tinh vi, chặt chẽ, tỉ mỉ từng chi tiết [Hán Việt: TRÍ MẬT - Tính từ đuôi な]", "緻密な市場調査に基づいた事業計画書が高く評価された。 (Bản kế hoạch kinh doanh dựa trên khảo sát thị trường tỉ mỉ chặt chẽ đã được đánh giá rất cao.)", "academic-modifiers"),
    ("奇抜", "きばつ", "Độc đáo, táo bạo khác thường gây ấn tượng mạnh [Hán Việt: KỲ BẠT - Tính từ đuôi な]", "奇抜なデザインの建築物が街の新しいランドマークになった。 (Công trình kiến trúc có thiết kế táo bạo độc đáo đã trở thành biểu tượng mới của thành phố.)", "academic-modifiers"),
    ("杜撰", "ずさん", "Cẩu thả, sơ sài, quản lý lỏng lẻo nhiều sai sót [Hán Việt: ĐỖ SOẠN - Tính từ đuôi な]", "杜撰な資金管理が原因でプロジェクトは頓挫してしまった。 (Do việc quản lý quỹ quá cẩu thả nên dự án đã bị đình trệ giữa chừng.)", "academic-modifiers"),
    ("稚拙", "ちせつ", "Non nớt, vụng về thiếu chiều sâu chuyên môn [Hán Việt: TRĨ CHUYẾT - Tính từ đuôi な]", "外交交渉における稚拙な対応が国際的な批判を招いた。 (Cách ứng phó non nớt vụng về trong đàm phán ngoại giao đã chuốc lấy sự chỉ trích của quốc tế.)", "academic-modifiers"),
    ("おびただしい", "おびただしい", "Vô số kể, nhiều đến mức kinh ngạc [Tính từ đuôi い]", "台風が通過した後、海岸にはおびただしい量の流木が漂着した。 (Sau khi cơn bão đi qua, một lượng gỗ trôi dạt nhiều vô kể đã tấp vào bờ biển.)", "academic-modifiers"),
    ("はなはだしい", "はなはだしい", "Quá mức, vô cùng nghiêm trọng, hết sức [Hán Việt: THẬM - Tính từ đuôi い]", "事実無根の噂を流すとは、迷惑もはなはだしい。 (Việc tung tin đồn thất thiệt vô căn cứ quả là gây phiền phức quá mức chịu đựng.)", "academic-modifiers"),
    ("めざましい", "めざましい", "Đáng kinh ngạc, rực rỡ vượt bậc (sự tiến bộ) [Hán Việt: MỤC GIÁC - Tính từ đuôi い]", "近年、東南アジア諸国の経済発展はめざましいものがある。 (Những năm gần đây, sự phát triển kinh tế của các quốc gia Đông Nam Á đạt mức rực rỡ đáng kinh ngạc.)", "academic-modifiers"),
    ("たやすい", "たやすい", "Dễ dàng, không mấy khó khăn [Hán Việt: DỊ - Tính từ đuôi い]", "百年の伝統を持つ組織の体質を変えるのはたやすいことではない。 (Thay đổi bản chất của một tổ chức có truyền thống trăm năm không phải là chuyện dễ dàng.)", "academic-modifiers"),
    ("あえて", "あえて", "Dám, chủ đích làm dù biết trước khó khăn hoặc ngược xu hướng [Hán Việt: CẢM - Phó từ]", "デジタル全盛の時代に、あえてアナログレコードの魅力を発信する。 (Giữa thời đại kỹ thuật số toàn thịnh, chúng tôi chủ đích truyền tải sức hấp dẫn của đĩa than analog.)", "academic-modifiers"),
    ("しいて", "しいて", "Cố ép, nếu buộc phải chỉ ra một điểm [Hán Việt: CƯỠNG - Phó từ]", "この企画に問題はないが、しいて言えば予算がやや高めだ。 (Bản kế hoạch này không có vấn đề gì, nhưng nếu buộc phải chỉ ra một điểm thì ngân sách hơi cao một chút.)", "academic-modifiers"),
    ("おのずと", "おのずと", "Tự khắc, tự nhiên sẽ dẫn tới kết quả đó [Hán Việt: TỰ - Phó từ]", "基礎を徹底的に磨けば、応用力はおのずと身につくものだ。 (Nếu mài giũa kiến thức nền tảng thật triệt để thì năng lực ứng dụng tự khắc sẽ hình thành.)", "academic-modifiers"),
    ("ことごとく", "ことごとく", "Tất thảy, hoàn toàn không chừa một ngoại lệ nào [Hán Việt: TẬN - Phó từ]", "新規事業の提案は役員会でことごとく却下されてしまった。 (Mọi đề xuất kinh doanh mới đều bị bác bỏ hoàn toàn tại cuộc họp hội đồng quản trị.)", "academic-modifiers"),
    ("すこぶる", "すこぶる", "Hết sức, vô cùng, cực kỳ (thường đi với đánh giá tốt) [Hán Việt: PHẢ - Phó từ]", "新製品の滑り出しはすこぶる順調で、増産が決まった。 (Sự khởi đầu của sản phẩm mới diễn ra vô cùng thuận lợi nên công ty đã quyết định tăng sản lượng.)", "academic-modifiers"),

    # Subtopic 4: Thành ngữ bốn chữ (Yojijukugo) & Quán dụng ngữ (25)
    ("試行錯誤", "しこうさくご", "Thử và sai nhiều lần để tìm ra phương pháp đúng [Hán Việt: THÍ HÀNH THÁC NGỘ]", "幾度もの試行錯誤を経て、ついに高効率な太陽電池の開発に成功した。 (Trải qua vô số lần thử và sai, cuối cùng nhóm đã thành công trong việc phát triển pin mặt trời hiệu suất cao.)", "idioms"),
    ("本末転倒", "ほんまつてんとう", "Đảo lộn gốc ngọn, vì chuyện phụ mà làm hỏng mục đích chính [Hán Việt: BỔN MẠT ĐẢO ĐIÊN]", "節約のために食事を抜いて病院代がかかっては本末転倒だ。 (Nhịn ăn để tiết kiệm tiền rồi lại tốn tiền viện phí thì đúng là đảo lộn gốc ngọn.)", "idioms"),
    ("切磋琢磨", "せっさたくま", "Cùng nhau rèn luyện, học hỏi và thi đua tiến bộ [Hán Việt: THIẾT THA TRÁC MA]", "良きライバルと切磋琢磨することで、互いに記録を伸ばすことができた。 (Nhờ cùng nhau rèn luyện và thi đua với những đối thủ xứng tầm, cả hai đã có thể nâng cao kỷ lục của mình.)", "idioms"),
    ("一石二鳥", "いっせきにちょう", "Một mũi tên trúng hai đích [Hán Việt: NHẤT THẠCH NHỊ ĐIỂU]", "自転車通勤は運動不足の解消と交通費の節約になる一石二鳥の習慣だ。 (Đi làm bằng xe đạp là thói quen một mũi tên trúng hai đích: vừa giải quyết việc thiếu vận động vừa tiết kiệm chi phí đi lại.)", "idioms"),
    ("自業自得", "じごうじとく", "Gieo nhân nào gặt quả nấy, tự làm tự chịu [Hán Việt: TỰ NGHIỆP TỰ ĐẮC]", "忠告を無視して投資に失敗したのだから、自業自得と言うほかない。 (Vì phớt lờ lời khuyên nên mới đầu tư thất bại, đành phải nói là tự làm tự chịu mà thôi.)", "idioms"),
    ("四面楚歌", "しめんそか", "Tứ bề thọ địch, rơi vào thế cô lập hoàn toàn không ai ủng hộ [Hán Việt: TỨ DIỆN SỞ CA]", "スキャンダル発覚後、彼は党内でも四面楚歌の状態に追い込まれた。 (Sau khi bê bối bị phanh phui, ông ta bị đẩy vào tình cảnh tứ bề thọ địch ngay trong chính đảng của mình.)", "idioms"),
    ("以心伝心", "いしんでんしん", "Tâm linh tương thông, hiểu ý nhau không cần lời nói [Hán Việt: DĨ TÂM TRUYỀN TÂM]", "長年コンビを組んできた二人は、以心伝心で互いの動きがわかる。 (Hai người đã bắt cặp ăn ý nhiều năm nên chỉ cần nhìn nhau là tâm linh tương thông hiểu ngay bước di chuyển của đối phương.)", "idioms"),
    ("画竜点睛", "がりょうてんせい", "Vẽ rồng điểm mắt, hoàn thiện chi tiết quyết định cuối cùng [Hán Việt: HỌA LONG ĐIỂM TINH]", "素晴らしい論文だが、結論のデータ裏付けを欠いており画竜点睛を欠く。 (Bài luận văn rất tuyệt vời nhưng lại thiếu dữ liệu chứng minh ở phần kết luận nên vẫn thiếu nét chấm phá hoàn thiện cuối cùng.)", "idioms"),
    ("朝令暮改", "ちょうれいぼかい", "Sáng ra lệnh chiều đã sửa, chính sách thay đổi xoành xoạch [Hán Việt: TRIỀU LỆNH MỘ CẢI]", "本部の方針が朝令暮改では、現場の社員は振り回されるばかりだ。 (Nếu phương châm của trụ sở chính cứ thay đổi xoành xoạch sáng đúng chiều sai thì nhân viên hiện trường chỉ có nước quay cuồng.)", "idioms"),
    ("優柔不断", "ゆうじゅうふだん", "Do dự, thiếu quyết đoán không dám dứt khoát [Hán Việt: ƯU NHU BẤT ĐOẠN]", "危機的状況におけるリーダーの優柔不断な態度は組織を危うくする。 (Thái độ thiếu quyết đoán của người lãnh đạo trong tình huống khủng hoảng sẽ đẩy tổ chức vào chỗ nguy hiểm.)", "idioms"),
    ("単刀直入", "たんとうちょくにゅう", "Đi thẳng vào vấn đề chính không vòng vo [Hán Việt: ĐƠN ĐAO TRỰC NHẬP]", "時間が限られておりますので、単刀直入に本題に入らせていただきます。 (Vì thời gian có hạn nên tôi xin phép đi thẳng vào vấn đề chính ngay.)", "idioms"),
    ("前代未聞", "ぜんだいみもん", "Chưa từng nghe thấy bao giờ, vô tiền khoáng hậu [Hán Việt: TIỀN ĐẠI VỊ VĂN]", "基幹システムが三日間も完全停止するとは前代未聞の事態だ。 (Việc hệ thống cốt lõi ngừng hoạt động hoàn toàn suốt ba ngày liền quả là sự việc chưa từng có tiền lệ.)", "idioms"),
    ("絶体絶命", "ぜったいぜつめい", "Tình thế ngàn cân treo sợi tóc, tuyệt vọng không lối thoát [Hán Việt: TUYỆT THỂ TUYỆT MỆNH]", "後半ロスタイムの逆転ゴールで、チームは絶体絶命のピンチを脱した。 (Nhờ bàn thắng lội ngược dòng ở phút bù giờ hiệp hai, đội bóng đã thoát khỏi tình thế ngàn cân treo sợi tóc.)", "idioms"),
    ("千載一遇", "せんざいいちぐう", "Cơ hội ngàn năm có một [Hán Việt: THIÊN TẢI NHẤT NGỘ]", "海外市場へ進出する千載一遇の好機を逃してはならない。 (Không được để vuột mất cơ hội ngàn năm có một để vươn ra thị trường nước ngoài.)", "idioms"),
    ("付和雷同", "ふわらいどう", "Gió chiều nào theo chiều ấy, hùa theo đám đông không có chính kiến [Hán Việt: PHỤ HỌA LÔI ĐỒNG]", "SNS上の根拠のない批判に付和雷同するのは危険である。 (Việc hùa theo những lời chỉ trích vô căn cứ trên mạng xã hội là vô cùng nguy hiểm.)", "idioms"),
    ("我田引水", "がでんいんすい", "Dẫn nước về ruộng nhà mình, lập luận thu vén lợi ích riêng [Hán Việt: NGÃ ĐIỀN DẪN THỦY]", "自部門の利益ばかりを優先する我田引水な主張は周囲の反発を招く。 (Những lập luận chỉ chăm chăm thu vén lợi ích cho bộ phận của mình sẽ vấp phải sự phản đối của những người xung quanh.)", "idioms"),
    ("暗中模索", "あんちゅうもさく", "Mò mẫm tìm đường giải quyết trong bóng tối khi chưa có manh mối [Hán Việt: ÁM TRUNG MÔ TÁC]", "前例のない難病の治療法をめぐり、研究チームは暗中模索を続けている。 (Xoay quanh phương pháp điều trị căn bệnh nan y chưa từng có tiền lệ, nhóm nghiên cứu vẫn đang tiếp tục mò mẫm tìm hướng đi.)", "idioms"),
    ("危機一髪", "ききいっぱつ", "Nguy cơ trong đường tơ kẽ tóc, suýt chút nữa gặp tai nạn lớn [Hán Việt: NGUY CƠ NHẤT PHÁT]", "ブレーキが間に合い、危機一髪のところで衝突を免れた。 (Nhờ đạp phanh kịp lúc nên đã thoát khỏi vụ va chạm chỉ trong đường tơ kẽ tóc.)", "idioms"),
    ("首をかしげる", "くびをかしげる", "Nghiêng đầu thắc mắc, hoài nghi tính hợp lý [Quán dụng ngữ]", "採算性を無視したその無謀な投資計画には、多くの株主が首をかしげた。 (Trước bản kế hoạch đầu tư liều lĩnh bất chấp bài toán lợi nhuận đó, nhiều cổ đông đã phải nghiêng đầu hoài nghi.)", "idioms"),
    ("耳を傾ける", "みみをかたむける", "Lắng tai nghe chăm chú và cầu thị ý kiến của người khác [Quán dụng ngữ]", "優れた経営者は常に現場の小さな声にも謙虚に耳を傾ける。 (Người lãnh đạo xuất sắc luôn khiêm tốn lắng nghe cả những tiếng nói nhỏ nhất từ hiện trường.)", "idioms"),
    ("足を引っ張る", "あしをひっぱる", "Ngáng chân, cản trở hoặc làm liên lụy thành quả của tập thể [Quán dụng ngữ]", "部門間の縄張り争いが会社全体の改革の足を引っ張っている。 (Cuộc tranh giành quyền lực cục bộ giữa các phòng ban đang ngáng chân công cuộc cải cách của toàn công ty.)", "idioms"),
    ("拍車をかける", "はくしゃをかける", "Thúc đẩy diễn biến nhanh hơn nữa, tiếp thêm đà [Quán dụng ngữ]", "円安の進行が輸入物価の高騰にさらなる拍車をかけている。 (Đà mất giá của đồng Yên đang tiếp thêm đà thúc đẩy giá hàng hóa nhập khẩu tăng vọt hơn nữa.)", "idioms"),
    ("一線を画す", "いっせんをかくす", "Vạch rõ ranh giới khác biệt hoàn toàn với những thứ còn lại [Quán dụng ngữ]", "彼の作品は従来の娯楽小説とは明確に一線を画す文学的深みがある。 (Tác phẩm của ông có chiều sâu văn học vạch rõ ranh giới khác biệt hoàn toàn với các tiểu thuyết giải trí thông thường.)", "idioms"),
    ("メスを入れる", "めすをいれる", "Đưa dao mổ vào, tiến hành thanh tra hoặc cải tổ triệt để vấn đề nhức nhối [Quán dụng ngữ]", "捜査当局はついに長年タブーとされてきた巨額不正融資事件にメスを入れた。 (Cơ quan điều tra cuối cùng đã tiến hành mổ xẻ vụ án cho vay bất chính khổng lồ vốn bị coi là điều cấm kỵ suốt nhiều năm qua.)", "idioms"),
    ("しのぎを削る", "しのぎをけずる", "Cạnh tranh khốc liệt từng chút một [Quán dụng ngữ]", "世界のIT企業各社が自動運転技術の実用化をめぐってしのぎを削っている。 (Các tập đoàn công nghệ thông tin trên toàn thế giới đang cạnh tranh khốc liệt nhằm thương mại hóa công nghệ lái xe tự động.)", "idioms"),
]


def build_all():
    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        registry = json.load(f)

    existing_en = set(w.strip().lower() for w in registry.get("vocabulary_index", {}).get("en", {}).keys())
    existing_ja = set(w.strip() for w in registry.get("vocabulary_index", {}).get("ja", {}).keys())
    for d in registry.get("decks", []):
        lang = d.get("source_language")
        for sample in d.get("cards_sample", []):
            if lang == "en":
                existing_en.add(sample.strip().lower())
            elif lang == "ja":
                existing_ja.add(sample.strip())

    decks_spec = [
        (
            "deck_06_toeic_supply_chain.json",
            {
                "name": "Từ Vựng TOEIC Chuyên Sâu - Chuỗi Cung Ứng, Xuất Nhập Khẩu & Sản Xuất",
                "description": "Làm chủ 100 từ vựng và thuật ngữ thương mại quốc tế về Logistics, Hải quan, Quản lý kho bãi và Dây chuyền sản xuất thường gặp trong TOEIC Part 4, Part 6 và Part 7.",
                "source_language": "en",
                "target_language": "vi",
                "category": "toeic",
                "tags": ["toeic", "logistics", "supply-chain", "manufacturing", "business"],
                "subtopics": [
                    "Vận tải quốc tế & Thủ tục hải quan",
                    "Quản lý kho bãi & Kiểm kê tồn kho",
                    "Dây chuyền sản xuất & Kiểm định chất lượng",
                    "Đặt hàng, Đấu thầu & Bảo hiểm hàng hóa",
                ],
                "image_path": r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-ai-deck-builder\tmp\covers\toeic_supply_chain_logistics.png",
                "front_fields": ["word", "phonetic"],
                "back_fields": ["meaning", "example"],
                "cards": make_cards(deck_06_raw, ["toeic", "logistics", "supply-chain"]),
            },
            100,
        ),
        (
            "deck_07_english_it_software.json",
            {
                "name": "Tiếng Anh CNTT & Kỹ Nghệ Phần Mềm (Tech, Cloud & Agile/Scrum)",
                "description": "Trang bị 100 thuật ngữ tiếng Anh chuyên ngành Công nghệ thông tin, Phát triển phần mềm, Kiến trúc hệ thống, Cloud/DevOps và quy trình Agile/Scrum dành cho lập trình viên và kỹ sư IT.",
                "source_language": "en",
                "target_language": "vi",
                "category": "business",
                "tags": ["it", "software", "tech", "agile", "business"],
                "subtopics": [
                    "Phát triển phần mềm & Kiến trúc hệ thống",
                    "Quy trình Agile/Scrum & Quản lý sản phẩm",
                    "Hạ tầng Cloud, DevOps & Cơ sở dữ liệu",
                    "Kiểm thử, Bảo mật & Xử lý sự cố (Debugging)",
                ],
                "image_path": r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-ai-deck-builder\tmp\covers\english_it_software_engineering.png",
                "front_fields": ["word", "phonetic"],
                "back_fields": ["meaning", "example"],
                "cards": make_cards(deck_07_raw, ["it", "software", "tech"]),
            },
            100,
        ),
        (
            "deck_08_english_idioms_slang.json",
            {
                "name": "Thành Ngữ & Tiếng Lóng Tiếng Anh Hiện Đại (Idioms & Slang Giao Tiếp)",
                "description": "Bỏ túi 80 thành ngữ (Idioms) và tiếng lóng (Modern Slang) sành điệu, tự nhiên nhất giúp bạn hiểu sâu phim ảnh Âu Mỹ, giao tiếp tự tin với người bản xứ và ghi điểm độ tự nhiên trong IELTS Speaking.",
                "source_language": "en",
                "target_language": "vi",
                "category": "slang",
                "tags": ["idioms", "slang", "speaking", "conversational", "english"],
                "subtopics": [
                    "Thành ngữ cảm xúc & Tình huống đời thường",
                    "Idioms chốn công sở & Kinh doanh",
                    "Tiếng lóng hiện đại & Văn hóa mạng xã hội",
                    "Cụm từ phản xạ tự nhiên của người bản xứ",
                ],
                "image_path": r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-ai-deck-builder\tmp\covers\english_idioms_modern_slang.png",
                "front_fields": ["word", "phonetic"],
                "back_fields": ["meaning", "example"],
                "cards": make_cards(deck_08_raw, ["idioms", "slang", "speaking"]),
            },
            80,
        ),
        (
            "deck_09_jlpt_n5_foundation.json",
            {
                "name": "Từ Vựng JLPT N5 Nền Tảng - Nhập Môn Tiếng Nhật Toàn Diện",
                "description": "Trọn bộ 120 từ vựng và Hán tự JLPT N5 cốt lõi nhất dành cho người mới bắt đầu học tiếng Nhật, bao quát gia đình, trường học, thời gian và các động từ, tính từ sinh hoạt hàng ngày.",
                "source_language": "ja",
                "target_language": "vi",
                "category": "jlpt_n5",
                "tags": ["jlpt", "n5", "japanese", "beginner", "kanji"],
                "subtopics": [
                    "Con người, Gia đình & Trường học",
                    "Động từ sinh hoạt hàng ngày cốt lõi",
                    "Tính từ đuôi い và đuôi な sơ cấp",
                    "Thời gian, Địa điểm & Đếm số lượng",
                ],
                "image_path": r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-ai-deck-builder\tmp\covers\jlpt_n5_foundation.png",
                "front_fields": ["word", "phonetic"],
                "back_fields": ["meaning", "example"],
                "cards": make_cards(deck_09_raw, ["jlpt", "n5", "japanese"]),
            },
            120,
        ),
        (
            "deck_10_jlpt_n1_advanced.json",
            {
                "name": "Từ Vựng JLPT N1 Đỉnh Cao - Báo Chí, Chính Trị & Tư Duy Trừu Tượng",
                "description": "Chinh phục đỉnh cao tiếng Nhật với 100 từ vựng, động từ ghép và thành ngữ bốn chữ (Yojijukugo) cấp độ JLPT N1 thường xuất hiện trên mặt báo, bình luận chính trị - kinh tế và văn bản học thuật.",
                "source_language": "ja",
                "target_language": "vi",
                "category": "jlpt_n1",
                "tags": ["jlpt", "n1", "japanese", "advanced", "newspaper"],
                "subtopics": [
                    "Thuật ngữ Báo chí, Chính trị & Pháp luật",
                    "Động từ & Danh từ trừu tượng cấp độ N1",
                    "Tính từ & Phó từ sắc thái học thuật cao",
                    "Thành ngữ bốn chữ (Yojijukugo) & Quán dụng ngữ",
                ],
                "image_path": r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-ai-deck-builder\tmp\covers\jlpt_n1_advanced_press.png",
                "front_fields": ["word", "phonetic"],
                "back_fields": ["meaning", "example"],
                "cards": make_cards(deck_10_raw, ["jlpt", "n1", "japanese"]),
            },
            100,
        ),
    ]

    seen_en = set()
    seen_ja = set()

    for filename, deck_obj, expected_count in decks_spec:
        cards = deck_obj["cards"]
        assert len(cards) == expected_count, f"{filename}: expected {expected_count}, got {len(cards)}"
        lang = deck_obj["source_language"]
        for c in cards:
            w = c["front"].strip()
            if lang == "en":
                wl = w.lower()
                if wl in existing_en:
                    raise ValueError(f"[{filename}] Duplicate with registry EN: {w}")
                if wl in seen_en:
                    raise ValueError(f"[{filename}] Duplicate across batch EN: {w}")
                seen_en.add(wl)
            elif lang == "ja":
                if w in existing_ja:
                    raise ValueError(f"[{filename}] Duplicate with registry JA: {w}")
                if w in seen_ja:
                    raise ValueError(f"[{filename}] Duplicate across batch JA: {w}")
                seen_ja.add(w)

        out_path = os.path.join(TMP_DIR, filename)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump({"decks": [deck_obj]}, f, ensure_ascii=False, indent=2)
        print(f"OK: {filename} -> {len(cards)} cards written to {out_path}")

    print(f"ALL 5 DECKS VERIFIED! Total new EN: {len(seen_en)}, Total new JA: {len(seen_ja)}")


if __name__ == "__main__":
    build_all()
