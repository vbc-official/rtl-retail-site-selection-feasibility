#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "223",
  "slug": "rtl-retail-site-selection-feasibility",
  "title": "Đánh giá khả thi mặt bằng mở điểm bán lẻ mới (lưu lượng và điểm hòa vốn)",
  "description": "Xây dựng bộ tiêu chí chấm điểm và mô hình tài chính thẩm định mặt bằng mở cửa hàng bán lẻ mới gồm khảo sát lưu lượng khách (Footfall), đối thủ cạnh tranh, rủi ro pháp lý thuê nhà và tính toán Điểm hòa vốn (Break-even Point).",
  "category": "Bán lẻ, POS, Kho vận & Chuỗi cung ứng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin mặt bằng dự kiến",
      "detail": "Diện tích sàn, mặt tiền, vỉa hè/chỗ đỗ xe, hiện trạng kết cấu, giá thuê, tiền cọc, chu kỳ tăng giá và thời hạn thuê."
    },
    {
      "field": "Dữ liệu khảo sát khu vực",
      "detail": "Lưu lượng người/xe qua lại (Traffic Count) theo khung giờ sáng/trưa/tối, ngày thường/cuối tuần; mật độ dân cư và đối thủ bán kính 500m-1km."
    },
    {
      "field": "Thông số mô hình kinh doanh",
      "detail": "Giá trị đơn hàng trung bình (AOV), Biên lợi nhuận gộp (%), Tỷ lệ chuyển đổi dự kiến (Conversion Rate)."
    },
    {
      "field": "Dự toán chi phí đầu tư & Vận hành",
      "detail": "Chi phí cải tạo sửa chữa (CAPEX), hàng hóa trưng bày ban đầu, lương nhân sự, điện nước và marketing khai trương."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Khảo sát thực địa và đo đếm lưu lượng (Traffic & Catchment Audit)",
      "actions": [
        "Đếm thực tế lượng người đi bộ/xe máy qua mặt tiền trong 3 khung giờ (Sáng, Trưa, Tối) cả ngày thường và cuối tuần (tối thiểu 2-3 ngày).",
        "Đánh giá tính thuận tiện tiếp cận: hướng đường 1 chiều hay 2 chiều, có dải phân cách cứng không, vỉa hè có đủ chỗ đỗ xe máy/ô tô không, có bị cây lớn/trạm xe buýt che khuất biển hiệu không."
      ]
    },
    {
      "stepTitle": "Phân tích đối thủ, khách hàng mục tiêu và hiệu ứng cộng hưởng",
      "actions": [
        "Lập bản đồ đối thủ trực tiếp và gián tiếp trong bán kính 500m - 2km; kiểm tra độ ăn mòn doanh thu (Cannibalization) nếu gần chi nhánh cũ của chính mình.",
        "Kiểm tra sự hiện diện của các 'điểm hút khách' (Anchor Tenants như siêu thị, trường học, văn phòng, chợ) phù hợp với chân dung khách hàng mục tiêu."
      ]
    },
    {
      "stepTitle": "Chấm điểm mặt bằng và kiểm tra pháp lý thuê nhà",
      "actions": [
        "Chấm điểm mặt bằng theo bảng trọng số (Vị trí & Giao thông 35%, Giá thuê & Diện tích 25%, Dân cư & Đối thủ 25%, Hiện trạng & Pháp lý 15%).",
        "Xác minh giấy chứng nhận quyền sở hữu nhà/đất (sổ đỏ), giấy phép PCCC, quy hoạch giải tỏa và điều khoản đền bù nếu chủ nhà đơn phương chấm dứt hợp đồng sớm."
      ]
    },
    {
      "stepTitle": "Tính toán Điểm hòa vốn (Break-even) và Thời gian hoàn vốn (Payback)",
      "actions": [
        "Tổng hợp toàn bộ Chi phí cố định hàng tháng (Tiền thuê nhà + Lương cơ bản + Điện nước/Internet + Khấu hao CAPEX) và Biên lợi nhuận gộp dự kiến.",
        "Tính Doanh thu hòa vốn tháng/ngày, Số đơn hàng cần bán mỗi ngày và đối chiếu ngược lại với lượng Traffic đã đếm xem có khả thi hay không."
      ]
    },
    {
      "stepTitle": "Chạy kịch bản nhạy cảm (Sensitivity) và ra quyết định",
      "actions": [
        "Mô phỏng 3 kịch bản (Xấu - Trung bình - Tốt) khi doanh thu đạt 70%, 100%, 120% kế hoạch hoặc khi giá thuê tăng 10%/năm.",
        "Chỉ ký hợp đồng khi kịch bản Trung bình đạt Điểm hòa vốn trong 1-3 tháng đầu, Thời gian hoàn vốn CAPEX <= 12-18 tháng và Tỷ lệ tiền thuê / Doanh thu <= ngưỡng chuẩn ngành (thường 8%-15%)."
      ]
    }
  ],
  "rules": [
    "Doanh thu hòa vốn tháng (Break-even Revenue) = Tổng Chi phí cố định hàng tháng (Fixed Costs) / Tỷ lệ Biên lợi nhuận gộp (Gross Margin %).",
    "Số đơn hàng cần bán mỗi ngày để hòa vốn = (Doanh thu hòa vốn tháng / 30 ngày) / Giá trị đơn hàng trung bình (AOV).",
    "Tỷ lệ Tiền thuê trên Doanh thu (Rent-to-Sales Ratio) = (Tiền thuê mặt bằng tháng / Doanh thu dự kiến tháng) * 100%. Ngưỡng an toàn: Bán lẻ thông thường <= 10-12%, F&B <= 12-15%."
  ],
  "pitfalls": [
    "Chỉ đi xem mặt bằng vào một buổi tối cuối tuần thấy đông đúc rồi quyết định thuê ngay mà không khảo sát ban ngày và ngày thường.",
    "Thuê nhà mặt tiền đẹp nhưng không có chỗ để xe (hoặc bị công an phường xử phạt lấn chiếm vỉa hè liên tục) khiến khách không thể ghé mua.",
    "Không kiểm tra quy hoạch/pháp lý chủ nhà hoặc ký hợp đồng không có điều khoản bảo vệ khi chủ nhà đòi lại mặt bằng trước hạn, dẫn đến mất trắng chi phí sửa chữa (CAPEX)."
  ],
  "checklist": [
    "Bảng chấm điểm đánh giá mặt bằng bán lẻ (Site Selection Scorecard) theo trọng số.",
    "Biểu mẫu ghi chép kết quả đếm Traffic thực địa và bản đồ đối thủ xung quanh.",
    "File Excel mô hình tài chính tính Điểm hòa vốn (Break-even), P&L dự kiến 12 tháng và Thời gian hoàn vốn.",
    "Checklist kiểm tra pháp lý mặt bằng và các điều khoản bắt buộc khi đàm phán Hợp đồng thuê."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
