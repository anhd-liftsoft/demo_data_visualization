**Cài đặt & Chạy (local)**

1. Tạo virtual environment và kích hoạt:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Cài dependencies:

```bash
pip install -r requirements.txt
```

3. Áp dụng migrations (nếu cần):

```bash
python manage.py migrate
```

4. Khởi động server phát triển:

```bash
python manage.py runserver
```

5. Mở trình duyệt và truy cập:

- Giao diện chart: http://127.0.0.1:8000/chart/
- API bảng dữ liệu (JSON): http://127.0.0.1:8000/api/table-data/
