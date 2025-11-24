async function loadTasks(projectId) {
  try {
    const response = await fetch(`/tasks/${projectId}`);
    const tasks = await response.json();
    const tasksContainer = document.getElementById("tasksList");
    
    tasksContainer.innerHTML = tasks.map((task) => `
      <div class="task-item">
          <h3>${escapeHtml(task.name)}</h3>
          <p>${escapeHtml(task.description || "NA")}</p>
          <small>Created: ${new Date(task.created_at).toLocaleDateString()}</small>
      </div>
      `).join('');
  } catch (error) {
    showMessage("Tasks not found (Error)", "error");
  }
}


document.addEventListener("DOMContentLoaded", function () {
  // AI Generated (4 lines below)
  const pathParts = window.location.pathname.split("/");
  const projectIdIndex = pathParts.indexOf("projects");
  if (projectIdIndex !== -1 && pathParts[projectIdIndex + 1]) {
    const projectId = parseInt(pathParts[projectIdIndex + 1]);
    if (!isNaN(projectId)) {
      loadTasks(projectId);
    }
  }
});