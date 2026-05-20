from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
XLSX_PATH = DOCS / "test-cases-todo-cicd.xlsx"
PPTX_PATH = DOCS / "slides-todo-testing-cicd.pptx"

BLUE = "1F4E79"
TEAL = "0F766E"
GREEN = "2E7D32"
ORANGE = "C2410C"
GRAY = "F3F6F8"
LIGHT_BLUE = "D9EAF7"
LIGHT_GREEN = "E2F0D9"
LIGHT_ORANGE = "FCE4D6"


def set_common_sheet_style(ws, freeze="A2"):
    ws.freeze_panes = freeze
    ws.sheet_view.showGridLines = False
    header_fill = PatternFill("solid", fgColor=BLUE)
    thin = Side(style="thin", color="D9E2EC")

    for cell in ws[1]:
        cell.font = Font(color="FFFFFF", bold=True)
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(top=thin, left=thin, right=thin, bottom=thin)

    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = Border(top=thin, left=thin, right=thin, bottom=thin)

    for col in range(1, ws.max_column + 1):
        max_len = 0
        for cell in ws[get_column_letter(col)]:
            value = "" if cell.value is None else str(cell.value)
            max_len = max(max_len, min(len(value), 70))
        ws.column_dimensions[get_column_letter(col)].width = max(12, min(max_len + 3, 42))


def add_table(ws, name):
    end = f"{get_column_letter(ws.max_column)}{ws.max_row}"
    table = Table(displayName=name, ref=f"A1:{end}")
    style = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True, showColumnStripes=False)
    table.tableStyleInfo = style
    ws.add_table(table)


def append_rows(ws, headers, rows, table_name, freeze="A2"):
    ws.append(headers)
    for row in rows:
        ws.append(row)
    set_common_sheet_style(ws, freeze)
    add_table(ws, table_name)


