# Tài liệu Excel và Slide PPTX

Repo có thêm 2 tài liệu dùng cho giảng dạy, thực hành và theo dõi kết quả kiểm thử:

- `docs/test-cases-todo-cicd.xlsx`: workbook test case đầy đủ cho app TODO, unit test, E2E test, CI/CD, checklist, bug template và prompt AI.
- `docs/slides-todo-testing-cicd.pptx`: slide hướng dẫn lý thuyết và thực hành theo từng buổi.

## Cách dùng workbook test case

Mở `docs/test-cases-todo-cicd.xlsx` và đi theo thứ tự:

1. `00_Huong_dan`: phạm vi, lệnh chạy test và tiêu chí hoàn thành.
2. `01_Traceability`: nối yêu cầu, rủi ro và test case.
3. `02_Functional_TC`: test case chức năng/manual test cho TODO app.
4. `03_Unit_TC`: test case unit cho `todo.service.js` và `storage.js`.
5. `04_E2E_TC`: test case Playwright theo luồng người dùng.
6. `05_CICD_TC`: test case kiểm tra GitHub Actions workflow.
7. `06_Checklist`: checklist chuẩn bị và nghiệm thu.
8. `07_Bug_Template`: mẫu ghi nhận lỗi.
9. `08_AI_Prompts`: prompt mẫu để sinh test, review code và phân tích CI fail.

Các test case có cột trạng thái để học viên hoặc giảng viên cập nhật trong quá trình thực hành.

## Cách dùng slide PPTX

Mở `docs/slides-todo-testing-cicd.pptx` khi giảng hoặc tự học. Deck được chia theo:

- Tổng quan khóa học và công cụ.
- Buổi 1: khởi động project.
- Buổi 2: xây dựng TODO app và tách logic.
- Buổi 3: unit test với Vitest.
- Buổi 4: E2E test với Playwright.
- Buổi 5: CI với GitHub Actions.
- Buổi 6: dùng AI hỗ trợ kiểm thử.
- Tổng kết, test pyramid và definition of done.

## Tái tạo tài liệu Office

Nếu cần cập nhật nội dung workbook hoặc slide, sửa dữ liệu trong script:

```bash
scripts/generate_training_assets.py
```

Sau đó chạy:

```bash
python scripts/generate_training_assets.py
```

Script sẽ sinh lại:

- `docs/test-cases-todo-cicd.xlsx`
- `docs/slides-todo-testing-cicd.pptx`
