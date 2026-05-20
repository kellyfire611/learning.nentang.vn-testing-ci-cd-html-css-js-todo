# Buổi 2: Xây dựng TODO app

## Mục tiêu buổi học

- Hiểu cách tổ chức JavaScript thuần.
- Hiểu cách tách logic nghiệp vụ khỏi DOM.
- Hoàn thiện các chức năng TODO chính.

## Bước 1: Đọc HTML

Mở `src/index.html` và quan sát:

- Form nhập todo mới.
- Nhóm nút filter.
- Khu vực hiển thị số lượng todo chưa hoàn thành.
- Danh sách todo.
- Các `data-testid` phục vụ E2E test.

## Bước 2: Đọc logic nghiệp vụ

Mở `src/js/todo.service.js`.

Các hàm chính:

- `createTodo(title)`
- `toggleTodo(todos, todoId)`
- `updateTodoTitle(todos, todoId, title)`
- `deleteTodo(todos, todoId)`
- `filterTodos(todos, filter)`
- `countActiveTodos(todos)`

Điểm cần nhấn mạnh khi giảng:

- Hàm nghiệp vụ không phụ thuộc DOM.
- Hàm nhận input và trả output rõ ràng.
- Cách này giúp unit test đơn giản hơn.

## Bước 3: Đọc logic giao diện

Mở `src/js/app.js`.

Luồng chính:

```text
Người dùng thao tác UI
-> app.js gọi todo.service.js
-> cập nhật mảng todos
-> lưu localStorage
-> render lại giao diện
```

## Bước 4: Kiểm tra chức năng

Thực hành trên browser:

1. Thêm todo hợp lệ.
2. Thêm todo rỗng.
3. Đánh dấu hoàn thành.
4. Sửa tên todo.
5. Xoá todo.
6. Lọc todo theo trạng thái.
7. Reload browser.

## Bài tập tại lớp

1. Thêm một todo có nhiều khoảng trắng đầu cuối và quan sát kết quả.
2. Thử sửa todo thành chuỗi rỗng.
3. Thêm chức năng hiển thị tổng số todo.
4. Tách hàm format text đếm todo nếu muốn viết test riêng.
