// Display Projects
document.addEventListener('DOMContentLoaded', async function() {
    try {
        const response = await fetch('/projects');
        const projects = await response.json();
        
        const projectsContainer = document.getElementById('projectsList');
        projectsContainer.innerHTML = projects.map(project => `
            <a href="/projects/${project.id}" class="project-item">
                <div>
                    <h3>${escapeHtml(project.name)}</h3>
                    <p>${escapeHtml(project.description || ' ')}</p>
                    <small>Created: ${new Date(project.created_at).toLocaleDateString()}</small>
                </div>
            </a>
            <a href="/projects/${project.id}/edit">Edit</a>
            <form method="GET" action="/projects/${project.id}/delete" 
                    onsubmit="return confirm('Are you sure you want to delete this project?');">
                <button type="submit">Delete</button>
            </form>
        `).join('');
    } catch (error) {
        showMessage(projects.error, 'error');
    }
});


// Create Project
document.addEventListener('DOMContentLoaded', function() {
    const projectForm = document.getElementById('projectForm');
    if (!projectForm) {
        return;
    }
    projectForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        const formData = {
            name: document.getElementById('projectName').value,
            description: document.getElementById('projectDescription').value
        };
        try {
            const response = await fetch('/projects', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });            
            if (response.ok) {
                window.location.href = '/projects-page';
            } 
        } catch (error) {
            showMessage('Failed to create project (Error)', 'error');
        }
    });
});


// Delete Project
async function deleteProject(projectId) {
    if (!confirm('Are you sure you want to delete this project?')) {
        return;
    }
    try {
        const response = await fetch(`/projects/${projectId}`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json',
            }
        });        
        if (response.ok) {
            location.reload();
        }
    } catch (error) {
        showMessage('Failed to delete project (Error)', 'error');
    }
}


// Edit Project
document.addEventListener("DOMContentLoaded", function () {
    const editForm = document.getElementById('editProjectForm');
    if (!editForm) {
        return;
    }
    const projectId = editForm.dataset.projectId;
    editForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        const formData = {
            name: document.getElementById('projectName').value,
            description: document.getElementById('projectDescription').value
        };
        try {
            const response = await fetch(`/projects/${projectId}`, {
                method: 'PUT',
                headers: {
                'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });                
            if (response.ok) {
                window.location.href = '/projects-page'; 
            } 
        } catch (error) {
            showMessage('Failed to update project (Error)', 'error');
        }
    });
});