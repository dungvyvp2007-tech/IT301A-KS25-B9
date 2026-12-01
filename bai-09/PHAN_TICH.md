1. Phân tích Input / Output
parse_hour(text)

Input: text (str).

Output trường hợp thường: int trong khoảng 0..23 (ví dụ "20:15" -> 20).

Output theo bẫy:

Bẫy 1 (thừa khoảng trắng, ví dụ " 09:05 "): int 9.

Bẫy 2 (sai định dạng / ngoài khoảng, ví dụ "24:10", "07:60", "9:05", "ab:cd", "" hoặc không phải str): None.

count_by_hour(times)

Input: times (iterable/list các chuỗi thời điểm str).

Output trường hợp thường: Tuple (counts, invalid_count) gồm counts (list 24 số nguyên int, chỉ số 0..23) và invalid_count (int, số dòng lỗi).

Output theo bẫy:

Bẫy 1 & 2: đếm đúng giờ hợp lệ vào counts[h], cộng 1 vào invalid_count với mỗi dòng lỗi.

Bẫy 5 (danh sách rỗng hoặc toàn lỗi): counts toàn 0, invalid_count là 0 (nếu rỗng) hoặc tổng số dòng lỗi.

peak_hour_message(times)

Input: times (iterable/list các chuỗi thời điểm str).

Output trường hợp thường: str dạng "Giờ cao điểm: HH:00 - HH:59 (X đơn). Bỏ qua Y dòng lỗi.".

Output theo bẫy:

Bẫy 3 (bằng số đơn cao nhất): chọn giờ h nhỏ hơn (sớm hơn).

Bẫy 4 (giờ 1 chữ số): định dạng 2 chữ số bằng f"{h:02d}" (00:00 - 00:59, 08:00 - 08:59).

Bẫy 5 (không có đơn hợp lệ): "Chưa có đơn hàng hợp lệ. Bỏ qua Y dòng lỗi.".

2. Thiết kế giải pháp (24 ô đếm)
Vì sao 24 ô đếm là đủ: Bài toán chỉ hỏi số lượng đơn theo giờ tròn (0..23) để tìm giờ có nhiều đơn nhất, không cần biết chi tiết phút hay thứ tự từng đơn. Một list counts gồm 24 phần tử lưu tổng số đơn của từng giờ h (0..23) là đủ thông tin.

24 ô đếm sau kịch bản chạy thử (["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", ...] với 3 đơn giờ 20 và 3 dòng lỗi):

Chỉ số 20: 3 (các ô khác đều bằng 0).
3. Các bước kiểm tra trong parse_hour(text)
Kiểm tra isinstance(text, str); nếu không phải str, trả về None.

Cắt khoảng trắng hai đầu: s = text.strip().

Kiểm tra len(s) == 5 và s[2] == ":".

Kiểm tra phần giờ s[:2].isdigit() và phần phút s[3:].isdigit().

Ép kiểu hour = int(s[:2]) và minute = int(s[3:]).

Kiểm tra 0 <= hour <= 23 và 0 <= minute <= 59; thỏa mãn thì trả về hour, ngược lại trả về None.

Vì sao kiểm tra độ dài và dấu : trước int(): Tránh lỗi ValueError khi chuỗi chứa ký tự không phải số hoặc thiếu/thừa phần giờ/phút, và ngăn các trường hợp lách qua int() như chuỗi số có dấu +/- ("+1:05", "-1:05") hay khoảng trắng bên trong.

4. Mã giả cho peak_hour_message(times)
Plaintext
Hàm peak_hour_message(times):
    counts, invalid_count <- count_by_hour(times)
    best_hour <- -1
    max_count <- 0

    Với h từ 0 đến 23:
        # Dùng '>' (không dùng '>=') để giữ giờ sớm hơn khi bằng số đơn
        Nếu counts[h] > max_count:
            max_count <- counts[h]
            best_hour <- h

    Nếu best_hour == -1 hoặc max_count == 0:
        Trả về "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."

    hh <- định dạng best_hour thành 2 chữ số (00..23)
    Trả về "Giờ cao điểm: " + hh + ":00 - " + hh + ":59 (" + max_count + " đơn). Bỏ qua " + invalid_count + " dòng lỗi."
Chỗ bảo đảm chọn khung giờ sớm hơn khi bằng nhau: Duyệt h tăng dần từ 0 đến 23 và chỉ cập nhật best_hour khi counts[h] > max_count (nghiêm ngặt lớn hơn). Khi hai giờ có cùng số đơn cao nhất, giờ xuất hiện trước (sớm hơn) đã được ghi nhận và không bị ghi đè.

5. Mở rộng khung giờ vắng nhất (trong các giờ có ít nhất 1 đơn)
Cần thêm gì: Duyệt thêm qua 0..23 để tìm min_hour có counts[h] > 0 với counts[h] < min_count (dùng < để giữ giờ sớm hơn khi bằng nhau), rồi ghép thêm thông tin giờ vắng nhất vào chuỗi thông báo.

Độ phức tạp có thay đổi không: Không đổi. Vòng lặp quét 24 ô là hằng số thời gian O(1) và không cấp phát thêm bộ nhớ phụ theo n.

6. Độ phức tạp & So sánh với lưu danh sách và sắp xếpHàm / Phương phápThời gian (Big-O)Bộ nhớ phụ (Big-O)parse_hour(text)O(1)O(1)count_by_hour(times)O(n)O(1)peak_hour_message(times)O(n)O(1)Lưu tất cả giờ vào list rồi sắp xếpO(n log n)O(n)So sánh: Cách 24 ô đếm chỉ duyệt một lượt qua n phần tử (O(n)) và giữ cố định 24 biến đếm (O(1)), nhanh hơn và tiết kiệm bộ nhớ hơn nhiều so với lưu toàn bộ giờ (O(n)) rồi sắp xếp (O(n log n)) khi có hàng trăm nghìn đơn.