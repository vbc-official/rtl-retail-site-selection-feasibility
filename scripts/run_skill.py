#!/usr/bin/env python3
"""Python runner and input validator for rtl-retail-site-selection-feasibility."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
