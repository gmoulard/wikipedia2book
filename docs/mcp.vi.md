# Wikipedia2Book trong trợ lý AI (MCP)

Claude, hoặc bất kỳ trợ lý nào khác hỗ trợ MCP, có thể tìm các trang, sắp xếp cuốn sách và đưa cho bạn liên kết đến tệp PDF. MCP (Model Context Protocol) là một chuẩn mở cho phép trợ lý AI sử dụng các dịch vụ bên ngoài.

## Kết nối

Đưa địa chỉ này cho trợ lý của bạn. Bạn không phải cài đặt gì, cũng không cần tài khoản hay khóa.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, máy tính, điện thoại): mở phần cài đặt, chọn "Connectors", thêm một trình kết nối tùy chỉnh và dán địa chỉ.
- **Claude Code**: chạy `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Trợ lý khác**: thêm một máy chủ MCP từ xa (loại "Streamable HTTP") với địa chỉ này và không cần xác thực.

## Ví dụ về yêu cầu

- "Hãy làm một cuốn sách khổ A5 về các núi lửa vùng Caribe, mỗi hòn đảo một chương."
- "Hãy làm PDF từ trang sách Wikipedia này: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "Hãy thêm vào sách của tôi các trang được liên kết từ bài Núi lửa, rồi đưa lại liên kết cho tôi."

## Nên biết

- Trợ lý đưa cho bạn một liên kết. Tệp PDF được tạo khi bạn mở liên kết, và có thể mất vài phút với một cuốn sách lớn.
- Bìa và trang cuối dùng hai hình đầu tiên của bài viết đầu tiên. Bạn có thể yêu cầu trợ lý dùng hình khác hoặc không dùng hình. Hình còn thiếu được lấy từ các bài viết tiếp theo.
- Liên kết chứa toàn bộ cuốn sách: các trang, chương, văn bản, bìa và khổ giấy. Máy chủ không giữ bản sao nào. Bất kỳ ai có liên kết đều có thể tạo ra cùng cuốn sách đó.
- Một liên kết chứa khoảng 250 bài cùng các chương. Văn bản dài làm giảm con số này.
- Hình ảnh và tài liệu phải có địa chỉ internet. Để thêm một tệp từ máy tính, hãy dùng [trang web](https://wikipedia2book.toolforge.org/app).
- Các giới hạn của trang web cũng áp dụng ở đây: một tệp PDF chứa tối đa 300 bài, và cuốn sách lớn hơn được tạo thành nhiều tập. [Chính sách quyền riêng tư](privacy.md) (bằng tiếng Anh) được áp dụng.
