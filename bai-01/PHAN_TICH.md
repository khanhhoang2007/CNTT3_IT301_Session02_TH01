# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ |
|---|---|---|---|
| 1 xem danh sách |không có |mỗi đơn một dòng, rồi Tổng: <n> đơn,thu hộ <tổng> |
| 2thêm đơn |mã,ng nhận, quận, tiền |đã thêm đơn <MÃ> .hiện có <n>đơn |
| 3 tra cứu|mã đơn |tìm thấy : <đơn> (đã so sánh k mã) |
| 4đếm theo quận |tên quận |quận <tên> có <k> đơn |.
| 5 thoát |không có |đã lưu ca làm viecj, tạm biệt và dừng |

các bẫy :
-thêm đơn sai (mã trống, mã trùng cả kể gh1001, ng nhận trống, tiền-5000/12.5/abc):in lỗi:<THÔNG BÁO>, danh sách giữ nguyên
-tra cứu: gh1003 vẫn tìm thấy GH1003, mã kh có thì in ra không tìm thấy <mã> (đã so sánh n mã)
-menu sai (abc,7,2.5,Enter) : in ra lựa chọn k hợp lệ, vui lòng nhập số từ 1 đến 5, rồi hỏi lại, không dừng

## 2. Luồng chương trình

    orders = make_orders()
    lặp mãi:
        in menu, đọc lựa chọn
        "1": in các đơn + dòng Tổng
        "2": đọc 4 ô, thử add_order; lỗi ValueError thì in "Lỗi: ..."
        "3": find_order, in kết quả + số lần so sánh
        "4": count_by_district, in kết quả
        "5": in lời chào, thoát
        còn lại: in "Lựa chọn không hợp lệ..."


## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu |GH1001 |1 |
| Mã ở cuối |GH1005 | 5|
| Mã không có |GH9999 | 5|

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
|1,xem danh sách+tổng |O(n) |phải duyệ qua cả n đơn một lần để in từng dòng và cộng teienf thu hộ |
|2,thêm đơn |0(n) |duyej qua các đơn hiện có để kiểm tra mã trùng |
|3,tra cứu |0(n) |tìm tuần tự từ đầu |
|4,đếm theo quận |0(n) |xét quận của từng đơn để đếm |
