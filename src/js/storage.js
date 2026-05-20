const STORAGE_KEY = 'ai-cicd-html-js-todo.todos';

export function loadTodos() {
  const rawTodos = localStorage.getItem(STORAGE_KEY);

  if (!rawTodos) {
    return [];
  }

  try {
    const parsedTodos = JSON.parse(rawTodos);
    return Array.isArray(parsedTodos) ? parsedTodos : [];
  } catch {
    return [];
  }
}

export function saveTodos(todos) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(todos));
}

export function clearTodos() {
  localStorage.removeItem(STORAGE_KEY);
}

export { STORAGE_KEY };
