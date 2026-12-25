# Lab 05 – Câu hỏi thảo luận

**Upstream first so với release first?**
- Upstream first (sửa trên `master` rồi cherry-pick sang release): không lo quên sửa ở `master`, nên bản sau không tái phát lỗi. Nhược điểm là khi `master` đã khác xa bản cũ thì cherry-pick dễ xung đột, và bản vá đến người dùng chậm hơn.
- Release first (cách của học phần): sửa và kiểm thử ngay trên đúng bản bị lỗi nên ra bản vá nhanh. Nhược điểm là dễ quên đưa bản sửa về `master`, vì vậy phải kiểm toán.

**Nếu quên lan truyền sang `release/lab05`, lệnh nào phát hiện?**
- `git log --all --oneline --grep "cherry picked from commit <FIX_SHA>"` chỉ ra một bản cherry-pick thay vì hai.
- `git cherry -v origin/release/lab05 origin/release/lab04` hiện dấu `+` trước commit sửa lỗi. Lệnh trong bài so với `origin/master` nên không thấy lỗi này.
- Vòng lặp kiểm tra hành vi in `0` ở `v1.1.0`. Đây là bằng chứng chắc nhất vì nó chạy mã thật.

**Vì sao chưa gắn tag `v1.1.0` khi vừa tạo `release/lab05`?**
Tag đã chia sẻ thì không được di chuyển. Nếu gắn trước khi có bản sửa thì phải phát hành thêm `v1.1.1`.

**Vì sao không merge cả nhánh hotfix vào `master`?**
Nhánh đó có commit đặt phiên bản 1.0.1, xung đột với 1.1.0 trên `master`. Chỉ commit sửa lỗi là cần lan truyền.
