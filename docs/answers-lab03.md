# Lab 03 – Câu hỏi thảo luận

**Merge base là gì?**
Là commit tổ tiên chung gần nhất của hai nhánh. Khi merge, Git so sánh ba bản: merge base, nhánh hiện tại và nhánh kia. Chỉ một bên sửa thì Git lấy bên đó; hai bên sửa khác nhau ở cùng vị trí thì Git báo xung đột. Xem bằng `git merge-base A B`.

**Vì sao `master` và `release/*` phải dùng `revert`?**
Đây là lịch sử đã chia sẻ. `reset` dời con trỏ nhánh và viết lại lịch sử, nên phải force push và làm lệch bản clone của người khác. `revert` tạo commit mới đảo ngược thay đổi: lịch sử còn nguyên, biết ai hoàn tác và vì sao, và vẫn đi qua PR được.
