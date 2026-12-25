# Lab 01 – Câu hỏi thảo luận

**Vì sao dùng `git mv`?**
`git mv` đổi tên tệp và đưa thay đổi vào staging trong một lệnh. Git không lưu riêng thao tác đổi tên mà suy ra từ độ giống nhau của nội dung, nên nên đổi tên ở một commit và sửa nội dung ở commit khác. Nhờ vậy `git log --follow -- aims/cart.py` vẫn thấy lịch sử trước khi chuyển thư mục.

**`release/lab01` có phải baseline?**
Có. Đây là trạng thái đã thống nhất để nộp, và chỉ được đổi qua quy trình (hotfix và PR). Tuy nhiên nhánh vẫn có thể di chuyển, nên cần thêm tag để định danh chính xác một phiên bản (Lab 04).

**Vì sao không commit thẳng `master` dù làm một mình?**
PR cho một chỗ để xem lại diff, ghi lý do thay đổi và chạy kiểm tra trước khi tích hợp. `master` luôn ở trạng thái chạy được, và khi cần có thể hoàn tác trọn một thay đổi.
