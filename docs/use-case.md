# Biểu đồ use case – AIMS-mini

```mermaid
flowchart LR
    KH((Khách hàng))
    KH --> A([Thêm đĩa vào giỏ])
    KH --> B([Xóa đĩa khỏi giỏ])
    KH --> C([Xem giỏ hàng])
    KH --> D([Tìm đĩa theo tiêu đề])
    C -. include .-> E([Tính tổng tiền])
```

| Use case | Mã nguồn |
|---|---|
| Thêm đĩa vào giỏ (tối đa 20 đĩa) | `Cart.add_dvd()` |
| Xóa đĩa khỏi giỏ | `Cart.remove_dvd()` |
| Xem giỏ hàng | `Cart.print_cart()` |
| Tính tổng tiền | `Cart.total_cost()` |
| Tìm đĩa theo tiêu đề, không phân biệt hoa thường | `search_by_title()` |
