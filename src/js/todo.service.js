export function createTodo(title) {
  const normalizedTitle = normalizeTitle(title);

  if (!normalizedTitle) {
    throw new Error('Tên công việc không được để trống.');
  }

  return {
    id: crypto.randomUUID(),
    title: normalizedTitle,
    completed: false,
    createdAt: new Date().toISOString()
  };
}

export function toggleTodo(todos, todoId) {
  return todos.map((todo) => {
    if (todo.id !== todoId) {
      return todo;
    }

    return {
      ...todo,
      completed: !todo.completed
    };
  });
}

export function updateTodoTitle(todos, todoId, title) {
  const normalizedTitle = normalizeTitle(title);

  if (!normalizedTitle) {
    throw new Error('Tên công việc không được để trống.');
  }

  return todos.map((todo) => {
    if (todo.id !== todoId) {
      return todo;
    }

    return {
      ...todo,
      title: normalizedTitle
    };
  });
}

export function deleteTodo(todos, todoId) {
  return todos.filter((todo) => todo.id !== todoId);
}

export function filterTodos(todos, filter) {
  switch (filter) {
    case 'active':
      return todos.filter((todo) => !todo.completed);
    case 'completed':
      return todos.filter((todo) => todo.completed);
    case 'all':
    default:
      return todos;
  }
}

export function countActiveTodos(todos) {
  return todos.filter((todo) => !todo.completed).length;
}

function normalizeTitle(title) {
  return String(title ?? '').trim();
}
