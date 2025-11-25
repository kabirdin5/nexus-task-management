// Display Tasks
async function displayTasks(projectId) {
  try {
    const response = await fetch(`/tasks/${projectId}`);
    const tasks = await response.json();
    const tasksContainer = document.getElementById("tasksList");
    
    tasksContainer.innerHTML = tasks.map((task) => `
      <div class="task-item">
          <h3>${escapeHtml(task.name)}</h3>
          <p>${escapeHtml(task.description || "NA")}</p>
          <small>Status: ${escapeHtml(task.status)}</small>
      </div>
      `).join('');
  } catch (error) {
    showMessage(tasks.error, "error");
  }
}

document.addEventListener("DOMContentLoaded", function () {
  // AI Generated (4 lines below)
  const pathParts = window.location.pathname.split("/");
  const projectIdIndex = pathParts.indexOf("projects");
  if (projectIdIndex !== -1 && pathParts[projectIdIndex + 1]) {
    const projectId = parseInt(pathParts[projectIdIndex + 1]);
    if (!isNaN(projectId)) {
      displayTasks(projectId);
    }
  }
});


// Create Task
document.addEventListener("DOMContentLoaded", function () {
  // AI Generated (3 lines below)
  const pathParts = window.location.pathname.split("/");
  const projectIdIndex = pathParts.indexOf("create");
  const projectId = parseInt(pathParts[projectIdIndex + 1]);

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