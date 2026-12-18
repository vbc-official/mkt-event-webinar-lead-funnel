#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="171"
SKILL_SLUG="mkt-event-webinar-lead-funnel"
REPO_URL="https://github.com/vbc-official/mkt-event-webinar-lead-funnel.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Chủ đề & Diễn giả" "Tên chủ đề hội thảo, giá trị cốt lõi người tham dự nhận được, thông tin diễn giả và thời gian tổ chức."
  printf '  - %s: %s\n' "Sản phẩm/Giải pháp chuyển đổi" "Sản phẩm/gói dịch vụ hoặc lịch hẹn tư vấn 1-1 sẽ giới thiệu ở cuối buổi."
  printf '  - %s: %s\n' "Kênh mời & Công cụ tổ chức" "Zoom/Google Meet/Livestream kín hay Offline; kênh nhắc lịch (Email, Zalo OA, SMS)."
  printf '  - %s: %s\n' "Ưu đãi riêng cho người tham dự" "Quà tặng tải về, mã giảm giá có thời hạn hoặc suất đánh giá miễn phí."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Nội dung hoàn chỉnh cho Trang đăng ký (Landing Page) và 3 mẫu bài/Ads mời tham dự."
  printf '%s\n' "2. [ ] Chuỗi tin nhắn/Email Nhắc lịch trước sự kiện (T-0, T-24h, T-2h, T-15m)."
  printf '%s\n' "3. [ ] Kịch bản Run-of-Show 60-90 phút và Cấu trúc Slide trình bày chuẩn chuyển đổi."
  printf '%s\n' "4. [ ] Chuỗi Follow-up 7 ngày sau sự kiện tách biệt cho nhóm Đã tham dự và nhóm Vắng mặt."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
