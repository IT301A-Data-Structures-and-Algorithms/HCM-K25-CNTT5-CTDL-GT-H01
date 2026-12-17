# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:**Nguyễn Tấn Du
- **Lớp:**CNTT5
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** https://chatgpt.com/share/6b235073-325c-83ec-9366-5e6898224122
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
PS D:\IT301A-Cấu trúc dữ liệu và giải thuật\Buoi_14_hackathon\HCM-K25-CNTT5_CTDL_GT-H01\starter-kit\vaxpoint> py -m pytest -q test_roi_hang.py
FF                                                                                                                               [100%]
============================================================== FAILURES ===============================================================
____________________________________________________ test_roi_khach_tiem_cuoi_hang ____________________________________________________

    def test_roi_khach_tiem_cuoi_hang():
        # HOAN_THIEN
        queue = LinkedQueue()
    
        queue.enqueue("KH-101")
        queue.enqueue("KH-102")
        queue.enqueue("KH-103")
    
        assert queue.roi_hang("KH-103") is True
    
        queue.enqueue("KH-104")
    
>       assert queue.dequeue() == "KH-101"
E       AssertionError: assert <hang_doi.Node object at 0x000001A530AEDBD0> == 'KH-101'
E        +  where <hang_doi.Node object at 0x000001A530AEDBD0> = dequeue()
E        +    where dequeue = <hang_doi.LinkedQueue object at 0x000001A530B441A0>.dequeue

test_roi_hang.py:20: AssertionError
____________________________________________________ test_roi_khach_tiem_dau_hang _____________________________________________________

    def test_roi_khach_tiem_dau_hang():
        # HOAN_THIEN
        queue = LinkedQueue()
    
        queue.enqueue("KH-101")
        queue.enqueue("KH-102")
    
        assert queue.roi_hang("KH-101") is True
>       assert queue.dequeue() == "KH-102"
E       AssertionError: assert None == 'KH-102'
E        +  where None = dequeue()
E        +    where dequeue = <hang_doi.LinkedQueue object at 0x000001A530AED310>.dequeue

test_roi_hang.py:33: AssertionError
======================================================= short test summary info =======================================================
FAILED test_roi_hang.py::test_roi_khach_tiem_cuoi_hang - AssertionError: assert <hang_doi.Node object at 0x000001A530AEDBD0> == 'KH-101'
FAILED test_roi_hang.py::test_roi_khach_tiem_dau_hang - AssertionError: assert None == 'KH-102'
2 failed in 0.07s
PS D:\IT301A-Cấu trúc dữ liệu và giải thuật\Buoi_14_hackathon\HCM-K25-CNTT5_CTDL_GT-H01\starter-kit\vaxpoint> py -m pytest -q test_roi_hang.py
.F                                                                                                                               [100%]
============================================================== FAILURES ===============================================================
____________________________________________________ test_roi_khach_tiem_dau_hang _____________________________________________________

    def test_roi_khach_tiem_dau_hang():
        # HOAN_THIEN
        queue = LinkedQueue()
    
        queue.enqueue("KH-101")
        queue.enqueue("KH-102")
    
        assert queue.roi_hang("KH-101") is True
    
        node = queue.dequeue()
>       assert node is not None
E       assert None is not None

test_roi_hang.py:33: AssertionError
======================================================= short test summary info =======================================================
FAILED test_roi_hang.py::test_roi_khach_tiem_dau_hang - assert None is not None
1 failed, 1 passed in 0.07s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
PS D:\IT301A-Cấu trúc dữ liệu và giải thuật\Buoi_14_hackathon\HCM-K25-CNTT5_CTDL_GT-H01\starter-kit\vaxpoint> py kiem_chung.py
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = -1; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = 1; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = 2; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = 1; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có lỗi |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng | Sai | size() trả về -1 thay vì 0 |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Sai | size() sau khi xóa là 1 thay vì 2, sau khi thêm khách mới là 2 thay vì 3 |
| TH4. Mã tiêm chủng không có trong hàng | Sai | size() trả về 1 trong khi hàng có 2 khách tiêm |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trong trường hợp xấu nhất, phải duyệt qua toàn bộ n node trong hàng để tìm giá trị value. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần cập nhật các liên kết và thuộc tính head, tail, _size mà không cần duyệt lại hàng. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp xấu nhất của roi_hang vẫn là O(n). Vì dù sử dụng danh sách liên kết đôi, bước tìm kiếm node theo giá trị vẫn mất O(n), trong khi bước gỡ node chỉ mất O(1).
