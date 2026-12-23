# Quy ước Git

## 1. Branch và commit khác nhau thế nào

|                 | Branch                     | Commit                    |
| --------------- | -------------------------- | ------------------------- |
| Trả lời câu hỏi | Mình **đang làm việc gì**? | Mình **vừa thay đổi gì**? |
| Phạm vi         | Cả một task                | Một bước trong task       |
| Số lượng        | 1 cho mỗi task             | Nhiều trong 1 branch      |
| Tuổi thọ        | Xoá sau khi merge          | Nằm trong lịch sử         |
| Format          | `type/scope-mo-ta`         | `type(scope): mô tả`      |

`type` của branch là **mục đích chính** của task. `type` của commit là **loại của riêng thay đổi đó**, nên có thể khác type của branch.

Ví dụ:

```
Branch: feat/be-auth
  chore(be): add pyjwt and argon2 dependencies
  feat(be): add password hashing
  feat(be): add login endpoint
  fix(be): return 401 on wrong password
  docs: note refresh token flow
```

## 2. Type

| Type       | Dùng khi                                   |
| ---------- | ------------------------------------------ |
| `feat`     | Thêm chức năng                             |
| `fix`      | Sửa lỗi                                    |
| `refactor` | Đổi cấu trúc code, hành vi giữ nguyên      |
| `chore`    | Việc phụ trợ: dependency, config, dọn file |
| `docs`     | Chỉ sửa tài liệu                           |

## 3. Scope

| Scope   | Phần                    |
| ------- | ----------------------- |
| `fe`    | `FRONTEND/`             |
| `be`    | `BACKEND/`              |
| `db`    | Model, migration        |
| `infra` | Docker, compose, deploy |

Thay đổi chung cho cả repo thì bỏ scope: `chore: update gitignore`.

## 4. Cách viết

- Commit: mô tả bằng tiếng Anh, bắt đầu bằng động từ (`add`, `fix`, `remove`), không chấm cuối câu.
- Branch: chữ thường, nối bằng `-`, ngắn gọn.
- Mỗi commit làm một việc, code sau commit vẫn chạy được.
- `main` luôn chạy được, mỗi task tách một branch từ `main`.
