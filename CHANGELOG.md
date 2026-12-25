# Changelog

Định dạng theo [Keep a Changelog](https://keepachangelog.com), đánh số theo [Semantic Versioning](https://semver.org).

## [Unreleased]

## [1.1.0] - 2026-12-25
### Added
- `Cart.sort_by_title()` và `Cart.sort_by_cost()`
- `search_by_category()` tìm đĩa theo thể loại

## [1.0.1] - 2026-12-25
### Fixed
- `search_by_title()` phân biệt hoa thường (#22)

## [1.0.0] - 2026-12-25
### Added
- `Cart.print_cart()` in chi tiết giỏ hàng, có xử lý giỏ trống
- `search_by_title()` tìm đĩa theo tiêu đề
- `Cart.total_cost_with_discount()` tính tổng tiền sau giảm giá
- Hiển thị phiên bản khi chạy chương trình

### Changed
- Chuyển mã nguồn vào package `aims`
- Thông báo khi thêm đĩa hiển thị bằng tiếng Việt

### Fixed
- Giỏ hàng nhận đĩa thứ 21 (#9)
