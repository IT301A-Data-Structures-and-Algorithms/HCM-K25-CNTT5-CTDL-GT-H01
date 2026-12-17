# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Tấn Du
- **Lớp:**CNTT5
- **Link repository:**
- **Hệ điều hành (Windows/macOS):**
- **Phiên bản Python (gõ `python --version`):**

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_khach_tiem |O(n)|Trường hợp xấu nhất là khách tiêm không có trong danh sách cần phải duyệt qua toàn bộ danh sách |
| loc_trung |O(n²)|Cần phải duyệt qua 1 lần để lấy từng khach_tiem và duyệt thêm 1 lần toàn bộ danh sách để xác định là có trùng với ma_tiem với khach_tiem hiện tại hay không|
| goi_het |O(n²)|Cần phải dời các khach_tiem lùi về 1 đơn vị để có thể thực hiện chèn khach_tiem mới vào đầu danh sách|

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [x] huy_tiem
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
vxxv

```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range

```

### b) Nguyên nhân
if len(ma)==1 thì sẽ ra lỗi vì nó không bắt được trường hợp chính giữa để so sánh đối xứng

