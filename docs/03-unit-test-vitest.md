# Buổi 3: Unit test với Vitest

## Mục tiêu buổi học

- Hiểu unit test là gì.
- Viết test cho logic JavaScript thuần.
- Chạy test local.
- Phân biệt test logic và test UI.

## Bước 1: Chạy unit test

```bash
npm run test
```

Kết quả mong đợi: tất cả test trong `tests/unit/todo.service.test.js` đều pass.

## Bước 2: Đọc test createTodo

Test cần kiểm tra:

- Todo có `id`.
- Todo có `title` đã được trim.
- Todo có `completed: false`.
- Todo có `createdAt`.

## Bước 3: Đọc test validate title rỗng

`createTodo('   ')` phải throw error.

Đây là ví dụ về negative test: kiểm tra hệ thống từ chối dữ liệu không hợp lệ.

## Bước 4: Đọc test toggle, update, filter, count

Các nhóm test đang có:

- `toggleTodo` đổi trạng thái completed.
- `updateTodoTitle` cập nhật tên công việc.
- `updateTodoTitle` không cho tên rỗng.
- `filterTodos` lọc `all`, `active`, `completed`.
- `countActiveTodos` đếm todo chưa hoàn thành.

## Bước 5: Cố tình tạo bug

Ví dụ sửa tạm trong `todo.service.js`:

```js
completed: true
```

Sau đó chạy:

```bash
npm run test
```

Thảo luận:

- Test nào fail?
- Thông báo lỗi nói gì?
- Bug này nếu không có test sẽ ảnh hưởng UI như thế nào?

## Bài tập tại lớp

1. Viết unit test cho `deleteTodo`.
2. Viết test khi `filterTodos` nhận filter không hợp lệ.
3. Dùng AI sinh thêm 5 test case cho `todo.service.js`.
4. Review lại test AI sinh ra: test nào hữu ích, test nào trùng lặp?
