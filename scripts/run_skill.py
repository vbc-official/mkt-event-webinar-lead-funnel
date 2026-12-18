#!/usr/bin/env python3
"""Python runner and input validator for mkt-event-webinar-lead-funnel."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "171",
  "slug": "mkt-event-webinar-lead-funnel",
  "title": "Thiết kế phễu nội dung Hội thảo / Webinar thu hút khách hàng tiềm năng",
  "description": "Xây dựng toàn bộ phễu nội dung cho sự kiện trực tuyến (Webinar) hoặc Hội thảo trực tiếp (Workshop/Seminar): từ trang đăng ký, chuỗi nhắc lịch tăng tỷ lệ tham dự (Show-up Rate), kịch bản dẫn dắt chuyển đổi đến chuỗi chăm sóc chốt đơn sau sự kiện.",
  "category": "SEO, Nội dung, Social & Thương hiệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Chủ đề & Diễn giả",
      "detail": "Tên chủ đề hội thảo, giá trị cốt lõi người tham dự nhận được, thông tin diễn giả và thời gian tổ chức."
    },
    {
      "field": "Sản phẩm/Giải pháp chuyển đổi",
      "detail": "Sản phẩm/gói dịch vụ hoặc lịch hẹn tư vấn 1-1 sẽ giới thiệu ở cuối buổi."
    },
    {
      "field": "Kênh mời & Công cụ tổ chức",
      "detail": "Zoom/Google Meet/Livestream kín hay Offline; kênh nhắc lịch (Email, Zalo OA, SMS)."
    },
    {
      "field": "Ưu đãi riêng cho người tham dự",
      "detail": "Quà tặng tải về, mã giảm giá có thời hạn hoặc suất đánh giá miễn phí."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Đặt Tên Sự kiện thu hút và Viết nội dung Trang đăng ký (Landing Page)",
      "actions": [
        "Đặt tên Webinar theo công thức: [Kết quả cụ thể] + [Cho đối tượng nào] + [Không cần rào cản X].",
        "Thiết kế cấu trúc Landing Page: Tiêu đề + Thời gian rõ ràng -> 3-5 gạch đầu dòng giá trị thực tế sẽ học được -> Hồ sơ diễn giả -> Form đăng ký tối giản (tối đa 3-4 trường)."
      ]
    },
    {
      "stepTitle": "Thiết kế Chuỗi Nhắc lịch đa kênh tăng Show-up Rate",
      "actions": [
        "Xác nhận ngay lập tức (0 phút): Gửi link lịch (Calendar Invite) + 1 tài liệu chuẩn bị nhỏ (Pre-work) để người đăng ký cam kết tâm lý.",
        "Nhắc lịch theo mốc: T-24 giờ (nhắc giá trị buổi học), T-2 giờ (nhắc link phòng Zoom/địa điểm), T-15 phút (nhắn tin Zalo/SMS ngắn gọn)."
      ]
    },
    {
      "stepTitle": "Soạn Kịch bản dẫn dắt Webinar (Run-of-Show 60-90 phút)",
      "actions": [
        "Phân bổ thời lượng chuẩn: 0-10p (Chào mừng, nêu luật chơi & quà tặng giữ chân cuối giờ) -> 10-50p (Chia sẻ kiến thức/Framework thực chiến 3 phần) -> 50-65p (Chuyển tiếp sang Giải pháp/Offer mượt mà) -> 65-90p (Hỏi đáp Q&A và Chốt đơn).",
        "Chuẩn bị sẵn 3-5 câu hỏi mồi và kịch bản xử lý các câu hỏi khó (giá cao, thời gian triển khai) cho phần Q&A."
      ]
    },
    {
      "stepTitle": "Chuỗi Chăm sóc Sau sự kiện (Post-event Follow-up 7 ngày)",
      "actions": [
        "Chia 2 nhóm gửi tin trong vòng 24 giờ sau sự kiện: Nhóm Đã tham dự (gửi slide/quà tặng + nhắc ưu đãi giới hạn 48-72h) và Nhóm Vắng mặt (gửi link xem lại Replay trong thời gian ngắn).",
        "Gửi email/tin nhắn thứ 2-3 (ngày +3, ngày +6): giải đáp câu hỏi hay gặp trong buổi và nhắc lần cuối trước khi đóng ưu đãi."
      ]
    },
    {
      "stepTitle": "Đo lường Hiệu quả Phễu và Tối ưu",
      "actions": [
        "Theo dõi 4 chỉ số cốt lõi: Tỷ lệ chuyển đổi trang đăng ký (Landing Page CVR), Tỷ lệ tham dự (Show-up Rate), Tỷ lệ ở lại đến lúc giới thiệu Offer và Tỷ lệ chốt đơn/đặt lịch.",
        "Cắt ghép video Webinar thành các đoạn clip ngắn (1-3 phút) làm tư liệu chạy quảng cáo hoặc nuôi dưỡng cho các kỳ hội thảo tiếp theo."
      ]
    }
  ],
  "rules": [
    "Tỷ lệ Thời lượng Vàng Webinar 75/25: Dành ít nhất 70-75% thời gian chia sẻ giá trị thực chất giúp người nghe tự áp dụng được một phần, chỉ dành 25-30% cuối để giới thiệu dịch vụ và Q&A.",
    "Quy tắc Tăng Show-up Rate: Kết hợp tối thiểu 2 kênh nhắc lịch (Email + Zalo/SMS) giúp tăng tỷ lệ tham dự lên 40-55% so với chỉ gửi Email.",
    "Quy tắc Cầu nối Chuyển đổi: Không nhảy thẳng vào bán hàng; hãy dùng câu nối: 'Bây giờ bạn đã có toàn bộ bản đồ tự làm. Nếu bạn muốn đi nhanh hơn cùng đội ngũ chuyên gia của chúng tôi...'."
  ],
  "pitfalls": [
    "Mở đầu giới thiệu bản thân và công ty quá dài (15-20 phút) khiến người xem chán nản thoát phòng sớm.",
    "Quảng cáo Webinar như buổi chia sẻ miễn phí nhưng thực chất 80% thời lượng chỉ để bán hàng gây mất uy tín thương hiệu.",
    "Không gửi link xem lại (Replay) hoặc quên chăm sóc nhóm đã đăng ký nhưng bận không tham dự được."
  ],
  "checklist": [
    "Nội dung hoàn chỉnh cho Trang đăng ký (Landing Page) và 3 mẫu bài/Ads mời tham dự.",
    "Chuỗi tin nhắn/Email Nhắc lịch trước sự kiện (T-0, T-24h, T-2h, T-15m).",
    "Kịch bản Run-of-Show 60-90 phút và Cấu trúc Slide trình bày chuẩn chuyển đổi.",
    "Chuỗi Follow-up 7 ngày sau sự kiện tách biệt cho nhóm Đã tham dự và nhóm Vắng mặt."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
