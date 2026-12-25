<div align="center">

# 📦 Thư viện Backend

Tài liệu liệt kê các thư viện chính được sử dụng trong dự án Backend.

</div>

---

## 📋 Tổng quan

| Nhóm                               | Thư viện                             |
| ---------------------------------- | ------------------------------------ |
| 🚀 Web Framework & ASGI Server     | FastAPI, Uvicorn                     |
| 🗄️ Database & ORM                  | SQLAlchemy, psycopg2-binary, Alembic |
| ✅ Data Validation & Configuration | pydantic-settings, email-validator   |
| 🔐 Authentication & Security       | PyJWT, argon2-cffi                   |
| 🌐 HTTP Client & File Upload       | httpx, python-multipart              |
| ☁️ Cloud Storage                   | Cloudinary                           |

---

<details>
<summary>🚀 Web Framework & ASGI Server</summary>

- **FastAPI** — Framework hiệu năng cao để xây dựng RESTful API với Python, hỗ trợ async/await, tự động sinh tài liệu Swagger/OpenAPI và validation dựa trên type hints.
- **Uvicorn** — ASGI server nhẹ, hiệu năng cao dùng để chạy ứng dụng FastAPI. Hỗ trợ HTTP/1.1, WebSocket và cơ chế reload trong quá trình phát triển.

</details>

<details>
<summary>🗄️ Database & ORM</summary>

- **SQLAlchemy** — ORM mạnh mẽ cho Python, hỗ trợ làm việc với cơ sở dữ liệu quan hệ thông qua model và query builder. Phiên bản 2.0 cải thiện hiệu năng và hỗ trợ async.
- **psycopg2-binary** — PostgreSQL driver kết nối Python với PostgreSQL — thành phần bắt buộc để SQLAlchemy có thể giao tiếp với database.
- **Alembic** — Công cụ quản lý migration cho SQLAlchemy, cho phép theo dõi và áp dụng các thay đổi cấu trúc database theo phiên bản.

</details>

<details>
<summary>✅ Data Validation & Configuration</summary>

- **pydantic-settings** — Quản lý cấu hình ứng dụng từ environment variables (`.env`) với khả năng validate kiểu dữ liệu tự động, tách biệt cấu hình khỏi code.
- **email-validator** — Kiểm tra tính hợp lệ của địa chỉ email — thường dùng kết hợp với Pydantic cho các schema liên quan đến user.

</details>

<details>
<summary>🔐 Authentication & Security</summary>

- **PyJWT** — Tạo và xác thực JSON Web Token (JWT) — dùng cho cơ chế xác thực stateless trong API.
- **argon2-cffi** — Hỗ trợ thuật toán mã hóa và bảo vệ mật khẩu bằng Argon2 — hiện được xem là tiêu chuẩn an toàn nhất cho việc hash mật khẩu.
- **pwdlib** — Thư viện hash mật khẩu hiện đại cho Python, ra đời nhằm thay thế `passlib`. Hỗ trợ các thuật toán an toàn như Argon2 và Bcrypt.

</details>

<details>
<summary>🌐 HTTP Client & File Upload</summary>

- **httpx** — HTTP client hiện đại hỗ trợ cả đồng bộ và bất đồng bộ, dùng để gửi request đến các API bên ngoài. Là lựa chọn thay thế cho `requests` khi cần async.
- **python-multipart** — Xử lý dữ liệu `multipart/form-data` — bắt buộc để FastAPI có thể nhận file upload từ client.

</details>

<details>
<summary>☁️ Cloud Storage</summary>

- **Cloudinary** — SDK chính thức để upload, lưu trữ, tối ưu và quản lý hình ảnh/video trên nền tảng Cloudinary.

</details>

---
