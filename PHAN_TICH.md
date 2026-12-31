# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các mã đã nhập | Không nhập | `<stt>. <mã>` (từ 1) và `Có <n> mã` | Không có |
| 2. Kiểm tra lô | `text` (`str`, cách nhau dấu `,`) | `Lô <n> mã: không có mã lặp` hoặc `Lô <n> mã: mã thứ <j> lặp lại mã thứ <i> (<mã>)` | Lô rỗng: `Lỗi: Lô không có mã nào`; mã sai: `Lỗi: Mã đơn không hợp lệ: <chuỗi>` |
| 3. Nhập lô | `text` (`str`, cách nhau dấu `,`) | `Đã nhập <a> mã, bỏ <b> mã trùng` (+ `Mã bị bỏ: ...` nếu `b > 0`) | Lô rỗng hoặc có 1 mã sai: báo lỗi và không nhập mã nào của lô |
| 4. Tra một mã | `text` (`str`) | `Mã <mã> ở vị trí <i>` hoặc `Chưa có mã <mã>` | Mã sai dạng: `Lỗi: Mã đơn không hợp lệ: <chuỗi>` |
| 5. Thoát | `"5"` | `Hệ thống có <n> mã. Tạm biệt!` | Lựa chọn ngoài `1-5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `stock = make_stock()`, `known = set(stock)`, `positions = {code: idx for idx, code in enumerate(stock, 1)}`.
2. Vòng lặp `while True`: in menu chính (`show_menu()`), đọc `choice`.
3. `1`: duyệt `enumerate(stock, 1)` và in kèm `Có {len(stock)} mã`.
4. `2`: gọi `parse_batch(text)` → `first_duplicate(codes)` trong `try/except ValueError`.
5. `3`: gọi `parse_batch(text)` → `import_batch(stock, known, codes)`, cập nhật thêm các mã mới vào `positions`.
6. `4`: gọi `position_of(positions, text)` trong `try/except ValueError`.
7. `5`: in `Hệ thống có {len(stock)} mã. Tạm biệt!` và `break`.

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

### Các bước
- **B1:** Khởi tạo từ điển rỗng `seen = {}`.
- **B2:** Duyệt từng phần tử `(idx, code)` trong `enumerate(codes, 1)`.
- **B3:** **Tra trước:** nếu `code in seen`, trả về `(seen[code], idx)`.
- **B4:** **Ghi sau:** gán `seen[code] = idx`.
- **B5:** Hết vòng lặp mà không trùng thì trả về `None`.

```text
[Bắt đầu] -> seen = {}
     |
     v
[Duyệt (idx, code) từ 1] --Hết--> [Trả None]
     | Còn
     v
<code in seen?> --Có--> [Trả (seen[code], idx)]
     | Không
     v
seen[code] = idx
     |
     +-----> Quay lại duyệt mã tiếp theo
