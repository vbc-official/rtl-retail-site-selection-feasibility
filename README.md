# Đánh giá khả thi mặt bằng mở điểm bán lẻ mới (lưu lượng và điểm hòa vốn)

> **Nhóm chuyên môn:** Bán lẻ, POS, Kho vận & Chuỗi cung ứng | **Kho độc lập:** `vbc-official/rtl-retail-site-selection-feasibility` | **Giấy phép:** MIT

Xây dựng bộ tiêu chí chấm điểm và mô hình tài chính thẩm định mặt bằng mở cửa hàng bán lẻ mới gồm khảo sát lưu lượng khách (Footfall), đối thủ cạnh tranh, rủi ro pháp lý thuê nhà và tính toán Điểm hòa vốn (Break-even Point).

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Đánh giá khả thi mặt bằng mở điểm bán lẻ mới (lưu lượng và điểm hòa vốn)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp chuẩn bị thuê mặt bằng mở cửa hàng đầu tiên hoặc mở rộng thêm chi nhánh mới trong chuỗi bán lẻ/F&B.
- Cần đánh giá khách quan giữa nhiều mặt bằng tiềm năng thay vì quyết định theo cảm tính của chủ đầu tư.
- Cần tính toán rõ doanh thu tối thiểu mỗi ngày phải đạt được để bù đắp tiền thuê nhà, lương nhân viên và chi phí vận hành.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `rtl-retail-site-selection-feasibility` để thực hiện: Đánh giá khả thi mặt bằng mở điểm bán lẻ mới (lưu lượng và điểm hòa vốn)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Đánh giá khả thi mặt bằng mở điểm bán lẻ mới (lưu lượng và điểm hòa vốn)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Đánh giá khả thi mặt bằng mở điểm bán lẻ mới (lưu lượng và điểm hòa vốn)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Dân sự 2015 và Luật Kinh doanh bất động sản 2023 về hợp đồng thuê mặt bằng kinh doanh, công chứng và quyền cho thuê lại.
- Quy định về PCCC, giấy phép kinh doanh địa điểm, chỗ để xe vỉa hè và quy hoạch đô thị tại địa phương.
- Phân tích Điểm hòa vốn (CVP - Cost-Volume-Profit Analysis) và Mô hình Trọng lực bán lẻ (Retail Gravity / Catchment Area Analysis).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin mặt bằng dự kiến** | Diện tích sàn, mặt tiền, vỉa hè/chỗ đỗ xe, hiện trạng kết cấu, giá thuê, tiền cọc, chu kỳ tăng giá và thời hạn thuê. |
| **Dữ liệu khảo sát khu vực** | Lưu lượng người/xe qua lại (Traffic Count) theo khung giờ sáng/trưa/tối, ngày thường/cuối tuần; mật độ dân cư và đối thủ bán kính 500m-1km. |
| **Thông số mô hình kinh doanh** | Giá trị đơn hàng trung bình (AOV), Biên lợi nhuận gộp (%), Tỷ lệ chuyển đổi dự kiến (Conversion Rate). |
| **Dự toán chi phí đầu tư & Vận hành** | Chi phí cải tạo sửa chữa (CAPEX), hàng hóa trưng bày ban đầu, lương nhân sự, điện nước và marketing khai trương. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin mặt bằng dự kiến": "<Diện tích sàn, mặt tiền, vỉa hè/chỗ đỗ xe, hiện >",
  "Dữ liệu khảo sát khu vực": "<Lưu lượng người/xe qua lại (Traffic Count) theo >",
  "Thông số mô hình kinh doanh": "<Giá trị đơn hàng trung bình (AOV), Biên lợi nhuậ>",
  "Dự toán chi phí đầu tư & Vận hành": "<Chi phí cải tạo sửa chữa (CAPEX), hàng hóa trưng>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Khảo sát thực địa và đo đếm lưu lượng (Traffic & Catchment Audit)
  - Đếm thực tế lượng người đi bộ/xe máy qua mặt tiền trong 3 khung giờ (Sáng, Trưa, Tối) cả ngày thường và cuối tuần (tối thiểu 2-3 ngày).
  - Đánh giá tính thuận tiện tiếp cận: hướng đường 1 chiều hay 2 chiều, có dải phân cách cứng không, vỉa hè có đủ chỗ đỗ xe máy/ô tô không, có bị cây lớn/trạm xe buýt che khuất biển hiệu không.

