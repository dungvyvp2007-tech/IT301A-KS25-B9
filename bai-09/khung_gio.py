def parse_hour(text):
    # Trả về giờ (0..23) nếu chuỗi hợp lệ dạng "HH:MM" sau khi strip(), ngược lại trả về None.
    if not isinstance(text, str):
        return None
    cleaned = text.strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        return None
    hour_part = cleaned[:2]
    minute_part = cleaned[3:]
    if not (hour_part.isdigit() and minute_part.isdigit()):
        return None
    hour = int(hour_part)
    minute = int(minute_part)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None
    return hour


def count_by_hour(times):
    # Chỉ dùng 24 ô đếm (O(1) bộ nhớ phụ) và duyệt một lần qua dữ liệu (O(n) thời gian).
    counts = [0] * 24
    invalid_count = 0
    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1
    return counts, invalid_count


def peak_hour_message(times):
    # Tìm giờ có nhiều đơn nhất trong 24 ô (O(1)); dùng '>' để ưu tiên khung giờ sớm hơn.
    counts, invalid_count = count_by_hour(times)
    best_hour = -1
    max_orders = 0
    for hour in range(24):
        if counts[hour] > max_orders:
            max_orders = counts[hour]
            best_hour = hour

    if best_hour == -1 or max_orders == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    hh = f"{best_hour:02d}"
    return f"Giờ cao điểm: {hh}:00 - {hh}:59 ({max_orders} đơn). Bỏ qua {invalid_count} dòng lỗi."


if __name__ == "__main__":
    sample_times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "abc"]
    counts_sample, invalid_sample = count_by_hour(sample_times)

    print(f'parse_hour(" 09:05 "): {parse_hour(" 09:05 ")} | parse_hour("24:10"): {parse_hour("24:10")}')
    print(f"Số đơn lúc 20 giờ: {counts_sample[20]} | số dòng lỗi: {invalid_sample}")
    print(peak_hour_message(sample_times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "12:00", "00:45", "12:30"]))
    print(peak_hour_message(["25:00", "99:99"]))
    print(peak_hour_message([]))