def build_workbook():
    wb = Workbook()
    wb.remove(wb.active)

    guide = wb.create_sheet("00_Huong_dan")
    guide_rows = [
        ["Mục", "Nội dung"],
        ["Phạm vi", "TODO app HTML/CSS/JavaScript, Vitest unit test, Playwright E2E test, GitHub Actions CI."],
        ["Cách dùng", "Dùng sheet Traceability để nối yêu cầu với test case. Dùng các sheet Functional, Unit, E2E, CI/CD để giao bài và theo dõi kết quả."],
        ["Trạng thái gợi ý", "Not Run, Passed, Failed, Blocked, Needs Update."],
        ["Lệnh chạy unit test", "npm run test"],
        ["Lệnh chạy E2E test", "npm run test:e2e"],
        ["Lệnh build", "npm run build"],
        ["Tiêu chí hoàn thành", "Test case trọng yếu pass local và pass trên GitHub Actions sau khi push."],
    ]
    for row in guide_rows:
        guide.append(row)
    set_common_sheet_style(guide, "A2")
    guide.column_dimensions["A"].width = 24
    guide.column_dimensions["B"].width = 96

    trace_headers = ["Req ID", "Feature", "Requirement / Risk", "Source", "Functional TC", "Unit TC", "E2E TC", "CI/CD TC"]
    trace_rows = [
        ["REQ-01", "Add todo", "Người dùng thêm todo hợp lệ và thấy item mới ở đầu danh sách.", "src/js/app.js, todo.service.js", "FT-001", "UT-001", "E2E-001", ""],
        ["REQ-02", "Validation", "Không cho thêm todo rỗng hoặc chỉ có khoảng trắng.", "createTodo", "FT-002", "UT-002, UT-003", "E2E-002", ""],
        ["REQ-03", "Normalization", "Title được trim trước khi lưu và hiển thị.", "normalizeTitle", "FT-003", "UT-001, UT-004", "E2E-003", ""],
        ["REQ-04", "Default state", "Todo mới có completed=false, id và createdAt.", "createTodo", "FT-001", "UT-001, UT-005", "E2E-001", ""],
        ["REQ-05", "Toggle", "Người dùng đổi trạng thái completed và số việc active cập nhật đúng.", "toggleTodo", "FT-004", "UT-006, UT-007", "E2E-004", ""],
        ["REQ-06", "Edit", "Người dùng sửa tên todo hợp lệ.", "updateTodoTitle", "FT-005", "UT-008", "E2E-005", ""],
        ["REQ-07", "Edit validation", "Không cho sửa todo thành tên rỗng.", "updateTodoTitle", "FT-006", "UT-009", "E2E-006", ""],
        ["REQ-08", "Delete", "Người dùng xoá todo và empty state hiển thị khi danh sách trống.", "deleteTodo", "FT-007, FT-008", "UT-010, UT-011", "E2E-007", ""],
        ["REQ-09", "Filter", "Bộ lọc all/active/completed trả đúng danh sách.", "filterTodos", "FT-009, FT-010, FT-011", "UT-012, UT-013", "E2E-008, E2E-009", ""],
        ["REQ-10", "Counter", "Số công việc chưa hoàn thành luôn đúng sau add/toggle/delete.", "countActiveTodos", "FT-012", "UT-014, UT-015", "E2E-010", ""],
        ["REQ-11", "Persistence", "Dữ liệu lưu vào localStorage và còn sau reload.", "storage.js", "FT-013", "UT-016, UT-017", "E2E-011", ""],
        ["REQ-12", "Storage safety", "Storage rỗng, JSON lỗi hoặc không phải array trả về mảng rỗng.", "loadTodos", "FT-014", "UT-018, UT-019", "E2E-012", ""],
        ["REQ-13", "Testability", "UI có data-testid ổn định cho E2E test.", "src/index.html", "FT-015", "", "E2E-013", ""],
        ["REQ-14", "CI unit", "CI chạy unit test khi push/pull_request.", ".github/workflows/ci.yml", "", "", "", "CI-001, CI-002"],
        ["REQ-15", "CI E2E", "CI cài Playwright browser và chạy E2E test.", ".github/workflows/ci.yml", "", "", "", "CI-003, CI-004"],
        ["REQ-16", "CI build", "Pipeline nên chạy npm run build trước khi merge.", ".github/workflows/ci.yml", "", "", "", "CI-005"],
        ["REQ-17", "CI diagnostics", "Khi E2E fail có thể xem log/report/artifact để debug.", "Playwright report", "", "", "", "CI-006, CI-007"],
    ]
    append_rows(wb.create_sheet("01_Traceability"), trace_headers, trace_rows, "Traceability")

    functional_headers = [
        "TC ID", "Module", "Priority", "Type", "Requirement", "Preconditions",
        "Test Data", "Steps", "Expected Result", "Automation Candidate", "Status", "Notes"
    ]
    functional_rows = [
        ["FT-001", "Add todo", "High", "Positive", "Thêm todo hợp lệ.", "App mở ở danh sách trống.", "Học Playwright", "1. Nhập title\n2. Bấm Thêm", "Một todo mới hiển thị ở đầu danh sách; counter = 1; không có lỗi.", "E2E", "Not Run", ""],
        ["FT-002", "Add todo", "High", "Negative", "Không thêm todo rỗng.", "App mở ở danh sách trống.", "", "Bấm Thêm khi input rỗng.", "Không có item mới; hiển thị lỗi 'Tên công việc không được để trống.'.", "E2E + Unit", "Not Run", ""],
        ["FT-003", "Add todo", "Medium", "Edge", "Trim khoảng trắng đầu cuối.", "App mở bình thường.", "  Học Vitest  ", "Nhập data và bấm Thêm.", "Todo hiển thị 'Học Vitest', không giữ khoảng trắng đầu/cuối.", "Unit + E2E", "Not Run", ""],
        ["FT-004", "Toggle", "High", "Positive", "Đánh dấu todo hoàn thành.", "Có 1 todo active.", "Hoàn thành bài học", "Tick checkbox todo.", "Todo có trạng thái completed; counter giảm còn 0.", "E2E", "Not Run", ""],
        ["FT-005", "Edit todo", "High", "Positive", "Sửa tên todo hợp lệ.", "Có 1 todo.", "Tên đã sửa", "Bấm Sửa\nNhập tên mới\nBấm Lưu", "Todo hiển thị tên mới; lỗi cũ được xoá nếu có.", "E2E + Unit", "Not Run", ""],
        ["FT-006", "Edit todo", "High", "Negative", "Không cho sửa tên rỗng.", "Có 1 todo.", "", "Bấm Sửa\nXoá hết text\nBấm Lưu", "Todo giữ tên cũ; hiển thị lỗi validation; input vẫn focus.", "E2E + Unit", "Not Run", "Bài tập mở rộng."],
        ["FT-007", "Delete todo", "High", "Positive", "Xoá một todo.", "Có 1 todo.", "Todo cần xoá", "Bấm Xoá.", "Item biến mất; empty state hiển thị; counter = 0.", "E2E + Unit", "Not Run", ""],
        ["FT-008", "Empty state", "Medium", "Positive", "Hiển thị trạng thái rỗng.", "Không có todo visible.", "", "Mở app hoặc xoá hết todo.", "Dòng 'Chưa có công việc nào.' hiển thị.", "E2E", "Not Run", ""],
        ["FT-009", "Filter", "High", "Positive", "Filter Tất cả.", "Có 1 active và 1 completed.", "", "Bấm Tất cả.", "Cả 2 todo hiển thị; nút Tất cả active.", "E2E + Unit", "Not Run", ""],
        ["FT-010", "Filter", "High", "Positive", "Filter Chưa hoàn thành.", "Có 1 active và 1 completed.", "", "Bấm Chưa hoàn thành.", "Chỉ todo active hiển thị; nút Chưa hoàn thành active.", "E2E + Unit", "Not Run", "Bài tập trong docs."],
        ["FT-011", "Filter", "High", "Positive", "Filter Đã hoàn thành.", "Có 1 active và 1 completed.", "", "Bấm Đã hoàn thành.", "Chỉ todo completed hiển thị; nút Đã hoàn thành active.", "E2E + Unit", "Not Run", ""],
        ["FT-012", "Counter", "High", "Regression", "Counter active cập nhật qua nhiều thao tác.", "App mở bình thường.", "A, B", "Thêm 2 todo\nToggle 1 todo\nXoá todo active còn lại", "Counter lần lượt 2, 1, 0.", "E2E + Unit", "Not Run", ""],
        ["FT-013", "Persistence", "High", "Positive", "Reload vẫn còn dữ liệu.", "Có ít nhất 1 todo đã lưu.", "Todo cần lưu", "Thêm todo\nReload trang", "Todo vẫn hiển thị sau reload.", "E2E", "Not Run", ""],
        ["FT-014", "Storage", "Medium", "Negative", "Storage lỗi không làm app crash.", "Có thể chỉnh localStorage trong DevTools.", "not-json", "Set localStorage key thành chuỗi không phải JSON\nReload", "App không crash; danh sách rỗng; vẫn thêm todo mới được.", "Unit + Manual", "Not Run", ""],
        ["FT-015", "Testability", "Medium", "Regression", "Các data-testid chính tồn tại.", "App mở bình thường.", "todo-input, add-todo-button, todo-list", "Inspect DOM hoặc chạy smoke E2E.", "Selector dùng trong test tồn tại và có nghĩa rõ ràng.", "E2E", "Not Run", ""],
        ["FT-016", "Ordering", "Medium", "Positive", "Todo mới nằm trước todo cũ.", "App mở bình thường.", "Todo 1, Todo 2", "Thêm Todo 1\nThêm Todo 2", "Todo 2 hiển thị trước Todo 1.", "E2E", "Not Run", ""],
        ["FT-017", "Error recovery", "Medium", "Regression", "Lỗi validation được xoá sau thao tác hợp lệ.", "Đã tạo lỗi do submit rỗng.", "Todo hợp lệ", "Sau lỗi, nhập todo hợp lệ và bấm Thêm.", "Lỗi biến mất; todo được thêm.", "E2E", "Not Run", ""],
        ["FT-018", "Accessibility", "Medium", "Review", "Form và checkbox có label/aria-label.", "App mở bình thường.", "", "Dùng Inspect hoặc Playwright locator theo role/label.", "Input có label ẩn; checkbox có aria-label theo title.", "Manual + E2E", "Not Run", ""],
    ]
    append_rows(wb.create_sheet("02_Functional_TC"), functional_headers, functional_rows, "FunctionalTC")

    unit_headers = [
        "TC ID", "Function", "Priority", "Test Type", "Input / Setup",
        "Steps", "Expected Result", "Current Coverage", "Automation Code Hint"
    ]
    unit_rows = [
        ["UT-001", "createTodo", "High", "Positive", "title='  Học Vitest  '; mock crypto.randomUUID='todo-1'", "Gọi createTodo(title).", "Todo có id, title đã trim, completed=false, createdAt là string.", "Covered", "expect(todo).toMatchObject(...)"],
        ["UT-002", "createTodo", "High", "Negative", "title='   '", "Gọi createTodo.", "Throw lỗi tên rỗng.", "Covered", "expect(() => createTodo('   ')).toThrow(...)"],
        ["UT-003", "createTodo", "High", "Negative", "title=null hoặc undefined", "Gọi createTodo(null), createTodo(undefined).", "Throw lỗi tên rỗng, không crash vì String(title ?? '').", "Suggested", "it.each([null, undefined])(...)"],
        ["UT-004", "createTodo", "Medium", "Edge", "title='\\n Học test \\t'", "Gọi createTodo.", "Title được trim còn 'Học test'.", "Suggested", "expect(todo.title).toBe('Học test')"],
        ["UT-005", "createTodo", "Medium", "Contract", "Clock/date bình thường.", "Gọi createTodo.", "createdAt parse được bằng Date và không rỗng.", "Suggested", "expect(Date.parse(todo.createdAt)).not.toBeNaN()"],
        ["UT-006", "toggleTodo", "High", "Positive", "todos=[{id:'todo-1', completed:false}]", "Gọi toggleTodo(todos,'todo-1').", "Todo target completed=true.", "Covered", "expect(result[0].completed).toBe(true)"],
        ["UT-007", "toggleTodo", "High", "Regression", "todos có 2 item.", "Gọi toggleTodo với id item thứ 2.", "Chỉ item target đổi trạng thái; item khác giữ nguyên.", "Suggested", "expect(result[0]).toEqual(todos[0])"],
        ["UT-008", "updateTodoTitle", "High", "Positive", "title='  Tên mới  '", "Gọi updateTodoTitle.", "Todo target có title 'Tên mới'.", "Covered", "expect(result[0].title).toBe('Tên mới')"],
        ["UT-009", "updateTodoTitle", "High", "Negative", "title=''", "Gọi updateTodoTitle.", "Throw lỗi tên rỗng.", "Covered", "expect(...).toThrow(...)"],
        ["UT-010", "deleteTodo", "High", "Positive", "todos có todo-1, todo-2", "Gọi deleteTodo(todos,'todo-1').", "Kết quả chỉ còn todo-2.", "Suggested", "Bài tập trong docs."],
        ["UT-011", "deleteTodo", "Medium", "Edge", "id không tồn tại", "Gọi deleteTodo(todos,'missing').", "Danh sách giữ nguyên về nội dung.", "Suggested", "expect(result).toEqual(todos)"],
        ["UT-012", "filterTodos", "High", "Positive", "1 active, 1 completed", "Gọi với all, active, completed.", "Trả đúng item theo filter.", "Covered", "expect(filterTodos(...)).toEqual(...)"],
        ["UT-013", "filterTodos", "Medium", "Edge", "filter='unknown'", "Gọi filterTodos(todos,'unknown').", "Theo code hiện tại trả toàn bộ danh sách.", "Suggested", "expect(filterTodos(todos, 'unknown')).toEqual(todos)"],
        ["UT-014", "countActiveTodos", "High", "Positive", "2 active, 1 completed", "Gọi countActiveTodos.", "Trả 2.", "Covered", "expect(...).toBe(2)"],
        ["UT-015", "countActiveTodos", "Medium", "Edge", "[]", "Gọi countActiveTodos([]).", "Trả 0.", "Suggested", "expect(...).toBe(0)"],
        ["UT-016", "loadTodos", "High", "Positive", "localStorage chứa JSON array hợp lệ.", "Set item rồi gọi loadTodos.", "Trả đúng mảng todo.", "Suggested", "Mock/localStorage trong jsdom hoặc test environment phù hợp."],
        ["UT-017", "saveTodos", "High", "Positive", "todos=[...]", "Gọi saveTodos(todos).", "localStorage lưu JSON stringify đúng key.", "Suggested", "expect(localStorage.getItem(STORAGE_KEY)).toBe(...)"],
        ["UT-018", "loadTodos", "Medium", "Negative", "localStorage chứa 'not-json'.", "Gọi loadTodos.", "Trả [] và không throw.", "Suggested", "expect(loadTodos()).toEqual([])"],
        ["UT-019", "loadTodos", "Medium", "Negative", "localStorage chứa JSON object không phải array.", "Gọi loadTodos.", "Trả [].", "Suggested", "localStorage.setItem(STORAGE_KEY, '{}')"],
        ["UT-020", "clearTodos", "Low", "Positive", "localStorage có dữ liệu.", "Gọi clearTodos.", "Key bị remove.", "Suggested", "expect(localStorage.getItem(STORAGE_KEY)).toBeNull()"],
        ["UT-021", "immutability", "Medium", "Regression", "todos gốc có 2 item.", "Gọi toggle/update/delete.", "Không mutate object không liên quan; return array mới khi cần.", "Suggested", "expect(result).not.toBe(todos)"],
    ]
    append_rows(wb.create_sheet("03_Unit_TC"), unit_headers, unit_rows, "UnitTC")

    e2e_headers = [
        "TC ID", "User Flow", "Priority", "Preconditions", "Test Data",
        "Steps", "Expected Result", "Main Selectors", "Current Coverage", "Notes"
    ]
    e2e_rows = [
        ["E2E-001", "Thêm todo mới", "High", "localStorage đã clear.", "Học Playwright", "Vào app\nNhập title\nClick Thêm", "Có 1 todo, title đúng, counter=1.", "todo-input, add-todo-button, todo-item, todo-title, active-count", "Covered", ""],
        ["E2E-002", "Không thêm todo rỗng", "High", "Danh sách trống.", "", "Click Thêm.", "Không có todo; lỗi validation hiển thị.", "add-todo-button, todo-error, todo-item", "Covered", ""],
        ["E2E-003", "Trim title khi thêm", "Medium", "Danh sách trống.", "  Học E2E  ", "Nhập data\nClick Thêm", "Title hiển thị không có khoảng trắng đầu/cuối.", "todo-title", "Suggested", ""],
        ["E2E-004", "Đánh dấu hoàn thành", "High", "Có 1 todo active.", "Hoàn thành bài học", "Check checkbox.", "Item có class is-completed; counter=0.", "todo-toggle, todo-item, active-count", "Covered", ""],
        ["E2E-005", "Sửa tên todo", "High", "Có 1 todo.", "Tên đã sửa", "Click Sửa\nFill input\nClick Lưu", "Title đổi thành tên mới.", "edit-todo-button, edit-todo-input, save-todo-button", "Covered", ""],
        ["E2E-006", "Không sửa todo thành rỗng", "High", "Có 1 todo.", "", "Click Sửa\nClear input\nClick Lưu", "Lỗi hiển thị; todo không bị mất; form edit còn focus.", "edit-todo-input, todo-error", "Suggested", "Bài tập trong docs."],
        ["E2E-007", "Xoá todo", "High", "Có 1 todo.", "Todo cần xoá", "Click Xoá.", "Không còn item; empty state visible.", "delete-todo-button, empty-state", "Covered", ""],
        ["E2E-008", "Lọc completed", "High", "Có 1 active, 1 completed.", "Todo đã xong, Todo đang làm", "Toggle một todo\nClick filter completed", "Chỉ todo completed hiển thị.", "filter-completed, todo-title", "Covered", ""],
        ["E2E-009", "Lọc active", "High", "Có 1 active, 1 completed.", "Todo active", "Click filter active.", "Chỉ todo active hiển thị.", "filter-active, todo-title", "Suggested", "Bài tập trong docs."],
        ["E2E-010", "Counter sau nhiều thao tác", "Medium", "Danh sách trống.", "A, B", "Add A/B\nToggle A\nDelete B", "Counter cập nhật 2 -> 1 -> 0.", "active-count", "Suggested", ""],
        ["E2E-011", "Reload giữ dữ liệu", "High", "localStorage clear trước test.", "Todo cần lưu", "Add todo\nReload", "Todo vẫn hiển thị.", "todo-title", "Covered", ""],
        ["E2E-012", "Storage invalid không crash", "Medium", "Có thể evaluate localStorage.", "not-json", "Set storage invalid\nReload", "App mở bình thường, danh sách rỗng.", "empty-state", "Suggested", ""],
        ["E2E-013", "Smoke selector", "Medium", "App mở.", "", "Kiểm tra các test id chính visible/attached.", "Selector ổn định, test fail sớm nếu HTML đổi nhầm.", "todo-form, todo-input, todo-list", "Suggested", ""],
        ["E2E-014", "Thứ tự todo mới", "Medium", "Danh sách trống.", "Todo 1, Todo 2", "Add Todo 1\nAdd Todo 2", "Todo 2 nằm ở dòng đầu.", "todo-title", "Suggested", ""],
        ["E2E-015", "Recovery sau lỗi add rỗng", "Medium", "Danh sách trống.", "Todo hợp lệ", "Click Thêm rỗng\nNhập title hợp lệ\nClick Thêm", "Lỗi được xoá; todo thêm thành công.", "todo-error, todo-item", "Suggested", ""],
        ["E2E-016", "Filter empty state", "Low", "Có todo active, không có completed.", "", "Click completed filter.", "Empty state hiển thị cho filter không có item.", "filter-completed, empty-state", "Suggested", ""],
    ]
    append_rows(wb.create_sheet("04_E2E_TC"), e2e_headers, e2e_rows, "E2ETC")

    ci_headers = ["TC ID", "Area", "Priority", "Trigger / Setup", "Steps", "Expected Result", "Evidence", "Status"]
    ci_rows = [
        ["CI-001", "Trigger", "High", "Push lên nhánh bất kỳ theo workflow hiện tại.", "Commit và push code.", "Workflow CI tự chạy.", "GitHub Actions run URL.", "Not Run"],
        ["CI-002", "Unit test", "High", "Unit test pass local.", "Quan sát step npm run test.", "Step pass; log có số test pass.", "Actions log.", "Not Run"],
        ["CI-003", "Playwright install", "High", "Runner mới.", "Quan sát step npx playwright install --with-deps.", "Browser/deps cài thành công.", "Actions log.", "Not Run"],
        ["CI-004", "E2E test", "High", "App build/dev server chạy được.", "Quan sát step npm run test:e2e.", "E2E pass trên CI.", "Actions log + report nếu có.", "Not Run"],
        ["CI-005", "Build", "Medium", "Thêm npm run build vào workflow.", "Push workflow mới.", "Build pass trước hoặc sau test theo thiết kế.", "Actions log.", "Not Run"],
        ["CI-006", "Fail diagnostics", "High", "Cố tình sửa expected text sai.", "Push code lỗi.", "CI fail đúng step; log đủ thông tin để xác định lỗi.", "Failed run URL.", "Not Run"],
        ["CI-007", "Artifact", "Medium", "Cấu hình upload Playwright report khi fail.", "Tạo E2E fail.", "Artifact report được upload.", "Artifacts section.", "Not Run"],
        ["CI-008", "Cache", "Medium", "Cấu hình cache npm.", "Chạy workflow 2 lần.", "Lần sau install nhanh hơn hoặc cache hit.", "Actions log cache.", "Not Run"],
        ["CI-009", "Branch filter", "Low", "Cấu hình chỉ chạy main.", "Push branch khác và main.", "Workflow chỉ chạy theo rule mong muốn.", "Actions list.", "Not Run"],
        ["CI-010", "Pull request", "High", "Mở PR vào main.", "Quan sát checks trên PR.", "CI status hiển thị trong PR và block merge nếu fail.", "PR checks.", "Not Run"],
        ["CI-011", "Node version", "Medium", "Workflow dùng Node.js 22.", "Xem setup-node log.", "Runner dùng đúng version.", "Actions log.", "Not Run"],
        ["CI-012", "Dependency lock", "Medium", "package-lock.json có trong repo.", "Dùng npm ci thay npm install nếu muốn CI repeatable.", "Dependency install ổn định.", "Actions log.", "Not Run"],
    ]
    append_rows(wb.create_sheet("05_CICD_TC"), ci_headers, ci_rows, "CICDTC")

    checklist_headers = ["Nhóm", "Checklist", "Owner", "Evidence", "Done"]
    checklist_rows = [
        ["Before class", "Node.js 22, npm, Git, VS Code đã cài.", "Học viên", "node -v, npm -v", ""],
        ["Before class", "Đã chạy npm install thành công.", "Học viên", "Terminal log", ""],
        ["App", "npm run dev mở được TODO app.", "Học viên", "Browser URL", ""],
        ["Manual test", "Chạy ít nhất FT-001 đến FT-013.", "QA / Học viên", "Sheet Functional_TC", ""],
        ["Unit test", "npm run test pass local.", "Developer", "Terminal screenshot/log", ""],
        ["E2E test", "npx playwright install và npm run test:e2e pass local.", "Developer", "Playwright report", ""],
        ["CI", "Push code và GitHub Actions pass.", "Developer", "Actions URL", ""],
        ["Review", "Test case mới có mục tiêu rõ, không trùng lặp vô nghĩa.", "Trainer", "PR review", ""],
        ["AI usage", "Output AI đã được kiểm chứng bằng test chạy thật.", "Học viên", "Commit/test log", ""],
    ]
    append_rows(wb.create_sheet("06_Checklist"), checklist_headers, checklist_rows, "Checklist")

    bug_headers = ["Field", "Value / Example"]
    bug_rows = [
        ["Title", "[TODO] Không thể sửa todo thành tên hợp lệ sau khi validation fail"],
        ["Environment", "Chrome/Edge, local Vite, commit hash"],
        ["Precondition", "Có một todo tên 'Tên ban đầu'"],
        ["Steps", "1. Click Sửa\n2. Xoá input\n3. Click Lưu\n4. Nhập 'Tên mới'\n5. Click Lưu"],
        ["Actual Result", "Mô tả hành vi thực tế quan sát được"],
        ["Expected Result", "Todo đổi tên thành 'Tên mới' và lỗi biến mất"],
        ["Severity", "High / Medium / Low"],
        ["Evidence", "Screenshot, Playwright trace, Actions log URL"],
        ["Root Cause", "Điền sau khi phân tích code/log"],
        ["Fix Verification", "Test case liên quan đã pass local và CI"],
    ]
    append_rows(wb.create_sheet("07_Bug_Template"), bug_headers, bug_rows, "BugTemplate")

    ai_headers = ["Use Case", "Prompt mẫu", "Expected Output", "Review Criteria"]
    ai_rows = [
        ["Sinh unit test", "Bạn là senior QA automation engineer. Đọc todo.service.js và đề xuất test case Vitest còn thiếu, ưu tiên edge case và negative case.", "Danh sách test case có input, expected result, lý do.", "Không trùng test hiện có; chạy được; kiểm tra hành vi có ý nghĩa."],
        ["Sinh E2E scenario", "Đề xuất E2E test Playwright cho TODO app có add/edit/delete/toggle/filter/localStorage. Nêu data-testid cần dùng.", "Scenario theo luồng người dùng thật.", "Không phụ thuộc CSS class trừ khi kiểm tra trạng thái hiển thị có chủ đích."],
        ["Review code", "Review JavaScript TODO app dưới góc nhìn bug, edge case, khả năng test và bảo trì. Sắp xếp theo severity.", "Findings có file/function, rủi ro, hướng sửa.", "Đối chiếu source code thật; không áp dụng đề xuất ngoài scope."],
        ["Giải thích CI fail", "Đây là log GitHub Actions bị fail. Phân tích nguyên nhân, dòng quan trọng và cách sửa.", "Nguyên nhân gốc, step fail, lệnh tái hiện local.", "Không paste log quá dài; kiểm chứng bằng rerun local/CI."],
    ]
    append_rows(wb.create_sheet("08_AI_Prompts"), ai_headers, ai_rows, "AIPrompts")

    for ws in wb.worksheets:
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0

    wb.save(XLSX_PATH)
    load_workbook(XLSX_PATH).close()


