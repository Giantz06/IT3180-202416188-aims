# Lab 02 – Câu hỏi thảo luận

**Vì sao phải đồng bộ `master` trước khi gửi PR?**
Nhánh có thể được tạo từ `master` cũ. Đồng bộ trước giúp phát hiện xung đột và lỗi tích hợp ngay trên nhánh riêng, người review thấy đúng phần thay đổi, và mã được kiểm thử là mã sẽ nằm trên `master`.

**Khi nào không được rebase?**
Khi các commit đã được chia sẻ và người khác có thể đang dựa vào chúng, đặc biệt là `master` và `release/*`. Rebase tạo SHA mới nên lịch sử của những người khác sẽ lệch với remote.

**`feature/*` khác `topic/*` ra sao?**
Cả hai đều tạo từ `master` và merge về `master`. `feature/*` thêm chức năng cho người dùng, ví dụ `feature/cart-print`. `topic/*` dành cho một chủ đề công việc không nhất thiết là chức năng, ví dụ `topic/pr-template` hay tài liệu use case.

**So sánh ba kiểu merge**
- Merge commit giữ đủ commit chi tiết, hoàn tác cả tính năng bằng `git revert -m 1`, nhưng lịch sử có nhánh rẽ.
- Squash gộp thành một commit, lịch sử gọn và dễ hoàn tác, nhưng mất các bước chi tiết.
- Rebase giữ từng commit với SHA mới và lịch sử thẳng, nhưng muốn bỏ cả tính năng phải revert nhiều commit.
