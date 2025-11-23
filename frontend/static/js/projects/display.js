document.addEventListener('DOMContentLoaded', function() {
    loadProjects();
});

async function loadProjects() {
    try {
        const response = await fetch('/projects');
        const projects = await response.json();
        
        const projectsContainer = document.getElementById('projectsList');
        if (projectsContainer) {
            if (projects.length === 0) {
                projectsContainer.innerHTML = '<p>No projects yet. Create your first project!</p>';
            } else {
                projectsContainer.innerHTML = projects.map(project => `
                    <div class="project-item">
                        <h3>${escapeHtml(project.name)}</h3>
                        <p>${escapeHtml(project.description || 'No description')}</p>
                        <small>Created: ${new Date(project.created_at).toLocaleDateString()}</small>
                    </div>
                `).join('');
            }
        }
    } catch (error) {
        showMessage('Error loading projects', 'error');
    }
}
