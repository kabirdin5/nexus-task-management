// Load and display all projects for the current user
document.addEventListener("DOMContentLoaded", async function () {
  try {
    // Fetch projects from API
    const response = await fetch("/projects");
    // Parse response as JSON
    const projects = await response.json();

    // Get container element for projects list
    const projectsContainer = document.getElementById("projectsList");
    // Map each project to HTML - escapeHtml prevents XSS
    projectsContainer.innerHTML = projects
      .map(
        (project) => `
            <a href="/projects/${project.id}" class="project-item">
                <div>
                    <h3>${escapeHtml(project.name)}</h3>
                    <p>${escapeHtml(project.description || " ")}</p>
                    <small>Created: ${new Date(
                      project.created_at
                    ).toLocaleDateString()}</small>
                </div>
            </a>
            <a href="/projects/${project.id}/edit">Edit</a>
            <form method="GET" action="/projects/${project.id}/delete" 
                    onsubmit="return confirm('Are you sure you want to delete this project?');">
                <button type="submit">Delete</button>
            </form>
        `
      )
      .join("");
  } catch (error) {
    // Show error message if fetch fails
    showMessage(projects.error, "error");
  }
});

// Handle project creation form submission
document.addEventListener("DOMContentLoaded", function () {
  // Get project form element
  const projectForm = document.getElementById("projectForm");
  // Exit early if form doesn't exist on this page
  if (!projectForm) {
    return;
  }
  projectForm.addEventListener("submit", async function (e) {
    // Prevent default form submission
    e.preventDefault();
    // Get form data from input fields
    const formData = {
      name: document.getElementById("projectName").value,
      description: document.getElementById("projectDescription").value,
    };
    try {
      // Send POST request to create project
      const response = await fetch("/projects", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(formData),
      });
      if (response.ok) {
        // Redirect to projects page on success
        window.location.href = "/projects-page";
      }
    } catch (error) {
      // Show error message if request fails
      showMessage("Failed to create project (Error)", "error");
    }
  });
});

// Delete Project
async function deleteProject(projectId) {
  // Confirm deletion with user
  if (!confirm("Are you sure you want to delete this project?")) {
    return;
  }
  try {
    // Send DELETE request to delete project
    const response = await fetch(`/projects/${projectId}`, {
      method: "DELETE",
      headers: {
        "Content-Type": "application/json",
      },
    });
    if (response.ok) {
      // Reload page on success
      location.reload();
    }
  } catch (error) {
    // Show error message if request fails
    showMessage("Failed to delete project (Error)", "error");
  }
}

// Handle project edit form
document.addEventListener("DOMContentLoaded", function () {
  // Get edit project form element
  const editForm = document.getElementById("editProjectForm");
  if (!editForm) {
    return;
  }
  // Project ID is stored in data-project-id attribute on the form
  const projectId = editForm.dataset.projectId;
  editForm.addEventListener("submit", async function (e) {
    // Prevent default form submission
    e.preventDefault();
    // Get form data from input fields
    const formData = {
      name: document.getElementById("projectName").value,
      description: document.getElementById("projectDescription").value,
    };
    try {
      // Send PUT request to update project
      const response = await fetch(`/projects/${projectId}`, {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(formData),
      });
      if (response.ok) {
        // Redirect to projects page on success
        window.location.href = "/projects-page";
      }
    } catch (error) {
      // Show error message if request fails
      showMessage("Failed to update project (Error)", "error");
    }
  });
});
