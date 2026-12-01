def split_batches(n_orders, capacity):
    if capacity <= 0:
        return None
    batch = n_orders
    splits = 0
    while batch > capacity:
        batch = (batch + 1) // 2
        splits += 1
    return splits, batch


COMPLEXITY = "O(log n)"


print("10.000 đơn, lô tối đa 500:", split_batches(10000, 500))
print("1.000 đơn, lô tối đa 500:", split_batches(1000, 500))
print("300 đơn, lô tối đa 500:", split_batches(300, 500))
print("1.000.000 đơn, lô tối đa 500:", split_batches(1000000, 500))
print("Big-O ghi trong tài liệu:", COMPLEXITY)
print("Cấu hình lỗi, lô tối đa 0:", split_batches(100, 0))