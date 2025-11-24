document.addEventListener('DOMContentLoaded', async function() {
    try {
        const response = await fetch('/projects');
        const projects = await response.json();
        
        const projectsContainer = document.getElementById('projectsList');
        projectsContainer.innerHTML = projects.map(project => `
            <a href="/projects/${project.id}" class="project-item">
                <div>
                    <h3>${escapeHtml(project.name)}</h3>
                    <p>${escapeHtml(project.description || 'No description')}</p>
                    <small>Created: ${new Date(project.created_at).toLocaleDateString()}</small>
                </div>
            </a>
        `).join('');
    } catch (error) {
        showMessage('Projects not found (Error)', 'error');
    }
});