---
title: Câu lệnh làm sách
---

# Câu lệnh mẫu để làm sách theo chủ đề

## 1. Cài máy chủ MCP của Wikipedia2Book

MCP cho phép trợ lý AI dùng Wikipedia2Book. Bạn không cần cài gì trên máy, không cần tài khoản hay khóa. Địa chỉ máy chủ:

```text
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, máy tính, điện thoại): mở phần cài đặt, vào “Connectors”, thêm trình kết nối tùy chỉnh và dán địa chỉ này.
- **Claude Code**: chạy lệnh sau.

```bash
claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp
```

- **Trợ lý khác**: thêm một máy chủ MCP từ xa (loại “Streamable HTTP”) bằng địa chỉ này, không cần xác thực.

Để kiểm tra kết nối, hãy hỏi: “Bạn đang dùng phiên bản Wikipedia2Book nào?”

[Hướng dẫn đầy đủ](../mcp.html?lang=vi)

## 2. Dán câu lệnh

Hãy thay hai giá trị trong ngoặc vuông.

```text
Hãy dùng Wikipedia2Book (MCP) làm một cuốn sách về [chủ đề], bằng tiếng [ngôn ngữ].

Nội dung
- Đưa vào mọi bài viết Wikipedia liên quan đến chủ đề: bắt đầu từ bài chính, rồi lần theo các liên kết.
  Nếu là loài, địa danh hay đồ vật, hãy liệt kê đầy đủ nhất có thể.
- Không đưa vào ngày tháng, quốc gia, danh sách, trang định hướng, trang mã định danh hay nội dung lạc đề.
  Xác nhận rằng mỗi bài đều tồn tại và không bị trùng.
- Nếu vượt quá giới hạn số bài, hãy chia thành nhiều tập.

Trình bày
- Tên sách và phụ đề.
- Chia chương nếu giúp sách mạch lạc (theo địa danh, họ, chủ đề, hoặc nói điều cốt yếu trước).
- Tác giả: “Tạo bởi Wikipedia2Book - MCP”.
- Lời giới thiệu ngắn ở bìa trước: vài câu về chủ đề và điều thú vị của nó.
- Lời mở đầu: khoảng một trang, nói cách chọn bài, bố cục sách, các giới hạn và giấy phép.
  Chỉ viết những điều đúng với cuốn sách này.
- Một ảnh đẹp đúng chủ đề ở trang đầu, một ảnh khác ở trang cuối (ghi địa chỉ trang tập tin trên Wikipedia).
- Phần kết là nguyên văn một bài thơ có sẵn về chủ đề, lấy từ Wikisource, ghi tên bài, tác giả và địa chỉ nguồn.
  Tuyệt đối không tự viết thơ, không thêm bài thơ như một bài viết, và xác nhận trang đó thật sự có thơ
  chứ không phải danh sách các bản. Nếu không có, hãy nói rõ.

Bàn giao
- Cho tôi liên kết PDF của từng tập và liên kết mở sách.
- Kèm theo tệp JSON và YAML của mỗi sách.
- Tạo thử ít nhất một tập để chắc chắn không có lỗi.
- Nói thật những gì còn thiếu, chưa được kiểm tra và các giới hạn.
```

## 3. Thêm sách vào thư viện này

Khi dùng Claude Code, hãy viết thêm:

```text
Lưu JSON và YAML vào thư mục docs/books của kho gmoulard/wikipedia2book,
thêm một thẻ trên trang chủ đề tương ứng (không thêm vào README của dự án): một ảnh bấm vào thì mở sách,
một nút “Mở” và một liên kết YAML, không đặt liên kết tải PDF trực tiếp, rồi đẩy lên main.
```

## Giới hạn

- Công cụ MCP thường không trả về văn bản của trang Wikisource. Trợ lý phải đọc bằng cách khác (truy cập mạng), nếu không sẽ không chép được bài thơ.
- Không câu lệnh nào bảo đảm lấy được “mọi bài viết”: lần theo liên kết sẽ sót một số trang và cũng kéo theo trang lạc đề.
