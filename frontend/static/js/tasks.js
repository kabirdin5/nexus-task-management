// Load tasks for a project and display them in the Kanban board
document.addEventListener("DOMContentLoaded", async function () {
  try {
    // Get container element for tasks list
    const tasksContainer = document.getElementById("tasksList");
    if (!tasksContainer) {
      return;
    }
    // Get project ID from the container's data attribute
    const projectId = tasksContainer.dataset.projectId;
    // Fetch tasks
    const response = await fetch(`/tasks/${projectId}`);
    // Parse response as JSON
    const tasks = await response.json();
    // Map each task to HTML - escapeHtml prevents XSS
    tasksContainer.innerHTML = tasks
      .map(
        (task) => `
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
      `
      )
      .join("");
  } catch (error) {
    // Show error message if fetch fails
    showMessage(tasks.error, "error");
  }
});

// Handle task creation - get project ID from form's data attribute
document.addEventListener("DOMContentLoaded", function () {
  // Get task form element
  const taskForm = document.getElementById("taskForm");
  if (!taskForm) {
    return;
  }
  // Get project ID from form's data attribute
  const projectId = taskForm.dataset.projectId;
  taskForm.addEventListener("submit", async function (e) {
    // Prevent default form submission
    e.preventDefault();
    // Get form data from input fields
    const formData = {
      name: document.getElementById("taskName").value,
      description: document.getElementById("taskDescription").value,
      // Status comes from dropdown, default to "todo"
      status: document.getElementById("taskStatus")?.value || "todo",
    };
    try {
      // Create task
      const response = await fetch(`/tasks/${projectId}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(formData),
      });
      if (response.ok) {
        // Redirect to project page on success
        window.location.href = `/projects/${projectId}`;
      }
    } catch (error) {
      // Show error message if request fails
      showMessage("Failed to create task (Error)", "error");
    }
  });
});

// Delete Task
async function deleteTask(projectId, taskId) {
  // Confirm deletion with user
  if (!confirm("Are you sure you want to delete this task?")) {
    return;
  }
  try {
    // Send DELETE request to delete task
    const response = await fetch(`/tasks/${projectId}/${taskId}`, {
      method: "DELETE",
      headers: {
        "Content-Type": "application/json",
      },
    });
    if (response.ok) {
      // Redirect to project page on success
      window.location.href = `/projects/${projectId}`;
    }
  } catch (error) {
    // Show error message if request fails
    showMessage("Failed to delete task (Error)", "error");
  }
}

// Handle task editing
document.addEventListener("DOMContentLoaded", function () {
  // Get edit task form element
  const editForm = document.getElementById("editTaskForm");
  if (!editForm) {
    return;
  }
  // Get project ID and task ID
  const projectId = editForm.dataset.projectId;
  const taskId = editForm.dataset.taskId;
  editForm.addEventListener("submit", async function (e) {
    // Prevent default form submission
    e.preventDefault();
    // Get form data from input fields
    const formData = {
      name: document.getElementById("taskName").value,
      description: document.getElementById("taskDescription").value,
      // Include status from dropdown so it updates in the database
      status: document.getElementById("taskStatus").value,
    };
    try {
      // Update task
      const response = await fetch(`/tasks/${projectId}/${taskId}`, {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(formData),
      });
      if (response.ok) {
        // Redirect to project page on success
        window.location.href = `/projects/${projectId}`;
      }
    } catch (error) {
      // Show error message if request fails
      showMessage("Failed to update task (Error)", "error");
    }
  });
});
