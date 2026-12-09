# Lab 05 — Git Flow và Code Review

Ứng dụng Python quản lý danh sách sinh viên bằng dữ liệu mẫu trong bộ nhớ. Chương trình hiển thị danh sách, kiểm tra trùng mã khi thêm và tìm theo mã hoặc tên.

## Chạy ứng dụng

Yêu cầu Python 3.10 trở lên. Chạy tại thư mục gốc.

```powershell
python -X utf8 src/main.py
python -m unittest discover -s tests -v
```

## Thực hành Git Flow với nhóm hai người

- Dùng `main` cho bản ổn định và `develop` cho tích hợp. Hai thành viên dùng tài khoản riêng và clone repo public theo đề.
- Mỗi người tạo feature branch từ `develop`. Người còn lại đọc diff, chạy thử và ghi nhận phản hồi thực tế trên Pull Request. Dùng `develop` làm nhánh đích cho cả hai PR.
- Để thực hành xung đột, hai thành viên cùng sửa một đoạn README trên hai nhánh khác nhau. Sau khi nhánh thứ nhất vào `develop`, đồng bộ nhánh còn lại, đọc hai phiên bản và giải quyết xung đột theo nội dung đã thống nhất. Chạy lại kiểm thử trước khi merge vào `main`.
- Dùng `git log --oneline --graph --all` và `git branch -a` để giải thích lịch sử. Đối chiếu trạng thái PR và nhận xét trực tiếp trên GitHub.

## Bàn giao

Mã và kiểm thử local có thể dùng độc lập. Nhóm cần bổ sung tên nhóm, lịch sử PR đã merge, review thật và ảnh trước/sau khi giải quyết xung đột. ZIP theo đề có dạng `Lab5_NhomX_HoTenA_HoTenB.zip`, chứa README, .gitignore và thư mục ảnh của nhóm.
