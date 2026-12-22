
# File: xep_hang_danh_gia.py
"""Xếp hạng sản phẩm theo điểm đánh giá trung bình trên Lazada."""


def is_valid_counts(counts):
    """Có sẵn. Hợp lệ khi là list đúng 5 số nguyên không âm."""
    return isinstance(counts, list) and len(counts) == 5 and all(
        isinstance(c, int) and c >= 0 for c in counts
    )


def summary(counts):
    """Trả về (tổng số sao, số lượt đánh giá) từ 5 số đếm."""
    total_stars = 0
    total_reviews = 0

    for i in range(5):
        total_stars += (i + 1) * counts[i]
        total_reviews += counts[i]

    return total_stars, total_reviews


def comes_before(a, b):
    """
    Kiểm tra sản phẩm a có đứng trước sản phẩm b không.

    Thứ tự:
    1. Điểm trung bình cao hơn.
    2. Số lượt đánh giá nhiều hơn.
    3. Mã sản phẩm nhỏ hơn.
    """
    code_a, stars_a, reviews_a = a
    code_b, stars_b, reviews_b = b

    # So sánh chéo để không cần chia và không bị sai do làm tròn.
    left = stars_a * reviews_b
    right = stars_b * reviews_a

    if left != right:
        return left > right

    if reviews_a != reviews_b:
        return reviews_a > reviews_b

    return code_a < code_b


def merge_sort(products):
    """Sắp xếp bằng Merge Sort, không dùng sort() hoặc sorted()."""
    if len(products) <= 1:
        return products

    mid = len(products) // 2

    left = merge_sort(products[:mid])
    right = merge_sort(products[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if comes_before(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def rank_products(products):
    """Các dòng xếp hạng: sản phẩm có đánh giá, chưa có đánh giá, rồi dòng bỏ qua."""
    rated = []
    unrated = []
    invalid = []

    # B1: Phân loại sản phẩm thành ba nhóm.
    for code, counts in products:
        if not is_valid_counts(counts):
            invalid.append(code)
            continue

        total_stars, total_reviews = summary(counts)

        if total_reviews == 0:
            unrated.append(code)
        else:
            rated.append((code, total_stars, total_reviews))

    # B2: Sắp xếp nhóm có đánh giá theo quy tắc xếp hạng.
    rated = merge_sort(rated)

    # B3: Sắp xếp nhóm chưa có đánh giá theo mã tăng dần.
    unrated = merge_sort([(code, 0, 0) for code in unrated])
    unrated = [item[0] for item in unrated]

    # B4: Tạo các dòng kết quả.
    lines = []

    for rank, (code, total_stars, total_reviews) in enumerate(rated, start=1):
        average = total_stars / total_reviews
        lines.append(
            f"{rank}. {code} | {average:.2f} sao | {total_reviews} đánh giá"
        )

    for code in unrated:
        lines.append(f"- {code} | chưa có đánh giá")

    for code in invalid:
        lines.append(f"Bỏ qua {code}: số đánh giá không hợp lệ")

    return lines


if __name__ == "__main__":
    products = [
        ("SP201", [0, 0, 1, 3, 9]),
        ("SP202", [0, 0, 0, 1, 1]),
        ("SP203", [0, 0, 1, 1, 4]),
        ("SP204", [0, 0, 0, 2, 2]),
        ("SP209", [0, 0, 0, 0, 0]),
        ("SP205", [0, 0, 0, 1, 2]),
        ("SP210", [1, 2, -1, 0, 3]),
        ("SP206", [2, 0, 0, 0, 0]),
        ("SP207", [0, 0, 0, 0, 0])
    ]

    for line in rank_products(products):
        print(line)
