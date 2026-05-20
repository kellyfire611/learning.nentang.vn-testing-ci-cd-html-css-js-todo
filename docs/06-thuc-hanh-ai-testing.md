# Buổi 6: Dùng AI để hỗ trợ kiểm thử

## Mục tiêu buổi học

- Biết dùng AI để sinh test case.
- Biết dùng AI để review code.
- Biết kiểm chứng kết quả AI bằng test thật.
- Biết tránh phụ thuộc mù quáng vào AI.

## Bước 1: Dùng AI sinh unit test

Prompt mẫu:

```text
Bạn là senior QA automation engineer.
Hãy đọc file todo.service.js và đề xuất thêm test case Vitest còn thiếu.
Ưu tiên edge case, negative case và test có giá trị cao.
Không viết test trùng lặp với test hiện có.
```

Việc cần làm sau khi AI trả lời:

- Chọn test case có giá trị.
- Loại bỏ test trùng lặp.
- Tự chạy `npm run test`.

## Bước 2: Dùng AI sinh E2E test

Prompt mẫu:

```text
Hãy đề xuất E2E test Playwright cho TODO app.
App có thêm, sửa, xoá, toggle completed, filter và localStorage.
Hãy ưu tiên luồng người dùng thật và nêu rõ data-testid cần dùng.
```

Sau đó học viên chọn 1 scenario và tự viết test.

## Bước 3: Dùng AI review code

Prompt mẫu:

```text
Hãy review code JavaScript TODO app dưới góc nhìn bug, edge case,
khả năng test và khả năng bảo trì. Trả lời theo thứ tự mức độ nghiêm trọng.
```

Khi nhận review từ AI:

- Không áp dụng ngay mọi đề xuất.
- Kiểm tra đề xuất có đúng với scope project không.
- Viết hoặc cập nhật test trước khi sửa logic quan trọng.

## Bước 4: Dùng AI giải thích lỗi CI

Prompt mẫu:

```text
Đây là log GitHub Actions bị fail.
Hãy phân tích nguyên nhân, chỉ ra dòng quan trọng và đề xuất cách sửa.
```

Học viên cần paste log liên quan, không paste toàn bộ log quá dài.

## Bài tập cuối buổi

1. Dùng AI sinh 5 unit test case mới.
2. Chọn 2 test case tốt nhất và implement.
3. Dùng AI review Pull Request giả định.
4. Sửa một lỗi thật hoặc cải thiện một test dựa trên review.
5. Push code và đảm bảo GitHub Actions pass.

## Nguyên tắc dùng AI trong kiểm thử

- AI giúp tăng tốc suy nghĩ, không thay thế việc kiểm chứng.
- Test AI sinh ra phải chạy được.
- Test phải kiểm tra hành vi có ý nghĩa.
- Review của AI cần được đối chiếu với source code thật.
- CI là nơi xác nhận cuối cùng trước khi merge.