### Bước 2: Phân tích đối thủ, khách hàng mục tiêu và hiệu ứng cộng hưởng
  - Lập bản đồ đối thủ trực tiếp và gián tiếp trong bán kính 500m - 2km; kiểm tra độ ăn mòn doanh thu (Cannibalization) nếu gần chi nhánh cũ của chính mình.
  - Kiểm tra sự hiện diện của các 'điểm hút khách' (Anchor Tenants như siêu thị, trường học, văn phòng, chợ) phù hợp với chân dung khách hàng mục tiêu.

### Bước 3: Chấm điểm mặt bằng và kiểm tra pháp lý thuê nhà
  - Chấm điểm mặt bằng theo bảng trọng số (Vị trí & Giao thông 35%, Giá thuê & Diện tích 25%, Dân cư & Đối thủ 25%, Hiện trạng & Pháp lý 15%).
  - Xác minh giấy chứng nhận quyền sở hữu nhà/đất (sổ đỏ), giấy phép PCCC, quy hoạch giải tỏa và điều khoản đền bù nếu chủ nhà đơn phương chấm dứt hợp đồng sớm.

### Bước 4: Tính toán Điểm hòa vốn (Break-even) và Thời gian hoàn vốn (Payback)
  - Tổng hợp toàn bộ Chi phí cố định hàng tháng (Tiền thuê nhà + Lương cơ bản + Điện nước/Internet + Khấu hao CAPEX) và Biên lợi nhuận gộp dự kiến.
  - Tính Doanh thu hòa vốn tháng/ngày, Số đơn hàng cần bán mỗi ngày và đối chiếu ngược lại với lượng Traffic đã đếm xem có khả thi hay không.

### Bước 5: Chạy kịch bản nhạy cảm (Sensitivity) và ra quyết định
  - Mô phỏng 3 kịch bản (Xấu - Trung bình - Tốt) khi doanh thu đạt 70%, 100%, 120% kế hoạch hoặc khi giá thuê tăng 10%/năm.
  - Chỉ ký hợp đồng khi kịch bản Trung bình đạt Điểm hòa vốn trong 1-3 tháng đầu, Thời gian hoàn vốn CAPEX <= 12-18 tháng và Tỷ lệ tiền thuê / Doanh thu <= ngưỡng chuẩn ngành (thường 8%-15%).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Doanh thu hòa vốn tháng (Break-even Revenue) = Tổng Chi phí cố định hàng tháng (Fixed Costs) / Tỷ lệ Biên lợi nhuận gộp (Gross Margin %).
- Số đơn hàng cần bán mỗi ngày để hòa vốn = (Doanh thu hòa vốn tháng / 30 ngày) / Giá trị đơn hàng trung bình (AOV).
- Tỷ lệ Tiền thuê trên Doanh thu (Rent-to-Sales Ratio) = (Tiền thuê mặt bằng tháng / Doanh thu dự kiến tháng) * 100%. Ngưỡng an toàn: Bán lẻ thông thường <= 10-12%, F&B <= 12-15%.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chỉ đi xem mặt bằng vào một buổi tối cuối tuần thấy đông đúc rồi quyết định thuê ngay mà không khảo sát ban ngày và ngày thường.
- [!] Thuê nhà mặt tiền đẹp nhưng không có chỗ để xe (hoặc bị công an phường xử phạt lấn chiếm vỉa hè liên tục) khiến khách không thể ghé mua.
- [!] Không kiểm tra quy hoạch/pháp lý chủ nhà hoặc ký hợp đồng không có điều khoản bảo vệ khi chủ nhà đòi lại mặt bằng trước hạn, dẫn đến mất trắng chi phí sửa chữa (CAPEX).

### Checklist đầu ra bắt buộc
- [ ] Bảng chấm điểm đánh giá mặt bằng bán lẻ (Site Selection Scorecard) theo trọng số.
- [ ] Biểu mẫu ghi chép kết quả đếm Traffic thực địa và bản đồ đối thủ xung quanh.
- [ ] File Excel mô hình tài chính tính Điểm hòa vốn (Break-even), P&L dự kiến 12 tháng và Thời gian hoàn vốn.
- [ ] Checklist kiểm tra pháp lý mặt bằng và các điều khoản bắt buộc khi đàm phán Hợp đồng thuê.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/rtl-retail-site-selection-feasibility.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\rtl-retail-site-selection-feasibility` (Windows) hoặc `~/.gemini/config/plugins/rtl-retail-site-selection-feasibility` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/rtl-retail-site-selection-feasibility/` vào `.agents/skills/rtl-retail-site-selection-feasibility` hoặc `.claude/skills/rtl-retail-site-selection-feasibility`.

### Cấu trúc tệp trong Repository
```text
rtl-retail-site-selection-feasibility/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/rtl-retail-site-selection-feasibility/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
