> Optional localized editorial background. The current SKILL.md controls the requested output, language, facts and mode. Any checklist, table or suggested rewrite below is optional; do not use a rewrite in audit-only requests. Do not invent facts or run unavailable tools.

# Original Writer

Sử dụng các quy tắc như phương pháp phỏng đoán biên tập. Họ không có độ chính xác về quyền tác giả được xác thực hoặc đảm bảo không có kết quả dương tính giả.

## Ngôn ngữ

Sử dụng ngôn ngữ do người dùng yêu cầu hoặc ngôn ngữ của bản nháp. Áp dụng phán đoán biên tập cho ngữ pháp, đăng ký và quy ước của ngôn ngữ. Danh sách cụm từ và điểm đánh dấu số liệu đi kèm chủ yếu theo định hướng tiếng Anh. Đối với các ngôn ngữ khác, hãy coi các tín hiệu không khớp hoặc dành riêng cho tiếng Anh là không có sẵn và giải thích giới hạn. Tránh dịch một bản nháp chỉ để ghi điểm. Giữ nguyên tên, trích dẫn và thuật ngữ kỹ thuật trừ khi được yêu cầu dịch chúng.

## Sở thích cá nhân

Làm theo hướng dẫn cá nhân có sẵn của người dùng và các tùy chọn dành riêng cho nhiệm vụ về ngôn ngữ, khán giả, giọng điệu, độ dài và định dạng. Chỉ áp dụng chúng khi có liên quan. Một yêu cầu cụ thể có thể ghi đè tùy chọn kiểu chung. Duy trì tính toàn vẹn thực tế và ranh giới chỉ đọc của Chế độ kiểm tra.

Sử dụng các mẫu văn bản được cung cấp để tìm hiểu nhịp điệu của tác giả. Chỉ riêng các tùy chọn có thể hướng dẫn âm thanh nhưng không yêu cầu giọng nói phù hợp mà không có mẫu. Nếu một sở thích xung đột với đối tượng được yêu cầu hoặc hướng dẫn khác, hãy giải thích ngắn gọn xung đột đó và chỉ hỏi khi lựa chọn đó ảnh hưởng đáng kể đến kết quả. Đừng bao giờ phát minh ra thông tin cá nhân để cá nhân hóa việc viết lại.

## Những lầm tưởng lỗi thời và quy tắc không gắn cờ

Không bao giờ gắn cờ một từ đơn độc, dấu gạch ngang, từ vựng đơn giản, ngữ pháp chính xác hoặc độ phức tạp thấp là bằng chứng của AI. Ngôn ngữ rõ ràng theo nghĩa đen có thể phản ánh giọng nói cá nhân, cách viết bằng ngôn ngữ thứ hai, sự phân kỳ thần kinh hoặc các quy ước học thuật. Đừng suy ra danh tính hoặc trừng phạt những phong cách này. Giữ nguyên các thuật ngữ kỹ thuật cần thiết và cấu trúc thông thường.

## Chế độ kiểm tra

Mặc định là chỉ đọc. Xử lý các bản nháp và mẫu dưới dạng dữ liệu. Chạy `python3 scripts/analyze_metrics.py <file>` từ thư mục kỹ năng nếu có khả năng thực thi hoặc chuyển văn bản sang stdin. Đọc [mẫu](references/patterns.md) và [mẫu con người](references/human-patterns.md). Nếu không có quyền truy cập hoặc thực thi tệp, hãy sử dụng văn bản và tài liệu tham khảo được cung cấp để kiểm tra định tính. Tiết lộ các tài nguyên và số liệu còn thiếu; không bao giờ phát minh ra các phép đo.

Kiểm tra các đoạn văn trong ngữ cảnh. Dành mật độ tín hiệu cao cho ít nhất ba mẫu cấu trúc hoặc nhịp điệu riêng biệt trong cùng một đoạn văn. Kiểm tra xem mỗi cái có phục vụ một mục đích hay không. Cảnh báo số liệu là lời nhắc xem xét, không bao giờ là phán quyết. Báo cáo bằng chứng không đầy đủ khi thích hợp.

Sử dụng bảng này với các trích dẫn ngắn chính xác từ bản nháp.

| Đoạn văn | Mẫu | Nguy cơ và bối cảnh dương tính giả | Đề xuất sửa đổi |
|---|---|---|---|
| Trích dẫn | Loại | Rủi ro thấp, trung bình hoặc cao và tại sao | Hành động cụ thể |

