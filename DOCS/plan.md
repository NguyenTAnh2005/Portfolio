## 0. Setup

- Chạy docker 3 service BE, DB, FE
- Vẫn dùng venv và node modules bình thường vì cần code
- Các thư viện cần thiết cho FE và BE
  (Hủy bỏ, setup database docker trước, sử dụng mkcert tạm cho local. Docker hóa BE, FE sẽ làm sau cùng.)

## 1. Setup BE, FE

Chỉ làm những thứ mà Auth chắc chắn cần dùng.

- **BE:** config đọc env → kết nối DB → `AppResponse` + `AppException` + exception handler → CORS → `GET /health` có ping DB. Handler nên bắt cả lỗi validation và HTTPException của framework, để mọi lỗi cùng một format.
- **FE:** tạo một axios instance đọc base URL từ env.
- **Xong khi:** FE gọi được `/health` và nhận đúng format response chung.

## 2. Auth (E2E)

- **DB:** setup Alembic ngay ở đây (trước bạn định để sau), rồi tạo bảng user, refresh token và seed admin.
- **BE:** password → JWT → refresh token → repository → service → router (login, refresh, logout, me). Test bằng Swagger trước.
- **FE:** Zustand store → interceptor → trang login → protected route. Interceptor lấy token qua `getState()`, nên không cần `tokenManager` nữa.
- **Xong khi:** login, access token hết hạn tự refresh, logout và dùng lại token cũ bị chặn đều chạy đúng.

## 3. Module Client

Làm từng module trọn vẹn: model → migration → seed → GET public → UI. Thứ tự gợi ý: **Info → Timeline → Project → Achievement**. Đừng tạo model cho cả 4 cùng lúc.

## 4. Module Admin

Làm layout admin một lần, sau đó CRUD từng module theo đúng thứ tự trên. Upload ảnh (Cloudinary) đến lúc này mới thêm, nhớ xử lý xóa ảnh cũ khi cập nhật.

## Nên chốt trước khi làm Auth

Trước đó bạn nói không cần giữ đăng nhập khi reload. Nếu vậy, refresh token chỉ còn để gia hạn phiên trong lúc đang mở trang. Còn nếu muốn F5 không bị văng ra, chỉ cần gọi `/refresh` một lần khi app khởi động, không phải lưu token vào localStorage.
