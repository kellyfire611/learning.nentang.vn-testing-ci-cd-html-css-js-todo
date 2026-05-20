# Tổng quan khóa thực hành

## Mục tiêu

Sau chuỗi buổi thực hành, học viên sẽ hiểu cách xây dựng một ứng dụng TODO List nhỏ và đưa ứng dụng đó vào quy trình kiểm thử tự động trong CI/CD.

Học viên sẽ đạt được:

- Biết tách logic JavaScript để dễ kiểm thử.
- Biết viết unit test bằng Vitest.
- Biết viết E2E test bằng Playwright.
- Biết dùng `data-testid` để test giao diện ổn định hơn.
- Biết cấu hình GitHub Actions để chạy test tự động khi push code.
- Biết dùng AI để sinh test case, review code và cải thiện quy trình kiểm thử.

## Bức tranh tổng quan

Luồng thực hành:

```text
Viết app TODO
-> Tách logic nghiệp vụ
-> Viết unit test
-> Viết E2E test
-> Đưa test vào GitHub Actions
-> Dùng AI để mở rộng test và review code
```

App TODO là ví dụ nhỏ nhưng có đủ các bài toán thường gặp trong kiểm thử frontend:

- Nhập dữ liệu từ người dùng
- Validate dữ liệu rỗng
- Render danh sách
- Cập nhật trạng thái
- Sửa, xoá dữ liệu
- Lọc dữ liệu
- Lưu và đọc dữ liệu từ `localStorage`

## Học viên cần chuẩn bị

Tài khoản:

- GitHub account
- Tài khoản AI assistant, ví dụ ChatGPT, GitHub Copilot hoặc công cụ tương đương

Phần mềm:

- Node.js 22
- npm
- Git
- Visual Studio Code
- Trình duyệt Chrome, Edge hoặc Chromium

VS Code extensions gợi ý:

- ESLint
- Playwright Test for VS Code
- GitHub Actions

Kiến thức nền:

- HTML, CSS, JavaScript cơ bản
- Biết dùng terminal ở mức cơ bản
- Biết commit và push code lên GitHub

## Kết quả cuối khóa

Học viên có một repo hoàn chỉnh gồm:

- App TODO chạy trên browser
- Unit test cho logic TODO
- E2E test cho hành vi người dùng
- GitHub Actions workflow chạy test tự động
- Checklist và prompt mẫu để dùng AI trong kiểm thử
