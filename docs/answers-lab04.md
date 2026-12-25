# Lab 04 – Câu hỏi thảo luận

**Vì sao chuẩn bị phát hành trên `master` trước, không sửa trên nhánh release?**
Nhánh release được tạo từ `master` và không merge ngược lại. Nếu sửa số phiên bản và CHANGELOG trên nhánh release thì `master` sẽ thiếu các thay đổi đó.

**Vì sao `release/*` không merge vào `master`?**
Lúc tạo, mọi thứ trên release đã có ở `master`. Sau đó release chỉ nhận hotfix, kèm commit nâng phiên bản riêng của dòng đó. Merge ngược sẽ kéo cả số phiên bản cũ về `master`, nên chỉ cherry-pick đúng commit sửa lỗi.

**So sánh với GitFlow**
GitFlow có `develop` để tích hợp và `main` cho bản phát hành; nhánh release được merge vào cả hai rồi xóa. Release Flow chỉ có `master`, còn nhánh release được giữ lại làm dòng bảo trì. Release Flow đơn giản hơn và hợp với việc duy trì nhiều phiên bản song song.

**Vì sao lên 1.0.0 mà không phải 0.4.0?**
`0.y.z` là giai đoạn chưa ổn định. Bản này đã đủ chức năng cơ bản, có test, có CHANGELOG và được phát hành chính thức, nên 1.0.0 là cam kết ổn định. Từ đây, thay đổi phá vỡ tương thích phải tăng MAJOR.
