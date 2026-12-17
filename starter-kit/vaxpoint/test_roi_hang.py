"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    # HOAN_THIEN
    queue = LinkedQueue()

    queue.enqueue("KH-101")
    queue.enqueue("KH-102")
    queue.enqueue("KH-103")

    assert queue.roi_hang("KH-103") is True

    queue.enqueue("KH-104")

    assert queue.to_list() == ["KH-101", "KH-102", "KH-104"]


def test_roi_khach_tiem_dau_hang():
    # HOAN_THIEN
    queue = LinkedQueue()

    queue.enqueue("KH-101")
    queue.enqueue("KH-102")

    assert queue.roi_hang("KH-101") is True

    node = queue.dequeue()
    assert node is not None
    assert node.value == "KH-102"