import {
  countActiveTodos,
  createTodo,
  deleteTodo,
  filterTodos,
  toggleTodo,
  updateTodoTitle
} from './todo.service.js';
import { loadTodos, saveTodos } from './storage.js';

const todoForm = document.querySelector('[data-testid="todo-form"]');
const todoInput = document.querySelector('[data-testid="todo-input"]');
const todoError = document.querySelector('[data-testid="todo-error"]');
const todoList = document.querySelector('[data-testid="todo-list"]');
const activeCount = document.querySelector('[data-testid="active-count"]');
const emptyState = document.querySelector('[data-testid="empty-state"]');
const filterButtons = document.querySelectorAll('[data-filter]');

let todos = loadTodos();
let currentFilter = 'all';

todoForm.addEventListener('submit', (event) => {
  event.preventDefault();

  try {
    const newTodo = createTodo(todoInput.value);
    todos = [newTodo, ...todos];
    todoInput.value = '';
    setError('');
    persistAndRender();
  } catch (error) {
    setError(error.message);
  }
});

filterButtons.forEach((button) => {
  button.addEventListener('click', () => {
    currentFilter = button.dataset.filter;
    render();
  });
});

function persistAndRender() {
  saveTodos(todos);
  render();
}

function render() {
  const visibleTodos = filterTodos(todos, currentFilter);

  todoList.replaceChildren(...visibleTodos.map(createTodoElement));
  activeCount.textContent = formatActiveCount(countActiveTodos(todos));
  emptyState.classList.toggle('is-hidden', visibleTodos.length > 0);

  filterButtons.forEach((button) => {
    button.classList.toggle('is-active', button.dataset.filter === currentFilter);
  });
}

function createTodoElement(todo) {
  const item = document.createElement('li');
  item.className = `todo-item${todo.completed ? ' is-completed' : ''}`;
  item.dataset.testid = 'todo-item';
  item.dataset.todoId = todo.id;

  const checkbox = document.createElement('input');
  checkbox.className = 'todo-checkbox';
  checkbox.type = 'checkbox';
  checkbox.checked = todo.completed;
  checkbox.dataset.testid = 'todo-toggle';
  checkbox.setAttribute('aria-label', `Đánh dấu ${todo.title}`);
  checkbox.addEventListener('change', () => {
    todos = toggleTodo(todos, todo.id);
    persistAndRender();
  });

  const title = document.createElement('span');
  title.className = 'todo-title';
  title.dataset.testid = 'todo-title';
  title.textContent = todo.title;

  const editButton = document.createElement('button');
  editButton.className = 'icon-button';
  editButton.type = 'button';
  editButton.dataset.testid = 'edit-todo-button';
  editButton.textContent = 'Sửa';
  editButton.addEventListener('click', () => showEditForm(item, todo));

  const deleteButton = document.createElement('button');
  deleteButton.className = 'icon-button delete-button';
  deleteButton.type = 'button';
  deleteButton.dataset.testid = 'delete-todo-button';
  deleteButton.textContent = 'Xoá';
  deleteButton.addEventListener('click', () => {
    todos = deleteTodo(todos, todo.id);
    persistAndRender();
  });

  item.append(checkbox, title, editButton, deleteButton);
  return item;
}

function showEditForm(item, todo) {
  const editForm = document.createElement('form');
  editForm.className = 'edit-form';
  editForm.dataset.testid = 'edit-todo-form';

  const editInput = document.createElement('input');
  editInput.type = 'text';
  editInput.value = todo.title;
  editInput.dataset.testid = 'edit-todo-input';
  editInput.setAttribute('aria-label', 'Tên công việc mới');

  const saveButton = document.createElement('button');
  saveButton.className = 'save-button';
  saveButton.type = 'submit';
  saveButton.dataset.testid = 'save-todo-button';
  saveButton.textContent = 'Lưu';

  editForm.append(editInput, saveButton);
  item.replaceChildren(editForm);
  editInput.focus();
  editInput.select();

  editForm.addEventListener('submit', (event) => {
    event.preventDefault();

    try {
      todos = updateTodoTitle(todos, todo.id, editInput.value);
      setError('');
      persistAndRender();
    } catch (error) {
      setError(error.message);
      editInput.focus();
    }
  });
}

function setError(message) {
  todoError.textContent = message;
}

function formatActiveCount(count) {
  return `${count} công việc chưa hoàn thành`;
}

render();