def set_text_frame(tf, paragraphs, font_size=22, color=RGBColor(33, 37, 41)):
    tf.clear()
    for index, text in enumerate(paragraphs):
        p = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        p.text = text
        p.font.size = Pt(font_size)
        p.font.name = "Aptos"
        p.font.color.rgb = color
        p.space_after = Pt(7)
        p.level = 0


def add_footer(slide, slide_no):
    left = Inches(0.4)
    top = Inches(7.05)
    box = slide.shapes.add_textbox(left, top, Inches(12.5), Inches(0.25))
    tf = box.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    p.text = f"learning.nentang.vn | Testing CI/CD TODO | {slide_no}"
    p.font.size = Pt(9)
    p.font.color.rgb = RGBColor(100, 116, 139)
    p.alignment = PP_ALIGN.RIGHT


def add_title(slide, title, section=None):
    if section:
        badge = slide.shapes.add_shape(1, Inches(0.55), Inches(0.35), Inches(2.0), Inches(0.35))
        badge.fill.solid()
        badge.fill.fore_color.rgb = RGBColor(15, 118, 110)
        badge.line.color.rgb = RGBColor(15, 118, 110)
        tf = badge.text_frame
        tf.text = section
        tf.paragraphs[0].font.size = Pt(11)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    box = slide.shapes.add_textbox(Inches(0.55), Inches(0.75), Inches(12.0), Inches(0.75))
    tf = box.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.name = "Aptos Display"
    p.font.color.rgb = RGBColor(31, 78, 121)


