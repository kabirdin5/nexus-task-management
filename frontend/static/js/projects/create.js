document.addEventListener('DOMContentLoaded', function() {
    const projectForm = document.getElementById('projectForm');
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