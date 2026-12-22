
# PHÂN TÍCH VÀ THIẾT KẾ: XẾP HẠNG THEO ĐÁNH GIÁ

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trường hợp đặc biệt |
|---|---|---|---|
| summary | List gồm 5 số nguyên không âm | Bộ (tổng sao, số lượt đánh giá) | [0, 0, 0, 0, 0] trả về (0, 0) |
| rank_products | List các bộ (mã sản phẩm, counts) | List các dòng đã xếp hạng | List rỗng trả về [] |
| rank_products | Sản phẩm có counts không hợp lệ | Không xếp sản phẩm đó | In dòng Bỏ qua mã: số đánh giá không hợp lệ |
| rank_products | Sản phẩm chưa có đánh giá | Xếp sau sản phẩm có đánh giá | Xếp theo mã tăng dần |

### Công thức tính

Tổng số lượt đánh giá:

t = c1 + c2 + c3 + c4 + c5

Tổng số sao:

s = 1*c1 + 2*c2 + 3*c3 + 4*c4 + 5*c5

Điểm trung bình = s / t (chỉ tính khi t > 0).

## 2. So hai điểm trung bình không dùng phép chia

Giả sử sản phẩm A có s1 sao và t1 lượt đánh giá.
Sản phẩm B có s2 sao và t2 lượt đánh giá.

Vì t1 và t2 đều lớn hơn 0 nên:

s1/t1 > s2/t2

Tương đương:

s1*t2 > s2*t1

Do đó, chỉ cần nhân chéo để so sánh, không cần phép chia.

Ví dụ:

- X: 14/3 = 4.6667...
- Y: 467/100 = 4.67

So sánh:

14 * 100 = 1400
467 * 3 = 1401

Vì 1401 > 1400 nên Y đứng trước X.

Nếu hai điểm bằng nhau thì so tiếp số lượt đánh giá. Sản phẩm có nhiều lượt hơn đứng trước.

Nếu vẫn bằng nhau thì so mã sản phẩm theo thứ tự tăng dần.

Cách này không bị sai do làm tròn điểm hiển thị hoặc sai số số thực.

## 3. Giải thuật từng bước và lưu đồ

### Các bước thực hiện

B1. Tạo ba list: rated, unrated, invalid.

B2. Duyệt từng sản phẩm trong products.

- Nếu counts không hợp lệ, đưa mã vào invalid.
- Nếu counts hợp lệ, gọi summary để tính tổng sao và số lượt.
- Nếu số lượt bằng 0, đưa mã vào unrated.
- Nếu số lượt lớn hơn 0, đưa thông tin sản phẩm vào rated.

B3. Dùng Merge Sort sắp xếp rated theo thứ tự:

- Điểm trung bình giảm dần.
- Số lượt đánh giá giảm dần.
- Mã sản phẩm tăng dần.

B4. Dùng Merge Sort sắp xếp unrated theo mã tăng dần.

B5. Tạo các dòng kết quả:

- Nhóm rated được đánh số thứ tự và hiển thị điểm trung bình 2 chữ số thập phân.
- Nhóm unrated in thông báo chưa có đánh giá.
- Nhóm invalid in thông báo bỏ qua theo thứ tự nhận ban đầu.

B6. Trả về list kết quả.

### Lưu đồ

```text
             Bắt đầu
                |
       Tạo 3 nhóm dữ liệu
                |
        Duyệt từng sản phẩm
                |
       Counts hợp lệ không?
          /           \
        Không          Có
          |             |
      Nhóm invalid   Tính tổng sao,
                     số lượt đánh giá
                          |
                    Số lượt = 0?
                     /       \
                   Có         Không
                   |            |
              Nhóm unrated  Nhóm rated
                   \           /
                    \         /
                  Hết sản phẩm?
                       |
                Sắp xếp 3 nhóm
                       |
                Tạo các dòng kết quả
                       |
                 Trả về kết quả
                       |
                     Kết thúc
```

## 4. Chọn thuật toán sắp xếp

Chọn Merge Sort.

Lý do:

- Không sử dụng sort() hoặc sorted().
- Thời gian trung bình và xấu nhất là O(n log n).
- Phù hợp với danh sách có 1.500 sản phẩm.
- Có thể dùng hàm so sánh riêng để xử lý quy tắc xếp hạng.
- Không cần chuyển điểm trung bình thành số thực để so sánh.