def add_bullet_slide(prs, title, bullets, section=None, accent=BLUE):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor(248, 250, 252)
    add_title(slide, title, section)

    accent_bar = slide.shapes.add_shape(1, Inches(0.55), Inches(1.65), Inches(0.08), Inches(4.85))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = RGBColor.from_string(accent)
    accent_bar.line.color.rgb = RGBColor.from_string(accent)

    body = slide.shapes.add_textbox(Inches(0.85), Inches(1.65), Inches(11.4), Inches(4.9))
    tf = body.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.clear()
    for index, bullet in enumerate(bullets):
        p = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        p.text = bullet
        p.font.size = Pt(21)
        p.font.name = "Aptos"
        p.font.color.rgb = RGBColor(33, 37, 41)
        p.space_after = Pt(10)
        p.level = 0
    add_footer(slide, len(prs.slides))
    return slide


def add_code_slide(prs, title, code_lines, section=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor(248, 250, 252)
    add_title(slide, title, section)

    rect = slide.shapes.add_shape(1, Inches(0.75), Inches(1.75), Inches(11.9), Inches(4.7))
    rect.fill.solid()
    rect.fill.fore_color.rgb = RGBColor(15, 23, 42)
    rect.line.color.rgb = RGBColor(15, 23, 42)

    box = slide.shapes.add_textbox(Inches(1.05), Inches(2.0), Inches(11.25), Inches(4.1))
    tf = box.text_frame
    tf.word_wrap = True
    tf.clear()
    for index, line in enumerate(code_lines):
        p = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        p.text = line
        p.font.name = "Cascadia Mono"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(226, 232, 240)
        p.space_after = Pt(6)
    add_footer(slide, len(prs.slides))
    return slide


def add_flow_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor(248, 250, 252)
    add_title(slide, "Bức tranh tổng quan", "Course")
    steps = [
        ("App TODO", "HTML/CSS/JS"),
        ("Logic tách riêng", "todo.service.js"),
        ("Unit test", "Vitest"),
        ("E2E test", "Playwright"),
        ("CI", "GitHub Actions"),
        ("AI", "Sinh test, review"),
    ]
    left = 0.55
    for idx, (label, sub) in enumerate(steps):
        x = Inches(left + idx * 2.05)
        y = Inches(2.55)
        shape = slide.shapes.add_shape(1, x, y, Inches(1.65), Inches(1.0))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(217, 234, 247) if idx % 2 == 0 else RGBColor(226, 240, 217)
        shape.line.color.rgb = RGBColor(31, 78, 121)
        tf = shape.text_frame
        tf.clear()
        p = tf.paragraphs[0]
        p.text = label
        p.font.bold = True
        p.font.size = Pt(15)
        p.font.color.rgb = RGBColor(31, 78, 121)
        p.alignment = PP_ALIGN.CENTER
        p2 = tf.add_paragraph()
        p2.text = sub
        p2.font.size = Pt(11)
        p2.font.color.rgb = RGBColor(51, 65, 85)
        p2.alignment = PP_ALIGN.CENTER
        if idx < len(steps) - 1:
            arrow = slide.shapes.add_textbox(Inches(left + idx * 2.05 + 1.68), Inches(2.82), Inches(0.35), Inches(0.3))
            arrow.text_frame.text = ">"
            arrow.text_frame.paragraphs[0].font.size = Pt(22)
            arrow.text_frame.paragraphs[0].font.bold = True
            arrow.text_frame.paragraphs[0].font.color.rgb = RGBColor(100, 116, 139)
    add_footer(slide, len(prs.slides))


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    title_slide = prs.slides.add_slide(prs.slide_layouts[6])
    title_slide.background.fill.solid()
    title_slide.background.fill.fore_color.rgb = RGBColor(241, 245, 249)
    box = title_slide.shapes.add_textbox(Inches(0.75), Inches(1.35), Inches(11.8), Inches(1.4))
    tf = box.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    p.text = "Kiểm thử thông minh với AI trong CI/CD"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.name = "Aptos Display"
    p.font.color.rgb = RGBColor(31, 78, 121)
    sub = title_slide.shapes.add_textbox(Inches(0.78), Inches(3.0), Inches(10.8), Inches(0.8))
    set_text_frame(sub.text_frame, ["TODO app HTML/CSS/JavaScript | Vitest | Playwright | GitHub Actions"], 22, RGBColor(15, 118, 110))
    add_footer(title_slide, 1)

    add_flow_slide(prs)
    add_bullet_slide(prs, "Mục tiêu sau khóa", [
        "Tách logic JavaScript để dễ kiểm thử.",
        "Viết unit test cho nghiệp vụ TODO bằng Vitest.",
        "Viết E2E test theo hành vi người dùng bằng Playwright.",
        "Đưa test vào GitHub Actions để kiểm tra tự động.",
        "Dùng AI để mở rộng test case và review có kiểm chứng.",
    ], "Course")
    add_bullet_slide(prs, "Công cụ cần chuẩn bị", [
        "Node.js 22, npm, Git, Visual Studio Code.",
        "Chrome, Edge hoặc Chromium để chạy và quan sát E2E.",
        "GitHub account để push code và xem Actions.",
        "AI assistant để sinh test case, review code và phân tích log.",
    ], "Course")

    add_bullet_slide(prs, "Buổi 1 - Mục tiêu", [
        "Mở hoặc clone project và cài dependencies.",
        "Chạy app bằng Vite và quan sát giao diện TODO.",
        "Nhận biết vai trò của src, tests, docs và workflow CI.",
        "Tạo thói quen kiểm tra app trước khi viết test.",
    ], "Buổi 1", TEAL)
    add_code_slide(prs, "Buổi 1 - Lệnh thực hành", [
        "npm install",
        "npm run dev",
        "",
        "Mở browser tại URL Vite hiển thị, thường là:",
        "http://127.0.0.1:5173",
    ], "Buổi 1")
    add_bullet_slide(prs, "Buổi 1 - Cấu trúc repo", [
        "src/index.html: khung HTML và data-testid.",
        "src/js/todo.service.js: logic nghiệp vụ thuần.",
        "src/js/app.js: nối DOM với logic nghiệp vụ.",
        "tests/unit: unit test Vitest.",
        "tests/e2e: E2E test Playwright.",
        ".github/workflows/ci.yml: pipeline CI.",
    ], "Buổi 1", TEAL)
    add_bullet_slide(prs, "Buổi 1 - Bài tập", [
        "Chạy app và thêm 3 todo.",
        "Reload browser và kiểm tra dữ liệu còn hay mất.",
        "Mở DevTools > Application > Local Storage.",
        "Đổi tiêu đề trang trong src/index.html và refresh.",
    ], "Buổi 1", TEAL)

    add_bullet_slide(prs, "Buổi 2 - Thiết kế TODO app", [
        "UI chỉ chịu trách nhiệm nhận thao tác và render.",
        "Logic nghiệp vụ được tách khỏi DOM để test trực tiếp.",
        "Storage được bọc qua loadTodos/saveTodos để cô lập rủi ro.",
        "data-testid được đặt cho các điểm E2E cần thao tác ổn định.",
    ], "Buổi 2", GREEN)
    add_bullet_slide(prs, "Buổi 2 - Hàm nghiệp vụ", [
        "createTodo(title): validate, trim, tạo id, createdAt.",
        "toggleTodo(todos, id): đổi trạng thái completed.",
        "updateTodoTitle(todos, id, title): validate và cập nhật title.",
        "deleteTodo(todos, id): loại bỏ todo theo id.",
        "filterTodos(todos, filter): all, active, completed.",
        "countActiveTodos(todos): đếm việc chưa hoàn thành.",
    ], "Buổi 2", GREEN)
    add_bullet_slide(prs, "Buổi 2 - Luồng UI", [
        "Người dùng thao tác trên form, checkbox, nút sửa/xoá/filter.",
        "app.js gọi todo.service.js để tạo state mới.",
        "State được lưu vào localStorage.",
        "render() dựng lại danh sách, counter, empty state và filter active.",
    ], "Buổi 2", GREEN)
    add_bullet_slide(prs, "Buổi 2 - Kiểm tra chức năng", [
        "Thêm todo hợp lệ và todo rỗng.",
        "Đánh dấu hoàn thành, sửa tên, xoá todo.",
        "Lọc tất cả, chưa hoàn thành, đã hoàn thành.",
        "Reload browser để kiểm tra persistence.",
        "Thử dữ liệu có khoảng trắng đầu/cuối.",
    ], "Buổi 2", GREEN)

    add_bullet_slide(prs, "Buổi 3 - Unit test là gì", [
        "Kiểm thử một đơn vị logic nhỏ, nhanh và ít phụ thuộc UI.",
        "Phù hợp cho createTodo, toggleTodo, updateTodoTitle, filterTodos.",
        "Unit test tốt mô tả input, action và expected output rõ ràng.",
        "Không dùng browser thật cho logic có thể test trực tiếp.",
    ], "Buổi 3", BLUE)
    add_code_slide(prs, "Buổi 3 - Lệnh chạy Vitest", [
        "npm run test",
        "",
        "Chạy watch mode khi đang viết test:",
        "npm run test:watch",
    ], "Buổi 3")
    add_bullet_slide(prs, "Buổi 3 - Pattern Arrange Act Assert", [
        "Arrange: chuẩn bị input, mock randomUUID nếu cần.",
        "Act: gọi hàm cần test đúng một hành vi chính.",
        "Assert: kiểm tra output hoặc exception.",
        "Tên test nên nói rõ hành vi, không chỉ nói tên hàm.",
    ], "Buổi 3", BLUE)
    add_bullet_slide(prs, "Buổi 3 - Test đang có", [
        "createTodo tạo todo hợp lệ và reject title rỗng.",
        "toggleTodo đổi completed.",
        "updateTodoTitle cập nhật title và reject title rỗng.",
        "filterTodos trả all, active, completed.",
        "countActiveTodos đếm số việc chưa hoàn thành.",
    ], "Buổi 3", BLUE)
    add_bullet_slide(prs, "Buổi 3 - Bài tập mở rộng", [
        "Viết unit test cho deleteTodo.",
        "Viết test filterTodos với filter không hợp lệ.",
        "Viết test createTodo với null hoặc undefined.",
        "Cố tình tạo bug completed=true và đọc output fail.",
    ], "Buổi 3", BLUE)

    add_bullet_slide(prs, "Buổi 4 - E2E test là gì", [
        "Kiểm thử luồng người dùng trên browser thật.",
        "Phù hợp để xác nhận DOM, event, storage và render phối hợp đúng.",
        "E2E ít hơn unit test vì chậm hơn và dễ bị ảnh hưởng môi trường.",
        "Ưu tiên scenario có giá trị nghiệp vụ cao.",
    ], "Buổi 4", ORANGE)
    add_code_slide(prs, "Buổi 4 - Lệnh Playwright", [
        "npx playwright install",
        "npm run test:e2e",
        "",
        "Khi cần xem report:",
        "npx playwright show-report",
    ], "Buổi 4")
    add_bullet_slide(prs, "Buổi 4 - Vì sao dùng data-testid", [
        "Selector ổn định khi đổi class hoặc layout.",
        "Test thể hiện intent: todo-input, todo-toggle, filter-completed.",
        "Tránh phụ thuộc text khi text có thể thay đổi vì dịch thuật.",
        "Không lạm dụng: vẫn có thể dùng role/label cho kiểm tra accessibility.",
    ], "Buổi 4", ORANGE)
    add_bullet_slide(prs, "Buổi 4 - Luồng E2E chính", [
        "Thêm todo mới.",
        "Không thêm todo rỗng.",
        "Đánh dấu todo hoàn thành.",
        "Xoá todo.",
        "Sửa tên todo.",
        "Lọc todo đã hoàn thành.",
        "Reload vẫn còn dữ liệu.",
    ], "Buổi 4", ORANGE)
    add_bullet_slide(prs, "Buổi 4 - Bài tập", [
        "Viết E2E cho filter Chưa hoàn thành.",
        "Viết E2E cho sửa todo thành tên rỗng.",
        "Đổi thử data-testid trong HTML và quan sát test fail.",
        "Dùng Playwright report để xác định fail ở bước nào.",
    ], "Buổi 4", ORANGE)

    add_bullet_slide(prs, "Buổi 5 - CI là gì", [
        "CI chạy kiểm tra tự động khi code được push hoặc mở pull request.",
        "Mục tiêu là phát hiện lỗi sớm, nhất quán giữa các máy.",
        "Pipeline hiện tại chạy install, unit test, cài Playwright, E2E test.",
        "CI pass không thay review, nhưng là cổng kiểm chứng tối thiểu.",
    ], "Buổi 5", TEAL)
    add_code_slide(prs, "Buổi 5 - Workflow logic", [
        "push hoặc pull_request",
        "-> checkout source code",
        "-> setup Node.js 22",
        "-> npm install",
        "-> npm run test",
        "-> npx playwright install --with-deps",
        "-> npm run test:e2e",
    ], "Buổi 5")
    add_bullet_slide(prs, "Buổi 5 - Đọc log khi fail", [
        "Xác định job và step fail trước.",
        "Tìm dòng command được chạy và error đầu tiên có nghĩa.",
        "Tái hiện local bằng cùng lệnh trong workflow.",
        "Sửa code hoặc test, commit, push và rerun CI.",
    ], "Buổi 5", TEAL)
    add_bullet_slide(prs, "Buổi 5 - Cải tiến pipeline", [
        "Thêm npm run build để bắt lỗi build trước khi merge.",
        "Dùng npm ci để cài dependency repeatable hơn.",
        "Cache npm để giảm thời gian chạy.",
        "Upload Playwright report khi E2E fail.",
        "Giới hạn branch nếu quy trình lớp học yêu cầu.",
    ], "Buổi 5", TEAL)

    add_bullet_slide(prs, "Buổi 6 - AI hỗ trợ kiểm thử", [
        "AI giúp tăng tốc sinh test case, không thay việc chạy test thật.",
        "Prompt tốt cần nêu file, scope, test hiện có và ưu tiên rủi ro.",
        "Kết quả AI phải được review để loại bỏ test trùng hoặc vô nghĩa.",
        "CI là nơi xác nhận cuối cùng trước khi merge.",
    ], "Buổi 6", GREEN)
    add_bullet_slide(prs, "Buổi 6 - Prompt unit test", [
        "Vai trò: senior QA automation engineer.",
        "Ngữ cảnh: đọc todo.service.js và test hiện có.",
        "Yêu cầu: đề xuất edge case, negative case, không trùng lặp.",
        "Output: test name, input, expected result, lý do ưu tiên.",
    ], "Buổi 6", GREEN)
    add_bullet_slide(prs, "Buổi 6 - Prompt E2E test", [
        "Nêu rõ app có add, edit, delete, toggle, filter, localStorage.",
        "Yêu cầu scenario theo hành vi người dùng thật.",
        "Yêu cầu liệt kê data-testid cần dùng.",
        "Chọn ít test có giá trị cao thay vì sinh quá nhiều luồng tương tự.",
    ], "Buổi 6", GREEN)
    add_bullet_slide(prs, "Buổi 6 - Prompt review code", [
        "Yêu cầu review theo bug, edge case, khả năng test và bảo trì.",
        "Bắt AI sắp xếp finding theo severity.",
        "Mỗi finding cần có file/function và cách tái hiện.",
        "Không áp dụng đề xuất nếu không đối chiếu source code thật.",
    ], "Buổi 6", GREEN)
    add_bullet_slide(prs, "Buổi 6 - Bài tập cuối", [
        "Dùng AI sinh 5 unit test case mới.",
        "Chọn 2 test case tốt nhất và implement.",
        "Dùng AI review pull request giả định.",
        "Sửa một lỗi thật hoặc cải thiện một test.",
        "Push code và đảm bảo GitHub Actions pass.",
    ], "Buổi 6", GREEN)

    add_bullet_slide(prs, "Test pyramid cho project này", [
        "Nhiều unit test cho logic nhanh và rõ.",
        "Một số E2E test cho luồng người dùng trọng yếu.",
        "Manual checklist dùng để quan sát trải nghiệm và đào tạo.",
        "CI chạy lại test tự động để tránh lỗi hồi quy.",
    ], "Wrap-up", BLUE)
    add_bullet_slide(prs, "Definition of Done", [
        "App chạy local bằng npm run dev.",
        "Manual test case trọng yếu pass.",
        "npm run test pass.",
        "npm run test:e2e pass.",
        "GitHub Actions pass sau khi push.",
        "Test mới có lý do tồn tại và không trùng lặp vô ích.",
    ], "Wrap-up", BLUE)
    add_bullet_slide(prs, "Tài liệu đi kèm", [
        "docs/*.md: hướng dẫn chi tiết theo từng buổi.",
        "docs/test-cases-todo-cicd.xlsx: workbook test case và checklist.",
        "docs/slides-todo-testing-cicd.pptx: slide lý thuyết và thực hành.",
        "README.md: lệnh chạy nhanh và cấu trúc repo.",
    ], "Wrap-up", BLUE)

    prs.save(PPTX_PATH)
    Presentation(PPTX_PATH)


if __name__ == "__main__":
    DOCS.mkdir(exist_ok=True)
    build_workbook()
    build_deck()
    print(f"Generated {XLSX_PATH}")
    print(f"Generated {PPTX_PATH}")
