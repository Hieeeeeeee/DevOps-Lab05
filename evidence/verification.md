# Kết quả kiểm tra thực tế

Kiểm thử local trong lượt triển khai ngày 09/12/2026.

Python chạy demo 4 sinh viên mẫu và tìm được SV004. unittest qua 3/3. PR, review và xử lý conflict của nhóm chưa diễn ra.

## Kiểm tra lại từ commit

Trích xuất commit `088f357` bằng `git archive` vào thư mục tạm. Từ bản trích xuất, `python -X utf8 src/main.py` chạy được và `python -X utf8 -m unittest discover -s tests -v` cho kết quả 3/3. Kết quả không phụ thuộc vào file chưa commit trong workspace.

Clone từ GitHub vào thư mục tạm riêng thành công. Lệnh `git pull --ff-only` trả về `Already up to date` và ba bài kiểm thử vẫn qua. Tại thời điểm kiểm tra, GitHub trả về hai nhánh `main` và `develop`, cùng trỏ đến `088f357`. API liệt kê hai commit trên `main` và không có Pull Request. Nhánh tính năng, review và xử lý xung đột cần thực hiện cùng thành viên thứ hai theo đề.
