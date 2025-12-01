// Display Tasks
document.addEventListener("DOMContentLoaded", async function () {
  try {
    const tasksContainer = document.getElementById("tasksList");
    if (!tasksContainer) {
        return;
    }
    const projectId = tasksContainer.dataset.projectId;
    const response = await fetch(`/tasks/${projectId}`);
    const tasks = await response.json();
    tasksContainer.innerHTML = tasks.map((task) => `
      <div class="task-item">
          <h3>${escapeHtml(task.name)}</h3>
          <p>${escapeHtml(task.description || " ")}</p>
          <small>Status: ${escapeHtml(task.status)}</small>
      </div>
      <a href="/tasks/${projectId}/${task.id}/edit">Edit</a>
      <form method="GET" action="/tasks/${projectId}/${task.id}/delete" 
          onsubmit="return confirm('Are you sure you want to delete this task?');">
        <button type="submit">Delete</button>
      </form> 
      `).join('');
  } catch (error) {
    showMessage(tasks.error, "error");
  } 
});


// Create Task
document.addEventListener("DOMContentLoaded", function () {
  const taskForm = document.getElementById('taskForm');
  if (!taskForm) {
    return;
  }
  const projectId = taskForm.dataset.projectId;
  taskForm.addEventListener("submit", async function (e) {
    e.preventDefault();
    const formData = {
      name: document.getElementById("taskName").value,
      description: document.getElementById("taskDescription").value,
      status: "todo",
    };
    console.log(formData);
    try {
      const response = await fetch(`/tasks/${projectId}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(formData),
      });
      if (response.ok) {
        window.location.href = `/projects/${projectId}`;
      }
    } catch (error) {
      showMessage("Failed to create task (Error)", "error");
    }
  });
});


// Delete Task
async function deleteTask(projectId, taskId) {
  if (!confirm('Are you sure you want to delete this task?')) {
      return;
  }
  try {
      const response = await fetch(`/tasks/${projectId}/${taskId}`, {
          method: 'DELETE',
          headers: {
              'Content-Type': 'application/json',
          }
      });        
      if (response.ok) {
          window.location.href = `/projects/${projectId}`;
      }
  } catch (error) {
      showMessage('Failed to delete task (Error)', 'error');
  }
}


// Edit Task
document.addEventListener("DOMContentLoaded", function () {
  const editForm = document.getElementById('editTaskForm');
  if (!editForm) {
    return;
  }
  const projectId = editForm.dataset.projectId;
  const taskId = editForm.dataset.taskId;
  editForm.addEventListener('submit', async function(e) {
      e.preventDefault();
      const formData = {
          name: document.getElementById('taskName').value,
          description: document.getElementById('taskDescription').value,
          status: document.getElementById('taskStatus').value,
      };
      try {
          const response = await fetch(`/tasks/${projectId}/${taskId}`, {
              method: 'PUT',
              headers: {
              'Content-Type': 'application/json',
              },
              body: JSON.stringify(formData)
          });                
          if (response.ok) {
              window.location.href = `/projects/${projectId}`; 
          } 
      } catch (error) {
          showMessage('Failed to update task (Error)', 'error');
      }
  });
});