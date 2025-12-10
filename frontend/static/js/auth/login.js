// Handle login form submission
document
  .getElementById("loginForm")
  .addEventListener("submit", async function (e) {
    // Prevent default form submission
    e.preventDefault();

    // Get form data from input fields
    const formData = {
      username: document.getElementById("username").value,
      password: document.getElementById("password").value,
    };

    try {
      // Send POST request to login endpoint
      const response = await fetch("/auth/login", {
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
        // Show error message if login fails
        showMessage(data.error, "error");
      }
    } catch (error) {
      // Show error message if request fails
      showMessage("Error: " + error.message, "error");
    }
  });
