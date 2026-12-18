import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
