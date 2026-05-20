# Buổi 1: Khởi động project

## Mục tiêu buổi học

- Hiểu cấu trúc project.
- Cài dependency.
- Chạy app bằng Vite.
- Nhận biết các thành phần chính trong repo.

## Bước 1: Clone hoặc mở project

Nếu đã có repo trên máy:

```bash
cd ai-cicd-html-js-todo
```

Nếu lấy từ GitHub:

```bash
git clone <repository-url>
cd ai-cicd-html-js-todo
```

## Bước 2: Cài dependencies

```bash
npm install
```

Giải thích:

- `vite`: chạy dev server cho app HTML/CSS/JS.
- `vitest`: chạy unit test.
- `@playwright/test`: chạy E2E test trên trình duyệt.

## Bước 3: Chạy app

```bash
npm run dev
```

Mở:

```text
http://127.0.0.1:5173
```

## Bước 4: Quan sát cấu trúc

Các file quan trọng:

- `src/index.html`: khung HTML và `data-testid`
- `src/css/style.css`: giao diện responsive
- `src/js/app.js`: kết nối UI với logic
- `src/js/todo.service.js`: logic nghiệp vụ TODO
- `src/js/storage.js`: đọc ghi `localStorage`
- `tests/unit/todo.service.test.js`: unit test
- `tests/e2e/todo.spec.js`: E2E test
- `.github/workflows/ci.yml`: CI workflow

## Bài tập tại lớp

1. Chạy app và thêm 3 todo.
2. Reload browser và kiểm tra dữ liệu còn hay mất.
3. Mở DevTools, xem dữ liệu trong Application > Local Storage.
4. Thay đổi tiêu đề trang trong `src/index.html`.
