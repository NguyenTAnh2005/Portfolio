<div align="center">

# 📦 Thư viện Frontend

Tài liệu liệt kê các thư viện chính được sử dụng trong dự án Frontend.

</div>

---

## 📋 Tổng quan

| Nhóm                | Thư viện             |
| ------------------- | -------------------- |
| 🎨 Styling & UI     | Tailwind CSS, Lucide |
| 🎬 Animation        | Framer Motion        |
| 🧭 Routing          | React Router         |
| 🗂️ State Management | Zustand              |
| 🌐 HTTP Client      | Axios                |
| 🛠️ Utilities        | clsx                 |
| 🔔 Notification     | React Toastify       |

---

<details>
<summary>🎨 Styling & UI</summary>

- **Tailwind CSS `v4.x`** — Framework CSS utility-first giúp xây dựng giao diện nhanh và nhất quán. Phiên bản 4.x hỗ trợ cấu hình CSS-first (không cần `tailwind.config.js` mặc định), container queries và hiệu năng build được cải thiện đáng kể.
- **Lucide** — Bộ icon SVG nhẹ, dễ tùy chỉnh kích thước và màu sắc. Hỗ trợ tree-shaking nên chỉ những icon được import mới được đưa vào bundle.

</details>

<details>
<summary>🎬 Animation</summary>

- **Framer Motion** — Thư viện animation cho React với API khai báo (declarative), hỗ trợ animation theo gesture, layout và transition mượt mà. Phù hợp cho hiệu ứng xuất hiện, chuyển trang, modal, dropdown.

</details>

<details>
<summary>🧭 Routing</summary>

- **React Router** — Thư viện routing chuẩn cho React, hỗ trợ nested routes, dynamic params, lazy loading và route guards.

</details>

<details>
<summary>🗂️ State Management</summary>

- **Zustand** — Thư viện quản lý state nhẹ, API đơn giản, không cần boilerplate như Redux. Không cần Provider bọc ngoài, hỗ trợ middleware (persist, devtools, immer) và tối ưu re-render nhờ selector-based.

</details>

<details>
<summary>🌐 HTTP Client</summary>

- **Axios** — HTTP client phổ biến với khả năng tạo instance riêng, cấu hình interceptors cho request/response, hỗ trợ cancel request và tự động parse JSON.

</details>

<details>
<summary>🛠️ Utilities</summary>

- **clsx** — Hàm tiện ích kết hợp class CSS có điều kiện — đặc biệt hữu ích khi làm việc với Tailwind. Thường dùng cùng `tailwind-merge` để tránh xung đột class.

</details>

<details>
<summary>🔔 Notification</summary>

- **React Toastify** — Thư viện hiển thị thông báo dạng toast (success, error, warning, info) với nhiều tùy chọn tùy biến về vị trí, thời gian tự đóng và giao diện.

</details>

---

## 📦 Cài đặt

```bash
# Styling & UI
npm install tailwindcss @tailwindcss/vite lucide-react

# Animation
npm install framer-motion

# Routing
npm install react-router-dom

# State & HTTP
npm install zustand axios

# Utilities & Toast
npm install clsx react-toastify
```