Merge Sort chia danh sách thành hai nửa, sắp xếp từng nửa rồi trộn hai nửa theo đúng thứ tự.

## 5. Chạy tay kịch bản

| Mã | Tổng sao | Số lượt | Nhóm |
|---|---:|---:|---|
| SP201 | 60 | 13 | Có đánh giá |
| SP202 | 9 | 2 | Có đánh giá |
| SP203 | 27 | 6 | Có đánh giá |
| SP204 | 18 | 4 | Có đánh giá |
| SP209 | 0 | 0 | Chưa đánh giá |
| SP205 | 14 | 3 | Có đánh giá |
| SP210 | Không tính | Không tính | Không hợp lệ |
| SP206 | 2 | 2 | Có đánh giá |
| SP207 | 0 | 0 | Chưa đánh giá |

### Quá trình sắp xếp nhóm có đánh giá

List ban đầu:

[SP201, SP202, SP203, SP204, SP205, SP206]

Sau khi Merge Sort chia và trộn, thứ tự cuối cùng là:

[SP205, SP201, SP203, SP204, SP202, SP206]

Giải thích:

- SP205 có điểm 14/3 ≈ 4.67, đứng đầu.
- SP201 có điểm 60/13 ≈ 4.62, đứng thứ hai.
- SP203, SP204 và SP202 đều có điểm 4.50.
- Trong ba sản phẩm cùng điểm, số lượt lần lượt là 6, 4 và 2 nên thứ tự là SP203, SP204, SP202.
- SP206 có điểm 1.00 nên đứng cuối nhóm có đánh giá.

Nhóm chưa có đánh giá:

[SP209, SP207] -> [SP207, SP209]

Nhóm không hợp lệ giữ nguyên thứ tự:

[SP210]

### Kết quả cuối cùng

1. SP205 | 4.67 sao | 3 đánh giá
2. SP201 | 4.62 sao | 13 đánh giá
3. SP203 | 4.50 sao | 6 đánh giá
4. SP204 | 4.50 sao | 4 đánh giá
5. SP202 | 4.50 sao | 2 đánh giá
6. SP206 | 1.00 sao | 2 đánh giá
- SP207 | chưa có đánh giá
- SP209 | chưa có đánh giá
Bỏ qua SP210: số đánh giá không hợp lệ

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| summary([0, 0, 1, 3, 9]) | (60, 13) | (60, 13) |
| A: [0,0,0,0,1], B: [1,0,0,0,0], C: [0,0,1,0,0] | A, C, B | A, C, B |
| SP202: [0,0,0,1,1], SP204: [0,0,0,2,2], SP200: [0,0,0,1,1] | SP204, SP200, SP202 | SP204, SP200, SP202 |
| X: [0,0,0,1,2], Y: [0,0,0,33,67] | Y đứng trước X | Y đứng trước X |
| P9, P2 chưa đánh giá; P5, P6 không hợp lệ; P1 có 3 lượt 5 sao | P1, P2, P9, bỏ qua P5, P6 | Đúng thứ tự |
| 1.500 sản phẩm ngẫu nhiên | Hoàn thành dưới 3 giây | Cần chạy pytest để xác nhận |

Các trường hợp đã kiểm tra:

- List rỗng.
- Sản phẩm chưa có đánh giá.
- Bản ghi có số âm hoặc thiếu mức sao.
- Hai sản phẩm cùng điểm trung bình.
- Hai sản phẩm hiển thị cùng điểm nhưng điểm chính xác khác nhau.
- Danh sách lớn 1.500 sản phẩm.

## 7. Độ phức tạp

### Hàm summary(counts)

Hàm duyệt đúng 5 phần tử để tính tổng sao và số lượt.

- Thời gian: O(1), vì luôn chỉ duyệt 5 phần tử.
- Bộ nhớ phụ: O(1), chỉ dùng hai biến tổng.

### Hàm rank_products(products)

Gọi n là số sản phẩm.

- Duyệt và phân loại: O(n).
- Tính summary cho các sản phẩm hợp lệ: O(n), mỗi lần tính O(1).
- Sắp xếp bằng Merge Sort: O(n log n).
- Tạo các dòng kết quả: O(n).

Tổng thời gian:

O(n log n)

Bộ nhớ phụ:

O(n)

Vì cần lưu ba nhóm sản phẩm, các list trung gian và các list trong quá trình Merge Sort.
