// Handle registration form submission
document
  .getElementById("registerForm")
  .addEventListener("submit", async function (e) {
    // Prevent default form submission
    e.preventDefault();

    // Get form data from input fields
    const formData = {
      username: document.getElementById("username").value,
      email: document.getElementById("email").value,
      password: document.getElementById("password").value,
    };

    // Send POST request to register endpoint
    const response = await fetch("/auth/register", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(formData),
    });

    // Parse response as JSON
    const data = await response.json();

    if (response.ok) {
      // Show success message
      showMessage(data.message, "success");
      // Redirect to projects page after 1 second
      setTimeout(() => {
        window.location.href = "/projects-page";
      }, 1000);
    } else {
      // Show error message if registration fails
      showMessage(data.error, "error");
    }
  });
