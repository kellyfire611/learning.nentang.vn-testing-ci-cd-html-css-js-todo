import { expect, test } from '@playwright/test';

test.beforeEach(async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
});

test('người dùng thêm todo mới', async ({ page }) => {
  await addTodo(page, 'Học Playwright');

  await expect(page.getByTestId('todo-item')).toHaveCount(1);
  await expect(page.getByTestId('todo-title')).toHaveText('Học Playwright');
  await expect(page.getByTestId('active-count')).toHaveText('1 công việc chưa hoàn thành');
});

test('người dùng không thể thêm todo rỗng', async ({ page }) => {
  await page.getByTestId('add-todo-button').click();

  await expect(page.getByTestId('todo-item')).toHaveCount(0);
  await expect(page.getByTestId('todo-error')).toHaveText('Tên công việc không được để trống.');
});

test('người dùng đánh dấu todo hoàn thành', async ({ page }) => {
  await addTodo(page, 'Hoàn thành bài học');

  await page.getByTestId('todo-toggle').check();

  await expect(page.getByTestId('todo-item')).toHaveClass(/is-completed/);
  await expect(page.getByTestId('active-count')).toHaveText('0 công việc chưa hoàn thành');
});

test('người dùng xoá todo', async ({ page }) => {
  await addTodo(page, 'Todo cần xoá');

  await page.getByTestId('delete-todo-button').click();

  await expect(page.getByTestId('todo-item')).toHaveCount(0);
  await expect(page.getByTestId('empty-state')).toBeVisible();
});

test('người dùng sửa tên todo', async ({ page }) => {
  await addTodo(page, 'Tên ban đầu');

  await page.getByTestId('edit-todo-button').click();
  await page.getByTestId('edit-todo-input').fill('Tên đã sửa');
  await page.getByTestId('save-todo-button').click();

  await expect(page.getByTestId('todo-title')).toHaveText('Tên đã sửa');
});

test('người dùng lọc todo đã hoàn thành', async ({ page }) => {
  await addTodo(page, 'Todo đã xong');
  await addTodo(page, 'Todo đang làm');
  await page.getByText('Todo đã xong').locator('..').getByTestId('todo-toggle').check();

  await page.getByTestId('filter-completed').click();

  await expect(page.getByTestId('todo-item')).toHaveCount(1);
  await expect(page.getByTestId('todo-title')).toHaveText('Todo đã xong');
});

test('dữ liệu vẫn còn sau khi reload trang', async ({ page }) => {
  await addTodo(page, 'Todo cần lưu');

  await page.reload();

  await expect(page.getByTestId('todo-item')).toHaveCount(1);
  await expect(page.getByTestId('todo-title')).toHaveText('Todo cần lưu');
});

async function addTodo(page, title) {
  await page.getByTestId('todo-input').fill(title);
  await page.getByTestId('add-todo-button').click();
}
