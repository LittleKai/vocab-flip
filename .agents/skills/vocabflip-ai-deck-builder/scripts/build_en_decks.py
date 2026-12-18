#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_en_decks.py - Sinh 2 bộ thẻ tiếng Anh luyện thi IELTS và TOEIC 750+
"""

import os
import json
import shutil
from manage_registry import check_words, load_registry

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
TMP_DIR = os.path.join(SKILL_ROOT, "tmp")
COVERS_DIR = os.path.join(TMP_DIR, "covers")
os.makedirs(COVERS_DIR, exist_ok=True)

# Đường dẫn ảnh bìa đã sinh bởi AI
COVER_IELTS_SRC = r"C:\Users\XEON\.gemini\antigravity-cli\brain\d5e24303-0354-4d5e-a07f-51546191f34d\ielts_academic_cover_1789821044884.jpg"
COVER_TOEIC_SRC = r"C:\Users\XEON\.gemini\antigravity-cli\brain\d5e24303-0354-4d5e-a07f-51546191f34d\toeic_finance_cover_1789821065562.jpg"

COVER_IELTS_DST = os.path.join(COVERS_DIR, "ielts_academic_environment.jpg")
COVER_TOEIC_DST = os.path.join(COVERS_DIR, "toeic_750_finance.jpg")

if os.path.exists(COVER_IELTS_SRC):
    shutil.copy2(COVER_IELTS_SRC, COVER_IELTS_DST)
if os.path.exists(COVER_TOEIC_SRC):
    shutil.copy2(COVER_TOEIC_SRC, COVER_TOEIC_DST)

# -------------------------------------------------------------
# 1. DECK 1: IELTS Academic Band 7.0+ - Môi Trường & Khoa Học
# -------------------------------------------------------------
ielts_cards_raw = [
    ("biodiversity", "/ˌbaɪəʊdaɪˈvɜːsəti/", "đa dạng sinh học (danh từ)", "Conserving biodiversity is critical for maintaining ecological balance. (Bảo tồn đa dạng sinh học là điều tối quan trọng để duy trì cân bằng sinh thái.)"),
    ("deforestation", "/diːˌfɒrɪˈsteɪʃn/", "nạn phá rừng (danh từ)", "Unchecked deforestation accelerates global carbon emissions. (Nạn phá rừng không được kiểm soát làm gia tăng lượng khí thải carbon toàn cầu.)"),
    ("sustainability", "/səˌsteɪnəˈbɪləti/", "sự phát triển bền vững (danh từ)", "Urban planners must prioritize sustainability in public transport design. (Các nhà quy hoạch đô thị phải ưu tiên tính bền vững trong thiết kế giao thông công cộng.)"),
    ("contamination", "/kənˌtæmɪˈneɪʃn/", "sự ô nhiễm / nhiễm bẩn chất độc (danh từ)", "Industrial runoff caused severe chemical contamination of the river. (Nước thải công nghiệp đã gây ra sự nhiễm bẩn hóa chất nghiêm trọng cho dòng sông.)"),
    ("ecosystem", "/ˈiːkəʊsɪstəm/", "hệ sinh thái (danh từ)", "Coral reefs represent one of the most fragile ecosystems on Earth. (Các rạn san hô là một trong những hệ sinh thái mong manh nhất trên Trái Đất.)"),
    ("renewable", "/rɪˈnjuːəbl/", "có thể tái tạo được (tính từ)", "Investment in renewable energy sources has surged exponentially. (Đầu tư vào các nguồn năng lượng tái tạo đã tăng vọt theo cấp số nhân.)"),
    ("emissions", "/ɪˈmɪʃnz/", "khí thải / sự phát thải (danh từ số nhiều)", "Vehicular emissions remain a prime contributor to photochemical smog. (Khí thải phương tiện giao thông vẫn là nguyên nhân chính gây ra khói sương quang hóa.)"),
    ("degradation", "/ˌdeɡrəˈdeɪʃn/", "sự thoái hóa / xuống cấp (danh từ)", "Soil degradation threatens global agricultural productivity. (Sự thoái hóa đất đai đe dọa năng suất nông nghiệp toàn cầu.)"),
    ("conservation", "/ˌkɒnsəˈveɪʃn/", "sự bảo tồn tài nguyên / thiên nhiên (danh từ)", "Wildlife conservation efforts require strong intergovernmental cooperation. (Các nỗ lực bảo tồn động vật hoang dã đòi hỏi sự hợp tác liên chính phủ chặt chẽ.)"),
    ("depletion", "/dɪˈpliːʃn/", "sự cạn kiệt nguồn tài nguyên (danh từ)", "Rapid depletion of freshwater aquifers poses severe existential risks. (Sự cạn kiệt nhanh chóng của các tầng nước ngầm gây ra rủi ro sinh tồn nghiêm trọng.)"),
    ("greenhouse effect", "/ˈɡriːnhaʊs ɪˈfekt/", "hiệu ứng nhà kính (cụm danh từ)", "Human activities have drastically amplified the natural greenhouse effect. (Hoạt động của con người đã khuếch đại đáng kể hiệu ứng nhà kính tự nhiên.)"),
    ("afforestation", "/əˌfɒrɪˈsteɪʃn/", "sự trồng rừng gây rừng (danh từ)", "Large-scale afforestation campaigns absorb substantial amounts of carbon dioxide. (Các chiến dịch trồng rừng quy mô lớn hấp thụ lượng lớn carbon dioxide.)"),
    ("carbon footprint", "/ˌkɑːbən ˈfʊtprɪnt/", "dấu chân carbon / lượng khí thải ròng (cụm danh từ)", "Individuals can reduce their carbon footprint by adopting plant-based diets. (Mỗi cá nhân có thể giảm dấu chân carbon bằng cách áp dụng chế độ ăn nhiều thực vật.)"),
    ("vulnerable", "/ˈvʌlnərəbl/", "dễ bị tổn thương / có nguy cơ cao (tính từ)", "Coastal settlements are exceedingly vulnerable to rising sea levels. (Các khu định cư ven biển rất dễ bị tổn thương trước mực nước biển dâng cao.)"),
    ("catastrophic", "/ˌkætəˈstrɒfɪk/", "thảm khốc / mang tính tai ương (tính từ)", "A sudden failure of the flood barrier would have catastrophic consequences. (Sự cố vỡ đê chắn sóng đột ngột sẽ gây ra những hậu quả thảm khốc.)"),
    ("synthetic", "/sɪnˈθetɪk/", "tổng hợp nhân tạo (tính từ)", "Synthetic fertilizers can leach harmful nitrates into groundwater systems. (Phân bón tổng hợp có thể rửa trôi nitrat độc hại vào hệ thống nước ngầm.)"),
    ("hypothesis", "/haɪˈpɒθəsɪs/", "giả thuyết khoa học (danh từ)", "The researcher formulated a testable hypothesis regarding cellular senescence. (Nhà nghiên cứu đã xây dựng một giả thuyết có thể kiểm chứng về sự lão hóa tế bào.)"),
    ("empirical", "/ɪmˈpɪrɪkl/", "dựa trên thực nghiệm / bằng chứng cụ thể (tính từ)", "Theoretical models must always be substantiated by empirical data. (Các mô hình lý thuyết phải luôn được chứng minh bằng dữ liệu thực nghiệm.)"),
    ("breakthrough", "/ˈbreɪkθruː/", "bước đột phá lớn (danh từ)", "Scientists achieved a monumental breakthrough in quantum computing. (Các nhà khoa học đã đạt được bước đột phá to lớn trong điện toán lượng tử.)"),
    ("genetic modification", "/dʒəˈnetɪk ˌmɒdɪfɪˈkeɪʃn/", "sự biến đổi gen (cụm danh từ)", "Genetic modification enables crops to withstand prolonged droughts. (Sự biến đổi gen giúp cây trồng chống chịu được hạn hán kéo dài.)"),
    ("meteorological", "/ˌmiːtiərəˈlɒdʒɪkl/", "thuộc về khí tượng học (tính từ)", "Advanced meteorological radar detected the cyclone formation well in advance. (Radar khí tượng tiên tiến đã phát hiện sự hình thành bão từ sớm.)"),
    ("equilibrium", "/ˌiːkwɪˈlɪbriəm/", "trạng thái cân bằng (danh từ)", "Predator-prey dynamics maintain biological equilibrium in natural habitats. (Quy luật săn mồi giúp duy trì trạng thái cân bằng sinh học trong môi trường tự nhiên.)"),
    ("photosynthesis", "/ˌfəʊtəʊˈsɪnθəsɪs/", "quá trình quang hợp (danh từ)", "Phytoplankton perform roughly half of the photosynthesis occurring on Earth. (Sinh vật phù du thực hiện khoảng một nửa quá trình quang hợp trên Trái Đất.)"),
    ("toxicology", "/ˌtɒksɪˈkɒlədʒi/", "độc chất học (danh từ)", "Toxicology tests confirmed alarming traces of heavy metals in the soil. (Các xét nghiệm độc chất học đã xác nhận lượng kim loại nặng đáng báo động trong đất.)"),
    ("phenomenon", "/fəˈnɒmɪnən/", "hiện tượng (danh từ)", "El Niño is a complex atmospheric and oceanic phenomenon. (El Niño là một hiện tượng khí quyển và hải dương phức tạp.)"),
    ("precipitation", "/prɪˌsɪpɪˈteɪʃn/", "lượng mưa / giáng thủy (danh từ)", "Regional weather stations recorded unprecedented levels of precipitation. (Các trạm thời tiết khu vực đã ghi nhận lượng mưa kỷ lục chưa từng có.)"),
    ("habitat fragmentation", "/ˈhæbɪtæt ˌfræɡmənˈteɪʃn/", "chia cắt sinh cảnh sống (cụm danh từ)", "Road construction causes severe habitat fragmentation for migratory species. (Xây dựng đường xá gây ra sự chia cắt sinh cảnh sống nghiêm trọng cho các loài di cư.)"),
    ("proliferation", "/prəˌlɪfəˈreɪʃn/", "sự sinh sôi nảy nở nhanh chóng (danh từ)", "Warm ocean waters triggered a rapid proliferation of toxic algae blooms. (Nước biển ấm lên đã kích hoạt sự sinh sôi nảy nở nhanh chóng của tảo độc.)"),
    ("pesticide", "/ˈpestɪsaɪd/", "thuốc trừ sâu (danh từ)", "Excessive pesticide utilization harms beneficial pollinator populations. (Lạm dụng thuốc trừ sâu gây hại cho các quần thể thụ phấn có ích.)"),
    ("biosphere", "/ˈbaɪəʊsfɪə(r)/", "sinh quyển (danh từ)", "Human industrial output exerts immense strain on the planetary biosphere. (Sản xuất công nghiệp của con người gây áp lực to lớn lên sinh quyển hành tinh.)"),
    ("fossil fuel", "/ˈfɒsl fjuːəl/", "nhiên liệu hóa thạch (cụm danh từ)", "Phasing out fossil fuel subsidies is vital for achieving net-zero targets. (Loại bỏ trợ cấp nhiên liệu hóa thạch là yếu tố then chốt để đạt mục tiêu phát thải ròng bằng không.)"),
    ("adaptation", "/ˌædæpˈteɪʃn/", "sự thích nghi (danh từ)", "Natural selection drives structural adaptation in desert flora. (Chọn lọc tự nhiên thúc đẩy sự thích nghi về cấu trúc ở thực vật sa mạc.)"),
    ("endangered", "/ɪnˈdeɪndʒəd/", "bị đe dọa tuyệt chủng (tính từ)", "Poaching pushes numerous majestic species into the endangered category. (Nạn săn trộm đẩy nhiều loài sinh vật quý giá vào nhóm nguy cấp tuyệt chủng.)"),
    ("permafrost", "/ˈpɜːməfrɒst/", "tầng đất đóng băng vĩnh cửu (danh từ)", "Thawing permafrost releases ancient reservoirs of trapped methane. (Tầng đất đóng băng vĩnh cửu tan chảy giải phóng các túi khí mê-tan cổ đại.)"),
    ("acidification", "/əˌsɪdɪfɪˈkeɪʃn/", "sự axit hóa (danh từ)", "Ocean acidification severely undermines calcium shell formation in mollusks. (Sự axit hóa đại dương làm suy yếu nghiêm trọng khả năng tạo vỏ canxi của thân mềm.)"),
    ("salinity", "/səˈlɪnəti/", "độ mặn của nước hoặc đất (danh từ)", "Rising soil salinity compromises agricultural yields in low-lying deltas. (Độ mặn của đất tăng cao làm giảm năng suất nông nghiệp ở các vùng đồng bằng trũng thấp.)"),
    ("combustion", "/kəmˈbʌstʃən/", "sự đốt cháy / quá trình đốt (danh từ)", "Incomplete combustion of fuel generates dangerous carbon monoxide gas. (Sự đốt cháy nhiên liệu không hoàn toàn sinh ra khí carbon monoxide nguy hiểm.)"),
    ("biomass", "/ˈbaɪəʊmæs/", "sinh khối (danh từ)", "Forest biomass constitutes a crucial reservoir for global carbon storage. (Sinh khối rừng tạo thành một bể chứa quan trọng để lưu trữ carbon toàn cầu.)"),
    ("ecological footprint", "/ˌiːkəlɒdʒɪkl ˈfʊtprɪnt/", "dấu chân sinh thái (cụm danh từ)", "High-income societies maintain an unsustainable ecological footprint. (Các xã hội thu nhập cao đang duy trì dấu chân sinh thái không bền vững.)"),
    ("contamination level", "/kənˌtæmɪˈneɪʃn ˈlevl/", "mức độ nhiễm bẩn (cụm danh từ)", "Scientists monitored contamination levels across three adjacent river basins. (Các nhà khoa học đã theo dõi mức độ ô nhiễm trên ba lưu vực sông lân cận.)"),
    ("mitigation", "/ˌmɪtɪˈɡeɪʃn/", "sự giảm nhẹ / giảm thiểu tác hại (danh từ)", "Investing in seawalls is an essential climate change mitigation measure. (Đầu tư vào đê biển là một biện pháp giảm nhẹ tác hại biến đổi khí hậu thiết yếu.)"),
    ("ozone layer", "/ˈəʊzəʊn leɪə(r)/", "tầng ô-zôn (cụm danh từ)", "The Montreal Protocol successfully curtailed substances that damage the ozone layer. (Nghị định thư Montreal đã hạn chế thành công các chất làm thủng tầng ô-zôn.)"),
    ("photosynthetic", "/ˌfəʊtəʊsɪnˈθetɪk/", "thuộc về khả năng quang hợp (tính từ)", "Algae exhibit exceptional photosynthetic efficiency in converting sunlight. (Tảo thể hiện hiệu suất quang hợp vượt trội trong việc chuyển hóa ánh sáng mặt trời.)"),
    ("biodegradable", "/ˌbaɪəʊdɪˈɡreɪdəbl/", "có thể phân hủy sinh học (tính từ)", "Retailers are encouraged to distribute fully biodegradable packaging materials. (Các nhà bán lẻ được khuyến khích phân phối bao bì phân hủy sinh học hoàn toàn.)"),
    ("sequestration", "/ˌsiːkwəˈstreɪʃn/", "sự cô lập / cô lập carbon (danh từ)", "Deep ocean floor injection represents an innovative carbon sequestration pathway. (Bơm xuống đáy đại dương sâu là một lộ trình cô lập carbon sáng tạo.)"),
    ("desalination", "/diːˌsælɪˈneɪʃn/", "quá trình khử muối lọc nước ngọt (danh từ)", "Arid coastal regions rely extensively on thermal desalination plants. (Các vùng duyên hải khô hạn phụ thuộc nhiều vào các nhà máy khử muối nước biển.)"),
    ("microplastic", "/ˈmaɪkrəʊplæstɪk/", "vi nhựa (danh từ)", "Marine biologists discovered alarming densities of microplastics in seafood. (Các nhà sinh học biển đã phát hiện mật độ vi nhựa đáng báo động trong hải sản.)"),
    ("nanotechnology", "/ˌnænəʊtekˈnɒlədʒi/", "công nghệ nano (danh từ)", "Nanotechnology offers promising solutions for ultra-efficient solar cells. (Công nghệ nano mang lại những giải pháp hứa hẹn cho pin mặt trời siêu hiệu suất.)"),
    ("anthropogenic", "/ˌænθrəpəˈdʒenɪk/", "do con người gây ra (tính từ)", "Anthropogenic climate drivers currently overshadow natural climatic cycles. (Các tác nhân do con người gây ra hiện đang lấn át các chu kỳ khí hậu tự nhiên.)"),
    ("rehabilitation", "/ˌriːəˌbɪlɪˈteɪʃn/", "sự phục hồi môi trường / cải tạo (danh từ)", "The environmental rehabilitation of abandoned open-pit mines requires decades. (Việc phục hồi môi trường các mỏ lộ thiên bị bỏ hoang đòi hỏi nhiều thập kỷ.)")
]

deck_ielts = {
    "name": "Từ Vựng IELTS Academic Band 7.0+ - Môi Trường & Khoa Học",
    "description": "Tuyển tập 50 từ vựng và cụm từ học thuật C1/B2 then chốt chủ đề Môi trường, Sinh thái và Khoa học tự nhiên, tối ưu cho kỹ năng IELTS Writing Task 2 và Reading.",
    "source_language": "en",
    "target_language": "vi",
    "category": "ielts",
    "tags": ["ielts", "academic", "english", "environment", "science"],
    "image_path": COVER_IELTS_DST if os.path.exists(COVER_IELTS_DST) else None,
    "front_fields": ["word", "phonetic"],
    "back_fields": ["meaning", "example"],
    "cards": []
}

for front, phonetic, back, ex in ielts_cards_raw:
    deck_ielts["cards"].append({
        "front": front,
        "front_phonetic": phonetic,
        "back": back,
        "examples": [ex],
        "tags": ["ielts", "academic"]
    })

# -------------------------------------------------------------
# 2. DECK 2: TOEIC 750+ - Quản Trị & Tài Chính Doanh Nghiệp
# -------------------------------------------------------------
toeic_cards_raw = [
    ("expenditure", "/ɪkˈspendɪtʃə(r)/", "khoản chi tiêu / phí tổn ngân sách (danh từ)", "The board voted to curtail capital expenditure until Q4 revenues improve. (Hội đồng quản trị đã bỏ phiếu cắt giảm chi tiêu vốn cho đến khi doanh thu quý 4 cải thiện.)"),
    ("fiscal year", "/ˈfɪskl jɪə(r)/", "năm tài chính (cụm danh từ)", "The annual financial report reflects record earnings for the past fiscal year. (Báo cáo tài chính hàng năm phản ánh mức thu nhập kỷ lục trong năm tài chính vừa qua.)"),
    ("audit", "/ˈɔːdɪt/", "cuộc kiểm toán / kiểm tra sổ sách (danh từ/động từ)", "An independent firm was hired to conduct a rigorous financial audit. (Một công ty độc lập đã được thuê để tiến hành một cuộc kiểm toán tài chính nghiêm ngặt.)"),
    ("reimbursement", "/ˌriːɪmˈbɜːsmənt/", "khoản hoàn tiền / bồi hoàn chi phí công tác (danh từ)", "Submit all travel receipts promptly to receive full reimbursement. (Hãy nộp tất cả hóa đơn đi lại kịp thời để nhận được tiền hoàn trả đầy đủ.)"),
    ("merger", "/ˈmɜːdʒə(r)/", "sự sáp nhập doanh nghiệp (danh từ)", "The high-profile merger between the telecom giants received regulatory approval. (Thương vụ sáp nhập đình đám giữa hai ông lớn viễn thông đã được cơ quan quản lý phê duyệt.)"),
    ("acquisition", "/ˌækwɪˈzɪʃn/", "sự thâu tóm / mua lại công ty (danh từ)", "The software acquisition broadened the firm's presence in international markets. (Thương vụ thâu tóm phần mềm đã mở rộng sự hiện diện của công ty tại thị trường quốc tế.)"),
    ("dividend", "/ˈdɪvɪdend/", "cổ tức chi trả cho cổ đông (danh từ)", "Shareholders will receive an increased quarterly dividend next month. (Các cổ đông sẽ nhận được mức cổ tức hàng quý tăng thêm vào tháng tới.)"),
    ("collateral", "/kəˈlætərəl/", "tài sản thế chấp ngân hàng (danh từ)", "The lender demanded commercial real estate deeds as loan collateral. (Bên cho vay đã yêu cầu giấy tờ bất động sản thương mại làm tài sản thế chấp khoản vay.)"),
    ("depreciation", "/dɪˌpriːʃiˈeɪʃn/", "sự khấu hao tài sản cố định (danh từ)", "Accountants must factor in vehicle depreciation when calculating tax deductions. (Kế toán phải tính đến khấu hao xe cộ khi tính toán các khoản giảm trừ thuế.)"),
    ("diversification", "/daɪˌvɜːsɪfɪˈkeɪʃn/", "sự đa dạng hóa danh mục đầu tư/kinh doanh (danh từ)", "Portfolio diversification shields investors from volatile sector downturns. (Đa dạng hóa danh mục đầu tư giúp bảo vệ nhà đầu tư khỏi sự sụt giảm của các lĩnh vực biến động.)"),
    ("liability", "/ˌlaɪəˈbɪləti/", "khoản nợ phải trả / nghĩa vụ pháp lý (danh từ)", "The balance sheet details short-term debts and long-term liabilities. (Bảng cân đối kế toán liệt kê chi tiết các khoản nợ ngắn hạn và nợ phải trả dài hạn.)"),
    ("shareholder", "/ˈʃeəhəʊldə(r)/", "cổ đông công ty (danh từ)", "The CEO addressed shareholder concerns regarding dividend distribution. (Tổng giám đốc đã giải đáp các quan ngại của cổ đông liên quan đến việc chia cổ tức.)"),
    ("benchmarking", "/ˈbentʃmɑːkɪŋ/", "tiêu chuẩn đối chuẩn / đánh giá hiệu suất so với đối thủ (danh từ)", "Competitive benchmarking revealed significant lags in our logistics speed. (Đánh giá đối chuẩn cạnh tranh đã chỉ ra sự chậm trễ đáng kể trong tốc độ vận chuyển của chúng ta.)"),
    ("feasibility", "/ˌfiːzəˈbɪləti/", "tính khả thi của dự án (danh từ)", "A comprehensive feasibility study was commissioned before acquiring the factory. (Một nghiên cứu khả thi toàn diện đã được tiến hành trước khi mua lại nhà máy.)"),
    ("contingency", "/kənˈtɪndʒənsi/", "khoản dự phòng sự cố / tình huống khẩn cấp (danh từ)", "Project managers allocated five percent of the budget for contingency costs. (Các nhà quản lý dự án đã trích năm phần trăm ngân sách cho các chi phí dự phòng.)"),
    ("procurement", "/prəˈkjʊəmənt/", "hoạt động thu mua / cung ứng vật tư (danh từ)", "Strict procurement protocols guarantee that raw materials satisfy quality benchmarks. (Quy trình thu mua nghiêm ngặt đảm bảo nguyên liệu thô đáp ứng các tiêu chuẩn chất lượng.)"),
    ("restructuring", "/ˌriːˈstrʌktʃərɪŋ/", "sự tái cấu trúc doanh nghiệp (danh từ)", "Corporate restructuring resulted in leaner managerial tiers and quicker decisions. (Việc tái cấu trúc doanh nghiệp đã tạo ra bộ máy tinh gọn hơn và ra quyết định nhanh hơn.)"),
    ("stakeholder", "/ˈsteɪkhəʊldə(r)/", "bên liên quan / các bên thụ hưởng (danh từ)", "Engaging local stakeholders prevented costly disputes during construction. (Việc tham vấn các bên liên quan tại địa phương đã ngăn ngừa các tranh chấp tốn kém trong quá trình xây dựng.)"),
    ("synergy", "/ˈsɪnədʒi/", "hiệu ứng cộng hưởng / giá trị hợp lực (danh từ)", "The joint venture realized operational synergy across digital distribution networks. (Liên doanh đã phát huy hiệu ứng cộng hưởng vận hành trên toàn mạng lưới phân phối số.)"),
    ("turnover", "/ˈtɜːnəʊvə(r)/", "doanh thu thuần hoặc tỷ lệ luân chuyển nhân sự (danh từ)", "The retail division celebrated a twenty percent rise in annual turnover. (Bộ phận bán lẻ đã ăn mừng mức tăng trưởng doanh thu hàng năm 20%.)"),
    ("solvency", "/ˈsɒlvənsi/", "khả năng thanh toán nợ / an toàn tài chính (danh từ)", "Strict cash flow oversight confirmed the firm's long-term solvency. (Kiểm soát chặt chẽ dòng tiền đã khẳng định khả năng thanh toán dài hạn của công ty.)"),
    ("foreclosure", "/fɔːˈkləʊʒə(r)/", "sự phát mãi tài sản / tịch thu tài sản thế chấp (danh từ)", "Defaulting on commercial mortgage terms initiates foreclosure proceedings. (Không trả được nợ thế chấp thương mại sẽ kích hoạt thủ tục phát mãi tài sản.)"),
    ("subsidiary", "/səbˈsɪdiəri/", "công ty con trực thuộc tập đoàn (danh từ)", "The overseas subsidiary reports quarterly financial figures directly to headquarters. (Công ty con ở nước ngoài báo cáo số liệu tài chính hàng quý trực tiếp về trụ sở chính.)"),
    ("consortium", "/kənˈsɔːtiəm/", "tập đoàn liên doanh / tổ hợp nhà thầu (danh từ)", "An international consortium submitted the winning tender for the seaport build. (Một tập đoàn liên doanh quốc tế đã nộp gói thầu thắng cuộc để xây dựng cảng biển.)"),
    ("fluctuation", "/ˌflʌktʃuˈeɪʃn/", "sự biến động giá cả / tỷ giá (danh từ)", "Foreign exchange currency fluctuations adversely impacted international trade margins. (Sự biến động của tỷ giá ngoại hối đã ảnh hưởng tiêu cực đến biên lợi nhuận thương mại quốc tế.)"),
    ("monopoly", "/məˈnɒpəli/", "thế độc quyền thị trường (danh từ)", "Antitrust regulations prevent any single tech firm from securing a digital monopoly. (Các quy định chống độc quyền ngăn cản bất kỳ công ty công nghệ đơn lẻ nào thâu tóm thị trường số.)"),
    ("insolvency", "/ɪnˈsɒlvənsi/", "tình trạng vỡ nợ / mất khả năng thanh toán (danh từ)", "Surging raw material inflation forced the airline into insolvency. (Lạm phát giá nguyên vật liệu leo thang đã buộc hãng hàng không rơi vào tình trạng vỡ nợ.)"),
    ("amortization", "/əˌmɔːtaɪˈzeɪʃn/", "sự trả dần nợ gốc hoặc khấu hao tài sản vô hình (danh từ)", "The loan amortization schedule indicates loan payoff within fifteen years. (Lịch trình trả dần nợ gốc cho thấy khoản vay sẽ được thanh toán hết trong vòng 15 năm.)"),
    ("speculation", "/ˌspekjuˈleɪʃn/", "sự đầu cơ tài chính (danh từ)", "Rampant real estate speculation artificially inflated residential housing prices. (Tình trạng đầu cơ bất động sản tràn lan đã thổi phồng giá nhà ở một cách giả tạo.)"),
    ("equity", "/ˈekwəti/", "vốn chủ sở hữu / giá trị ròng cổ phần (danh từ)", "The founder traded a ten percent equity stake for substantial venture backing. (Nhà sáng lập đã đổi mười phần trăm vốn cổ phần để nhận được sự hậu thuẫn mạo hiểm lớn.)"),
    ("liquidity", "/lɪˈkwɪdəti/", "tính thanh khoản tài sản (danh từ)", "Treasury managers maintain adequate liquidity to meet sudden settlement obligations. (Các nhà quản lý ngân quỹ duy trì tính thanh khoản đầy đủ để đáp ứng các nghĩa vụ quyết toán đột xuất.)"),
    ("portfolio", "/pɔːtˈfəʊliəʊ/", "danh mục đầu tư tài chính (danh từ)", "Our wealth advisory team restructured the institutional client's portfolio. (Đội ngũ tư vấn quản lý tài sản đã tái cơ cấu danh mục đầu tư của khách hàng tổ chức.)"),
    ("benchmark", "/ˈbentʃmɑːk/", "điểm chuẩn / mức chuẩn đối sánh (danh từ)", "The index functions as a performance benchmark for mutual funds. (Chỉ số này hoạt động như một điểm chuẩn hiệu suất cho các quỹ tương hỗ.)"),
    ("arbitration", "/ˌɑːbɪˈtreɪʃn/", "sự phân xử của trọng tài thương mại (danh từ)", "Both corporations agreed to resolve the patent dispute through commercial arbitration. (Cả hai tập đoàn đã đồng ý giải quyết tranh chấp bằng sáng chế thông qua trọng tài thương mại.)"),
    ("endorsement", "/ɪnˈdɔːsmənt/", "sự chứng thực / quảng bá thương hiệu từ người nổi tiếng (danh từ)", "The athlete signed an exclusive multi-million dollar endorsement contract. (Vận động viên đã ký một hợp đồng chứng thực thương hiệu độc quyền trị giá hàng triệu đô la.)"),
    ("remittance", "/rɪˈmɪtns/", "tiền chuyển khoản thanh toán / kiều hối (danh từ)", "Please verify the international remittance reference number with your bank. (Vui lòng xác minh mã tham chiếu chuyển tiền quốc tế với ngân hàng của bạn.)"),
    ("indemnity", "/ɪnˈdemnəti/", "khoản bồi thường thiệt hại / bảo hiểm bồi hoàn (danh từ)", "The comprehensive insurance contract provides full indemnity against cargo theft. (Hợp đồng bảo hiểm toàn diện cung cấp khoản bồi thường đầy đủ đối với mất cắp hàng hóa.)"),
    ("reconciliation", "/ˌrekənsɪliˈeɪʃn/", "sự đối chiếu khớp số liệu kế toán (danh từ)", "Monthly bank reconciliation guarantees that our balance ledgers stay accurate. (Đối chiếu ngân hàng hàng tháng đảm bảo sổ cái số dư của chúng ta luôn chính xác.)"),
    ("valuation", "/ˌvæljuˈeɪʃn/", "sự định giá doanh nghiệp hoặc tài sản (danh từ)", "The fintech startup achieved a billion-dollar valuation post funding round. (Công ty khởi nghiệp công nghệ tài chính đã đạt mức định giá một tỷ đô la sau vòng gọi vốn.)"),
    ("debenture", "/dɪˈbentʃə(r)/", "trái phiếu công ty không có tài sản bảo đảm (danh từ)", "The corporation issued non-convertible debentures to finance infrastructure upgrades. (Tập đoàn đã phát hành trái phiếu không chuyển đổi để tài trợ nâng cấp cơ sở hạ tầng.)"),
    ("overhaul", "/ˈəʊvəhɔːl/", "cuộc đại tu / cải tổ toàn diện (danh từ/động từ)", "Management initiated an exhaustive overhaul of the internal compliance framework. (Ban điều hành đã khởi xướng một cuộc đại tu toàn diện khung tuân thủ nội bộ.)"),
    ("consolidation", "/kənˌsɒlɪˈdeɪʃn/", "sự củng cố / hợp nhất dữ liệu tài chính (danh từ)", "Financial consolidation combines balance sheets across global business branches. (Hợp nhất tài chính kết hợp các bảng cân đối kế toán trên khắp các chi nhánh kinh doanh toàn cầu.)"),
    ("fringe benefit", "/ˈfrɪndʒ benɪfɪt/", "phúc lợi phụ cấp ngoài lương (cụm danh từ)", "Executive compensation packages include lucrative fringe benefits like health clubs. (Gói thù lao cho cấp điều hành bao gồm các phúc lợi phụ hấp dẫn như câu lạc bộ thể thao.)"),
    ("concession", "/kənˈseʃn/", "sự nhượng bộ trong đàm phán (danh từ)", "Both sides offered vital trade concessions to finalize the transatlantic pact. (Cả hai bên đã đưa ra những nhượng bộ thương mại quan trọng để hoàn tất hiệp ước xuyên Đại Tây Dương.)"),
    ("jurisdiction", "/ˌdʒʊərɪsˈdɪkʃn/", "quyền tài phán pháp lý (danh từ)", "Contract disputes fall strictly under the legal jurisdiction of Singaporean courts. (Tranh chấp hợp đồng thuộc quyền tài phán pháp lý nghiêm ngặt của tòa án Singapore.)"),
    ("severance pay", "/ˈsevərəns peɪ/", "tiền trợ cấp thôi việc (cụm danh từ)", "Displaced personnel received six months of comprehensive severance pay. (Các nhân sự bị tinh giản biên chế đã nhận được sáu tháng trợ cấp thôi việc toàn diện.)"),
    ("remuneration", "/rɪˌmjuːnəˈreɪʃn/", "thù lao / tiền công (danh từ)", "The board ratified executive remuneration plans contingent on profit goals. (Hội đồng quản trị đã phê chuẩn kế hoạch thù lao điều hành gắn liền với mục tiêu lợi nhuận.)"),
    ("insolvent", "/ɪnˈsɒlvənt/", "mất khả năng chi trả / phá sản (tính từ)", "Suppliers halted inventory shipments after learning the retailer was insolvent. (Các nhà cung cấp đã dừng giao hàng sau khi biết nhà bán lẻ đã mất khả năng thanh toán.)"),
    ("stipulation", "/ˌstɪpjuˈleɪʃn/", "điều khoản quy định bắt buộc trong hợp đồng (danh từ)", "The contract includes a clear stipulation regarding delayed project delivery fines. (Hợp đồng bao gồm một quy định rõ ràng về mức phạt khi chậm bàn giao dự án.)"),
    ("discrepancy", "/dɪˈskrepənsi/", "sự sai lệch / chênh lệch số liệu (danh từ)", "Auditors identified a puzzling discrepancy between physical inventory and ledgers. (Kiểm toán viên đã phát hiện sự sai lệch khó hiểu giữa hàng tồn kho thực tế và sổ sách.)")
]

deck_toeic = {
    "name": "Từ Vựng TOEIC Mục Tiêu 750+ - Quản Trị & Tài Chính",
    "description": "Trọn bộ 50 từ vựng và cụm chuyên ngành nâng cao về Tài chính, Kế toán, Ngân hàng và Quản trị chiến lược, chìa khóa bứt phá điểm TOEIC Reading & Listening 750-900+.",
    "source_language": "en",
    "target_language": "vi",
    "category": "toeic",
    "tags": ["toeic", "business", "english", "finance", "management"],
    "image_path": COVER_TOEIC_DST if os.path.exists(COVER_TOEIC_DST) else None,
    "front_fields": ["word", "phonetic"],
    "back_fields": ["meaning", "example"],
    "cards": []
}

for front, phonetic, back, ex in toeic_cards_raw:
    deck_toeic["cards"].append({
        "front": front,
        "front_phonetic": phonetic,
        "back": back,
        "examples": [ex],
        "tags": ["toeic", "business"]
    })

def main():
    reg = load_registry()
    print("[*] Kiểm tra trùng lặp từ vựng tiếng Anh...")
    ielts_words = [c["front"] for c in deck_ielts["cards"]]
    toeic_words = [c["front"] for c in deck_toeic["cards"]]
    
    dup_ielts, new_ielts = check_words("en", ielts_words, reg)
    dup_toeic, new_toeic = check_words("en", toeic_words, reg)
    
    print(f"  - IELTS: {len(new_ielts)}/{len(ielts_words)} từ mới (Trùng: {len(dup_ielts)})")
    if dup_ielts:
        print(f"    Trùng: {list(dup_ielts.keys())}")
        
    print(f"  - TOEIC: {len(new_toeic)}/{len(toeic_words)} từ mới (Trùng: {len(dup_toeic)})")
    if dup_toeic:
        print(f"    Trùng: {list(dup_toeic.keys())}")

    out_ielts = os.path.join(TMP_DIR, "ielts_academic_environment.json")
    out_toeic = os.path.join(TMP_DIR, "toeic_750_finance.json")

    with open(out_ielts, "w", encoding="utf-8") as f:
        json.dump({"decks": [deck_ielts]}, f, ensure_ascii=False, indent=2)
    print(f"[+] Đã lưu IELTS deck: {out_ielts}")

    with open(out_toeic, "w", encoding="utf-8") as f:
        json.dump({"decks": [deck_toeic]}, f, ensure_ascii=False, indent=2)
    print(f"[+] Đã lưu TOEIC deck: {out_toeic}")

if __name__ == "__main__":
    main()
