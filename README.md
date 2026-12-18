# Thiết kế phễu nội dung Hội thảo / Webinar thu hút khách hàng tiềm năng

> **Nhóm chuyên môn:** SEO, Nội dung, Social & Thương hiệu | **Kho độc lập:** `vbc-official/mkt-event-webinar-lead-funnel` | **Giấy phép:** MIT

Xây dựng toàn bộ phễu nội dung cho sự kiện trực tuyến (Webinar) hoặc Hội thảo trực tiếp (Workshop/Seminar): từ trang đăng ký, chuỗi nhắc lịch tăng tỷ lệ tham dự (Show-up Rate), kịch bản dẫn dắt chuyển đổi đến chuỗi chăm sóc chốt đơn sau sự kiện.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết kế phễu nội dung Hội thảo / Webinar thu hút khách hàng tiềm năng** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp B2B, giáo dục, tài chính, bất động sản hoặc dịch vụ giá trị cao muốn dùng Hội thảo/Webinar để thu Lead và chốt hợp đồng.
- Từng tổ chức Webinar có nhiều người đăng ký nhưng tỷ lệ vào xem thực tế (Show-up Rate) rất thấp (< 25%) hoặc xem xong không mua hàng.
- Cần bộ tài liệu nội dung hoàn chỉnh từ lúc mời khách đến 7 ngày sau khi kết thúc sự kiện.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mkt-event-webinar-lead-funnel` để thực hiện: Thiết kế phễu nội dung Hội thảo / Webinar thu hút khách hàng tiềm năng."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết kế phễu nội dung Hội thảo / Webinar thu hút khách hàng tiềm năng."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết kế phễu nội dung Hội thảo / Webinar thu hút khách hàng tiềm năng."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Bảo vệ dữ liệu cá nhân (xin phép rõ ràng khi thu thập Họ tên, Email, SĐT trên form đăng ký hội thảo).
- Nghị định 91/2020/NĐ-CP về gửi tin nhắn/email nhắc lịch cho người đã đăng ký tham dự.
- Quy định về tổ chức hội thảo, hội nghị (nếu mời diễn giả nước ngoài hoặc quy mô lớn tại địa điểm công cộng cần thông báo/xin phép cơ quan chức năng theo quy định địa phương).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Chủ đề & Diễn giả** | Tên chủ đề hội thảo, giá trị cốt lõi người tham dự nhận được, thông tin diễn giả và thời gian tổ chức. |
| **Sản phẩm/Giải pháp chuyển đổi** | Sản phẩm/gói dịch vụ hoặc lịch hẹn tư vấn 1-1 sẽ giới thiệu ở cuối buổi. |
| **Kênh mời & Công cụ tổ chức** | Zoom/Google Meet/Livestream kín hay Offline; kênh nhắc lịch (Email, Zalo OA, SMS). |
| **Ưu đãi riêng cho người tham dự** | Quà tặng tải về, mã giảm giá có thời hạn hoặc suất đánh giá miễn phí. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Chủ đề & Diễn giả": "<Tên chủ đề hội thảo, giá trị cốt lõi người tham >",
  "Sản phẩm/Giải pháp chuyển đổi": "<Sản phẩm/gói dịch vụ hoặc lịch hẹn tư vấn 1-1 sẽ>",
  "Kênh mời & Công cụ tổ chức": "<Zoom/Google Meet/Livestream kín hay Offline; kên>",
  "Ưu đãi riêng cho người tham dự": "<Quà tặng tải về, mã giảm giá có thời hạn hoặc su>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Đặt Tên Sự kiện thu hút và Viết nội dung Trang đăng ký (Landing Page)
  - Đặt tên Webinar theo công thức: [Kết quả cụ thể] + [Cho đối tượng nào] + [Không cần rào cản X].
  - Thiết kế cấu trúc Landing Page: Tiêu đề + Thời gian rõ ràng -> 3-5 gạch đầu dòng giá trị thực tế sẽ học được -> Hồ sơ diễn giả -> Form đăng ký tối giản (tối đa 3-4 trường).

### Bước 2: Thiết kế Chuỗi Nhắc lịch đa kênh tăng Show-up Rate
  - Xác nhận ngay lập tức (0 phút): Gửi link lịch (Calendar Invite) + 1 tài liệu chuẩn bị nhỏ (Pre-work) để người đăng ký cam kết tâm lý.
  - Nhắc lịch theo mốc: T-24 giờ (nhắc giá trị buổi học), T-2 giờ (nhắc link phòng Zoom/địa điểm), T-15 phút (nhắn tin Zalo/SMS ngắn gọn).

### Bước 3: Soạn Kịch bản dẫn dắt Webinar (Run-of-Show 60-90 phút)
  - Phân bổ thời lượng chuẩn: 0-10p (Chào mừng, nêu luật chơi & quà tặng giữ chân cuối giờ) -> 10-50p (Chia sẻ kiến thức/Framework thực chiến 3 phần) -> 50-65p (Chuyển tiếp sang Giải pháp/Offer mượt mà) -> 65-90p (Hỏi đáp Q&A và Chốt đơn).
  - Chuẩn bị sẵn 3-5 câu hỏi mồi và kịch bản xử lý các câu hỏi khó (giá cao, thời gian triển khai) cho phần Q&A.

### Bước 4: Chuỗi Chăm sóc Sau sự kiện (Post-event Follow-up 7 ngày)
  - Chia 2 nhóm gửi tin trong vòng 24 giờ sau sự kiện: Nhóm Đã tham dự (gửi slide/quà tặng + nhắc ưu đãi giới hạn 48-72h) và Nhóm Vắng mặt (gửi link xem lại Replay trong thời gian ngắn).
  - Gửi email/tin nhắn thứ 2-3 (ngày +3, ngày +6): giải đáp câu hỏi hay gặp trong buổi và nhắc lần cuối trước khi đóng ưu đãi.

### Bước 5: Đo lường Hiệu quả Phễu và Tối ưu
  - Theo dõi 4 chỉ số cốt lõi: Tỷ lệ chuyển đổi trang đăng ký (Landing Page CVR), Tỷ lệ tham dự (Show-up Rate), Tỷ lệ ở lại đến lúc giới thiệu Offer và Tỷ lệ chốt đơn/đặt lịch.
  - Cắt ghép video Webinar thành các đoạn clip ngắn (1-3 phút) làm tư liệu chạy quảng cáo hoặc nuôi dưỡng cho các kỳ hội thảo tiếp theo.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tỷ lệ Thời lượng Vàng Webinar 75/25: Dành ít nhất 70-75% thời gian chia sẻ giá trị thực chất giúp người nghe tự áp dụng được một phần, chỉ dành 25-30% cuối để giới thiệu dịch vụ và Q&A.
- Quy tắc Tăng Show-up Rate: Kết hợp tối thiểu 2 kênh nhắc lịch (Email + Zalo/SMS) giúp tăng tỷ lệ tham dự lên 40-55% so với chỉ gửi Email.
- Quy tắc Cầu nối Chuyển đổi: Không nhảy thẳng vào bán hàng; hãy dùng câu nối: 'Bây giờ bạn đã có toàn bộ bản đồ tự làm. Nếu bạn muốn đi nhanh hơn cùng đội ngũ chuyên gia của chúng tôi...'.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Mở đầu giới thiệu bản thân và công ty quá dài (15-20 phút) khiến người xem chán nản thoát phòng sớm.
- [!] Quảng cáo Webinar như buổi chia sẻ miễn phí nhưng thực chất 80% thời lượng chỉ để bán hàng gây mất uy tín thương hiệu.
- [!] Không gửi link xem lại (Replay) hoặc quên chăm sóc nhóm đã đăng ký nhưng bận không tham dự được.

### Checklist đầu ra bắt buộc
- [ ] Nội dung hoàn chỉnh cho Trang đăng ký (Landing Page) và 3 mẫu bài/Ads mời tham dự.
- [ ] Chuỗi tin nhắn/Email Nhắc lịch trước sự kiện (T-0, T-24h, T-2h, T-15m).
- [ ] Kịch bản Run-of-Show 60-90 phút và Cấu trúc Slide trình bày chuẩn chuyển đổi.
- [ ] Chuỗi Follow-up 7 ngày sau sự kiện tách biệt cho nhóm Đã tham dự và nhóm Vắng mặt.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mkt-event-webinar-lead-funnel.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mkt-event-webinar-lead-funnel` (Windows) hoặc `~/.gemini/config/plugins/mkt-event-webinar-lead-funnel` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mkt-event-webinar-lead-funnel/` vào `.agents/skills/mkt-event-webinar-lead-funnel` hoặc `.claude/skills/mkt-event-webinar-lead-funnel`.

### Cấu trúc tệp trong Repository
```text
mkt-event-webinar-lead-funnel/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mkt-event-webinar-lead-funnel/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
