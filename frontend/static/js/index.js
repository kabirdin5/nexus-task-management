async function logout() {
    const response = await fetch('/auth/logout', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        }
    });
    
    if (response.ok) {
        window.location.href = '/';
    }
}


function showMessage(text, type) {
        const messageDiv = document.getElementById('message');
        messageDiv.textContent = text;
        messageDiv.className = `message ${type}`;
    }


const page = window.location.pathname;
if (page.includes('/auth/login')) {
    import('./auth/login.js');
} else if (page.includes('/auth/register')) {
    import('./auth/register.js');
}
