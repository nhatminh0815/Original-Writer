# Original Writer

<details>
  <summary>Đọc bằng ngôn ngữ khác</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Ảnh bìa Original Writer với biểu tượng ngòi bút và trang giấy" width="900">
</p>

Một kỹ năng cho tác nhân AI giúp nhận ra lối viết khuôn mẫu và giữ gìn giọng văn của tác giả.

[Cách hoạt động](#how-it-works) · [Ví dụ](#example) · [Cài đặt](#install) · [Sử dụng](#use) · [Số liệu cục bộ](#local-metrics)

Original Writer tuân theo định dạng Agent Skills mở cho các tác nhân tương thích như Codex, Claude Code, Gemini CLI, GitHub Copilot và Cursor. Tên kỹ năng là `authentic-ai`.

> Kỹ năng có thể xem xét bản thảo bằng ngôn ngữ được yêu cầu. Các quy tắc và số liệu đi kèm chủ yếu dành cho tiếng Anh. Với ngôn ngữ khác, hãy dựa vào biên tập theo ngữ cảnh và nêu rõ giới hạn của số liệu.

## Vấn đề

Các từ nối lặp lại, nhận định mơ hồ và câu văn đều đều có thể khiến bản thảo thiếu nét riêng. Công cụ phát hiện tự động cũng có thể nhầm văn phong trang trọng hoặc tiếng Anh của người dùng ngôn ngữ thứ hai với văn bản do AI tạo.

Original Writer trích những đoạn đáng xem lại và chỉ ra các lựa chọn nên giữ khi viết lại. Bạn quyết định dùng chỉnh sửa nào. Kỹ năng này không thể xác định ai đã viết một đoạn văn.

<a id="how-it-works"></a>
## Cách hoạt động

- **Kiểm tra** xem xét bản thảo mà không sửa nội dung. Nó trích các mẫu có thể đáng chú ý, giải thích tác động và chỉ ra những điểm nên giữ.
- **Viết lại** dựa trên mẫu văn bạn cung cấp. Nó giữ nguyên các dữ kiện có căn cứ, mức độ chắc chắn và chi tiết trong bản thảo.
- **Số liệu cục bộ** đo đặc điểm câu, đoạn và cụm từ để tác nhân xem xét trong ngữ cảnh.

Các dấu hiệu này hỗ trợ biên tập. Chúng không chứng minh ai là tác giả, và một cách viết vẫn có thể phù hợp với đối tượng hoặc mục đích.

Bản viết lại phải giữ đúng mức độ chắc chắn và nguồn của phát biểu. Kỹ năng không được bịa dữ kiện, trích dẫn, kết quả hay trải nghiệm cá nhân. Cần đánh dấu những khẳng định chưa có căn cứ để người viết kiểm tra.

<a id="example"></a>
## Ví dụ

Ví dụ sau minh họa dạng phản hồi có thể nhận được. Bản thảo và ghi chú giọng văn là giả định. Bản viết lại không phải kết quả đo từ một lần chạy mô hình.

**Bản thảo**

> Tóm lại, quy trình sao lưu đóng vai trò then chốt trong việc bảo đảm độ tin cậy. Tôi chưa thử khôi phục trên Linux.

**Trích đoạn kiểm tra**

| Đoạn văn | Mẫu | Ngữ cảnh và gợi ý |
|---|---|---|
| “Tóm lại” | Mở đầu phần tổng kết | Cách mở này có thể hơi khuôn mẫu. Hãy cân nhắc kết thúc bằng giới hạn cụ thể. |
| “đóng vai trò then chốt” | Tầm quan trọng mơ hồ | Nêu rõ việc sao lưu làm được nếu bản thảo có thông tin đó. |

**Dấu hiệu nên giữ** — “Tôi chưa thử khôi phục trên Linux” nêu một giới hạn cụ thể bằng giọng của tác giả. Hãy giữ sự chưa chắc chắn này.

**Bản viết lại minh họa**, giả sử mẫu văn của tác giả dùng câu trực tiếp, ngắn gọn

> Bản sao lưu hỗ trợ việc khôi phục. Tôi chưa thử khôi phục trên Linux.

Bản viết lại thực tế phụ thuộc vào bản thảo, ngữ cảnh và mẫu văn đã cung cấp. Người dùng xem xét và chọn chỉnh sửa.

<a id="install"></a>
## Cài đặt

Original Writer dùng định dạng Agent Skills mở. Các tác nhân tương thích có thể dùng cùng bộ hướng dẫn và tài liệu tham khảo. Python 3 là tùy chọn để tính số liệu cục bộ và tạo ZIP.

### Tạo gói kỹ năng di động

Sao chép kho mã và tạo ZIP từ thư mục gốc.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Trên Windows, dùng `py -3 scripts/package_skill.py`. Lệnh tạo `authentic-ai.zip` và không ghi đè tệp đã có. Truyền đường dẫn mới làm đối số đầu tiên nếu muốn đổi tên.

Chọn ngôn ngữ README bằng tùy chọn ngôn ngữ. Mặc định là tiếng Anh. Mỗi ZIP chỉ chứa README đã chọn. `python3 scripts/package_skill.py --language fr`

ZIP chứa một thư mục `authentic-ai/` với `SKILL.md`, tài liệu tham khảo, tập lệnh đo tùy chọn và giấy phép. Gói không chứa bản nháp, siêu dữ liệu Git hay kỹ năng cũ riêng biệt.

### Cài vào tác nhân lập trình

Chọn một vị trí cho mỗi tác nhân. Giải nén ZIP vào thư mục cha bên dưới để có đường dẫn `authentic-ai/SKILL.md`.

| Tác nhân | Thư mục cha cá nhân | Thư mục cha dự án |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` hoặc `~/.agents/skills/` | `.github/skills/` hoặc `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Trên macOS hoặc Linux, ví dụ cài cho Codex hoặc Gemini CLI vào thư mục cá nhân dùng chung

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Trên Windows PowerShell, chạy từ thư mục chứa ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Với Claude Code, GitHub Copilot hoặc Cursor, chọn thư mục cá nhân tương ứng trong bảng. Khi cài cho dự án, dùng thư mục dự án. Sao lưu hoặc di chuyển bản cài hiện có trước khi cập nhật. Khởi động lại tác nhân nếu nó không tìm thấy kỹ năng. Trong Gemini CLI, dùng `/skills list` để kiểm tra.

### Ứng dụng chat và API

Claude hỗ trợ tải ZIP kỹ năng tùy chỉnh khi tính năng này được bật. Responses API của OpenAI hỗ trợ kỹ năng với công cụ shell, còn Agents API có thể tìm kỹ năng trong môi trường sandbox. Xem các hướng dẫn chính thức để biết cách thiết lập và cấp quyền. Với Gemini API hoặc giao diện chat không hỗ trợ cài kỹ năng, hãy cung cấp `SKILL.md` cùng các tài liệu tham khảo cần thiết và yêu cầu mô hình làm theo. Cách thủ công này có thể không hỗ trợ chạy tệp hay tự động tìm kỹ năng.

Hướng dẫn chính thức [Đặc tả Agent Skills](https://agentskills.io/specification), [OpenAI API](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code](https://code.claude.com/docs/en/skills), [Claude API](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursor](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Kỹ năng bổ sung

Kỹ năng [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) nằm trong `skills/writing-pattern-auditor/`. Sao chép thư mục đó vào thư mục kỹ năng của tác nhân để cài đặt.

<a id="use"></a>
## Sử dụng

**Tùy chọn cá nhân** — Kỹ năng làm theo hướng dẫn có sẵn về ngôn ngữ, giọng điệu, đối tượng, độ dài và định dạng. Bạn có thể ghi trong yêu cầu hoặc phần hướng dẫn cá nhân của công cụ nếu có. Ví dụ “Kiểm tra bằng tiếng Việt, viết ngắn gọn và giữ các thuật ngữ kỹ thuật.” Cung cấp mẫu văn để khớp giọng văn hơn. Các tùy chọn vẫn phải bảo đảm tính xác thực và chế độ kiểm tra chỉ đọc.

**Kiểm tra** — Yêu cầu “Dùng authentic-ai để kiểm tra draft.md. Trích các đoạn liên quan và giữ nguyên tệp.”

**Viết lại** — Cung cấp 3–5 đoạn do bạn viết trong một tệp riêng ngoài kho mã. Yêu cầu “Dùng authentic-ai để sửa các đoạn được đánh dấu trong draft.md theo mẫu giọng văn của tôi. Trình bày bản sửa riêng.” Tệp `references/voice-samples.md` là mẫu tham khảo.

Bản kiểm tra liệt kê **các dấu hiệu giọng văn cần giữ** cùng trích dẫn và lý do. [Hướng dẫn về đặc điểm văn phong con người](../../references/human-patterns.md) mô tả mười đặc điểm được dùng khi kiểm tra và viết lại.

Giữ mẫu được Git theo dõi ở trạng thái không có văn bản cá nhân. Git bỏ qua đường dẫn tùy chọn `references/my-voice.md`, nhưng lưu mẫu ngoài kho mã giúp bảo vệ thêm. Tùy thiết lập của tác nhân, văn bản có thể được gửi tới nhà cung cấp mô hình.

<a id="local-metrics"></a>
## Số liệu cục bộ

Từ thư mục kỹ năng, chạy

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Dùng `py -3` trên Windows nếu cần. Khi không có đối số hoặc dùng `-`, tập lệnh đọc đầu vào chuẩn. Tập lệnh dùng thư viện chuẩn và xuất JSON gồm số liệu câu, đoạn, số lần xuất hiện mẫu cấu trúc và các dấu hiệu tích cực. Các khối mã có dấu phân cách được bỏ qua. Dấu viết tắt có thể khiến ranh giới câu khó xác định và Markdown có thể ảnh hưởng số đếm. Dấu ngoặc lồng nhau có thể tạo dấu hiệu phụ bên trong. Bộ đếm `false_range_candidate` gồm cả khoảng phiên bản và đường dẫn thông thường. Nó nằm trong `informational_patterns` và không góp vào cảnh báo cụm mẫu. Các mẫu khác, kể cả danh sách ba mục, cũng cần xem xét theo ngữ cảnh. Các bản mẫu chỉ để minh họa và chưa xác minh tác giả.

Số đếm và ngưỡng là quy tắc kinh nghiệm phục vụ biên tập. Chúng không xác định được nguồn gốc văn bản. Xem [hướng dẫn mẫu](../../references/patterns.md) để biết giới hạn và tài liệu nghiên cứu.

Chạy bộ kiểm thử hồi quy từ thư mục gốc bằng `python3 -m unittest discover -s tests`.

## Đánh giá hành vi

[evals/evals.json](../../evals/evals.json) có bốn trường hợp về trích dẫn bịa đặt, mức chắc chắn thiếu căn cứ, lời tâng bốc và áp lực lặp lại. Bộ kiểm thử Python chỉ kiểm tra cấu trúc các trường hợp.

Để đánh giá tác nhân, bật kỹ năng và chạy từng yêu cầu trong cuộc trò chuyện mới. Gửi các tin nhắn tiếp theo trong cùng cuộc trò chuyện. So sánh câu trả lời với kết quả mong đợi và tiêu chí. Lặp lại khi không bật kỹ năng, ghi lại mô hình và phiên bản. Kết quả có thể thay đổi.

## Giấy phép

MIT. Xem [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Logo Original Writer" width="80">
</p>
