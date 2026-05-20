# Buổi 5: CI với GitHub Actions

## Mục tiêu buổi học

- Hiểu CI là gì.
- Biết cấu hình GitHub Actions để chạy test tự động.
- Biết đọc log khi pipeline fail.

## Bước 1: Đọc workflow

Mở `.github/workflows/ci.yml`.

Workflow hiện tại:

```text
push hoặc pull_request
-> checkout source code
-> setup Node.js 22
-> npm install
-> npm run test
-> npx playwright install --with-deps
-> npm run test:e2e
```

## Bước 2: Push code lên GitHub

```bash
git add .
git commit -m "Create AI CI/CD TODO sample project"
git push
```

## Bước 3: Xem pipeline

1. Mở repository trên GitHub.
2. Vào tab **Actions**.
3. Chọn workflow **CI**.
4. Mở job `test`.
5. Xem log từng step.

## Bước 4: Thực hành tạo lỗi

Ví dụ sửa test để kỳ vọng sai:

```js
await expect(page.getByTestId('active-count')).toHaveText('999 công việc chưa hoàn thành');
```

Push code và xem CI fail.

## Bước 5: Sửa lỗi và chạy lại

1. Sửa lại test.
2. Commit và push.
3. Quan sát CI pass.

## Bài tập tại lớp

1. Thêm bước `npm run build` vào workflow.
2. Cấu hình workflow chỉ chạy trên nhánh `main`.
3. Dùng cache npm để tăng tốc CI.
4. Upload Playwright report khi E2E test fail.