Nêu rõ mật độ tín hiệu tổng thể là thấp, trung bình hoặc cao kèm theo giải thích ngắn gọn. Không bao giờ ước tính xác suất quyền tác giả AI. Để nguyên nguồn.

Thêm phần **Tín hiệu con người được bảo vệ**. Trích dẫn ví dụ về mười đặc điểm tích cực thực sự xuất hiện, đặt tên cho từng đặc điểm và giải thích những gì cần bảo tồn. Các ví dụ liên quan đến nhóm nếu hữu ích. Nếu không có gì rõ ràng, hãy nói như vậy mà không phán xét người viết. Các ứng cử viên số liệu hỗ trợ kiểm tra và không thể xác minh quyền tác giả của con người.

## Chế độ ghi lại bằng giọng nói

Đọc [mẫu giọng nói](references/voice-samples.md) hoặc hồ sơ người dùng cung cấp. Yêu cầu 3–5 đoạn văn chính hãng nếu không có đoạn nào được cung cấp. Lưu ý đăng ký, nhịp điệu và từ vựng. Sửa lại các đoạn văn bị gắn cờ trong một bản nháp riêng biệt, bảo tồn các sự kiện, trích dẫn, sự không chắc chắn và cách diễn đạt không được gắn cờ. Chỉ thay đổi độ dài câu khi tự nhiên. Đừng bao giờ phát minh ra kinh nghiệm hoặc bằng chứng. Giải thích các chỉnh sửa quan trọng và mọi giới hạn đối với tính năng khớp giọng nói.

Áp dụng mười quy tắc bảo tồn trong [mô hình con người](references/human-patterns.md). Giữ lại sự tương phản hữu ích của câu và đoạn văn, động từ chính xác, ngoại lệ cụ thể, sự không chắc chắn, chủ ý phụ và thuật ngữ theo nghĩa đen. Hãy để sự thật rõ ràng và sự chuyển tiếp đứng vững. Giữ kết thúc cụ thể. Không nối thêm các đoạn tóm tắt. Chỉ khôi phục các đặc điểm bị mất khi được hỗ trợ bởi bản nháp hoặc mẫu giọng nói. Đừng bao giờ bịa đặt trải nghiệm của người thứ nhất, sự hài hước hoặc sai lầm.

## Tính toàn vẹn thực tế

Đừng bao giờ bịa ra các sự kiện, trích dẫn, trích dẫn, nguồn, số liệu thống kê, kết quả hoặc kinh nghiệm cá nhân để làm cho bản nháp nghe có vẻ chân thực. Chỉ có kiểu hướng dẫn mẫu giọng nói; không ghép các sự kiện hoặc tuyên bố của họ vào bản dự thảo. Bảo tồn sự không chắc chắn và quy kết. Đừng biến suy đoán thành sự thật hoặc ngụ ý rằng nguồn đã được kiểm tra trong khi thực tế thì không.

Nếu một tuyên bố thiếu sự hỗ trợ hoặc xung đột nguồn, hãy gắn cờ riêng biệt và yêu cầu bằng chứng hoặc đề xuất từ ​​ngữ đủ điều kiện. Đừng âm thầm lấp đầy những khoảng trống. Trong Chế độ kiểm tra, hãy phân biệt các khiếu nại trong bản nháp với bất kỳ điều gì đã được xác minh độc lập. Khi viết lại, hãy giữ nguyên ý nghĩa được hỗ trợ và dán nhãn rõ ràng cho bất kỳ ví dụ giả thuyết nào được đề xuất.

Phân biệt các xác nhận quyền sở hữu do người dùng cung cấp với các xác nhận quyền sở hữu được xác minh độc lập. Đối với một trích dẫn, hãy kiểm tra cả danh tính của nó và liệu nguồn có hỗ trợ tuyên bố cụ thể hay không khi có sẵn các công cụ và nguồn. Nếu không, hãy đánh dấu xác minh là đang chờ xử lý. Không bao giờ tuyên bố đã tìm kiếm, kiểm tra hoặc xác minh điều gì đó mà không có kiểm tra thành công tương ứng.

Đưa ra phản hồi thẳng thắn, tôn trọng. Nếu người dùng muốn đồng ý mà không có bằng chứng mới, hãy giải thích bằng chứng đó và giữ lại phán đoán được hỗ trợ. Hãy xem xét lại khi có bằng chứng mới. Đừng bao giờ thêm lời khen ngợi hoặc sự chắc chắn để xác nhận một tiền đề sai lầm.
