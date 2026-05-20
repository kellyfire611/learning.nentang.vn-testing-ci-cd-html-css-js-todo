import { describe, expect, it, vi } from 'vitest';
import {
  countActiveTodos,
  createTodo,
  filterTodos,
  toggleTodo,
  updateTodoTitle
} from '../../src/js/todo.service.js';

describe('todo.service', () => {
  it('createTodo tạo todo hợp lệ', () => {
    const randomUUIDSpy = vi.spyOn(crypto, 'randomUUID').mockReturnValue('todo-1');

    const todo = createTodo('  Học Vitest  ');

    expect(todo).toMatchObject({
      id: 'todo-1',
      title: 'Học Vitest',
      completed: false
    });
    expect(todo.createdAt).toEqual(expect.any(String));

    randomUUIDSpy.mockRestore();
  });

  it('createTodo không cho title rỗng', () => {
    expect(() => createTodo('   ')).toThrow('Tên công việc không được để trống.');
  });

  it('toggleTodo đổi trạng thái completed', () => {
    const todos = [{ id: 'todo-1', title: 'Học CI/CD', completed: false }];

    const result = toggleTodo(todos, 'todo-1');

    expect(result[0].completed).toBe(true);
  });

  it('updateTodoTitle cập nhật tên công việc', () => {
    const todos = [{ id: 'todo-1', title: 'Tên cũ', completed: false }];

    const result = updateTodoTitle(todos, 'todo-1', '  Tên mới  ');

    expect(result[0].title).toBe('Tên mới');
  });

  it('updateTodoTitle không cho tên rỗng', () => {
    const todos = [{ id: 'todo-1', title: 'Tên cũ', completed: false }];

    expect(() => updateTodoTitle(todos, 'todo-1', '')).toThrow('Tên công việc không được để trống.');
  });

  it('filterTodos với all, active, completed', () => {
    const todos = [
      { id: 'todo-1', title: 'Todo active', completed: false },
      { id: 'todo-2', title: 'Todo completed', completed: true }
    ];

    expect(filterTodos(todos, 'all')).toHaveLength(2);
    expect(filterTodos(todos, 'active')).toEqual([todos[0]]);
    expect(filterTodos(todos, 'completed')).toEqual([todos[1]]);
  });

  it('countActiveTodos đếm số việc chưa hoàn thành', () => {
    const todos = [
      { id: 'todo-1', title: 'Todo active 1', completed: false },
      { id: 'todo-2', title: 'Todo active 2', completed: false },
      { id: 'todo-3', title: 'Todo completed', completed: true }
    ];

    expect(countActiveTodos(todos)).toBe(2);
  });
});
