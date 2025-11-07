document.getElementById('registerForm').addEventListener('submit', async function(e) {
    e.preventDefault();
        
    const formData = {
        username: document.getElementById('username').value,
        email: document.getElementById('email').value,
        password: document.getElementById('password').value
    };

    const response = await fetch('/auth/register', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData)
    });
    
    const data = await response.json();
    
    if (response.ok) {
        showMessage('Registration successful!', 'success');
        setTimeout(() => { 
            window.location.href = '/';
        }, 1000);
    } else {
        showMessage(data.error || 'Registration failed!', 'error');
    }
        
    });
    
    function showMessage(text, type) {
        const messageDiv = document.getElementById('message');
        messageDiv.textContent = text;
        messageDiv.className = `message ${type}`;
    }