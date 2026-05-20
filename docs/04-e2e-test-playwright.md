# Buổi 4: E2E test với Playwright

## Mục tiêu buổi học

- Hiểu E2E test là gì.
- Biết cách Playwright thao tác với browser thật.
- Viết test theo hành vi người dùng.
- Hiểu vai trò của `data-testid`.

## Bước 1: Cài browser cho Playwright

```bash
npx playwright install
```

## Bước 2: Chạy E2E test

```bash
npm run test:e2e
```

Playwright sẽ tự khởi động Vite dev server theo cấu hình trong `playwright.config.js`.

## Bước 3: Đọc file E2E test

Mở `tests/e2e/todo.spec.js`.

Các luồng đang được test:

- Thêm todo mới.
- Không thể thêm todo rỗng.
- Đánh dấu todo hoàn thành.
- Xoá todo.
- Sửa tên todo.
- Lọc todo đã hoàn thành.
- Dữ liệu còn sau khi reload.

## Bước 4: Vì sao dùng data-testid

Ví dụ:

```js
page.getByTestId('todo-input')
```

Lợi ích:

- Test ít bị hỏng khi đổi CSS class.
- Test không phụ thuộc quá nhiều vào layout.
- Intent của test rõ ràng hơn.

## Bước 5: Xem report khi test fail

Nếu test fail, chạy:

```bash
npx playwright show-report
```

Thảo luận:

- Test fail ở bước nào?
- Browser đang ở trạng thái nào?
- Screenshot hoặc trace cho biết điều gì?

## Bài tập tại lớp

1. Viết E2E test cho filter `Chưa hoàn thành`.
2. Viết E2E test khi sửa todo thành tên rỗng.
3. Cố tình đổi `data-testid` trong HTML và quan sát test fail.
4. Dùng AI đề xuất thêm E2E scenario cho app.
