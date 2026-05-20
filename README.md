# ai-cicd-html-js-todo

Project mẫu TODO List dùng HTML, CSS, JavaScript thuần để giảng dạy khóa học **Kiểm thử thông minh với AI trong quy trình CI/CD**.

Repo giúp học viên đi từ một ứng dụng web nhỏ đến quy trình kiểm thử tự động gồm unit test, E2E test và GitHub Actions.

## Công nghệ sử dụng

- HTML, CSS, JavaScript thuần
- Vite để chạy local dev server
- Vitest để viết unit test
- Playwright để viết E2E test
- GitHub Actions để chạy kiểm thử tự động khi push code

## Cài đặt

```bash
npm install
```

## Chạy app local

```bash
npm run dev
```

Mở trình duyệt tại địa chỉ Vite hiển thị, mặc định là:

```text
http://127.0.0.1:5173
```

## Chạy unit test

```bash
npm run test
```

Unit test nằm trong thư mục `tests/unit` và tập trung kiểm thử logic ở `src/js/todo.service.js`.

## Chạy E2E test

Cài browser cho Playwright nếu máy chưa có:

```bash
npx playwright install
```

Chạy E2E test:

```bash
npm run test:e2e
```

E2E test nằm trong thư mục `tests/e2e` và kiểm thử hành vi thật trên trình duyệt.

## Xem GitHub Actions

1. Push source code lên GitHub.
2. Mở repository trên GitHub.
3. Chọn tab **Actions**.
4. Chọn workflow **CI**.
5. Xem kết quả từng bước: install dependencies, unit test, cài Playwright browsers, E2E test.

## Cấu trúc thư mục

```text
.
├── .github/workflows/ci.yml
├── src
│   ├── index.html
│   ├── css/style.css
│   └── js
│       ├── app.js
│       ├── storage.js
│       └── todo.service.js
├── tests
│   ├── e2e/todo.spec.js
│   └── unit/todo.service.test.js
├── playwright.config.js
├── vite.config.js
└── package.json
```

## Bài tập cho học viên

1. Thêm nút xoá tất cả công việc đã hoàn thành.
2. Thêm ngày tạo công việc lên giao diện.
3. Thêm xác nhận trước khi xoá todo.
4. Thêm filter tìm kiếm theo tên công việc.
5. Viết thêm unit test cho `deleteTodo`.
6. Viết thêm E2E test cho luồng sửa todo với tên rỗng.
7. Cố tình tạo bug trong `toggleTodo`, chạy test và phân tích lỗi.
8. Cấu hình GitHub Actions chỉ chạy khi push vào nhánh `main`.

## Bài tập dùng AI

1. Yêu cầu AI sinh thêm test case cho các rủi ro còn thiếu.
2. Yêu cầu AI review `todo.service.js` theo góc nhìn bug và edge case.
3. Yêu cầu AI giải thích vì sao E2E test nên dùng `data-testid`.
4. Yêu cầu AI tạo checklist review trước khi merge Pull Request.
5. Yêu cầu AI đề xuất cải tiến CI để cache dependency và upload report.

## Tài liệu học theo buổi

Xem thư mục `docs`:

- `docs/00-tong-quan.md`: bức tranh tổng quan, mục tiêu và phần chuẩn bị
- `docs/01-khoi-dong-project.md`: tạo project, chạy app với Vite
- `docs/02-xay-dung-todo-app.md`: xây dựng chức năng TODO
- `docs/03-unit-test-vitest.md`: viết unit test với Vitest
- `docs/04-e2e-test-playwright.md`: viết E2E test với Playwright
- `docs/05-ci-github-actions.md`: tự động hóa kiểm thử bằng GitHub Actions
- `docs/06-thuc-hanh-ai-testing.md`: dùng AI để sinh test và review code
- `docs/07-tai-lieu-excel-pptx.md`: hướng dẫn dùng workbook test case và slide PPTX

## Tài liệu Excel và PPTX

- `docs/test-cases-todo-cicd.xlsx`: bộ test case dạng Excel gồm traceability, functional test, unit test, E2E test, CI/CD test, checklist, bug template và prompt AI.
- `docs/slides-todo-testing-cicd.pptx`: slide lý thuyết và thực hành theo từng buổi.

Nếu cần cập nhật lại 2 file Office, chạy:

```bash
python scripts/generate_training_assets.py
```
