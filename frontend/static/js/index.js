// Display message to user (success or error)
function showMessage(text, type) {
  const messageDiv = document.getElementById("message");
  messageDiv.textContent = text;
  // Set message type class (success or error)
  messageDiv.className = `message ${type}`;
}

// AI Generated
// Escape HTML to prevent XSS attacks
function escapeHtml(text) {
  const div = document.createElement("div");
  // Set text content (browser automatically escapes HTML)
  div.textContent = text;
  // Return escaped HTML
  return div.innerHTML;
}

// Make escapeHtml available globally
window.showMessage = showMessage;
window.escapeHtml = escapeHtml;

// Get current page path
const page = window.location.pathname;
// Import login script if on login page
if (page.includes("/auth/login")) {
  import("./auth/login.js");
} else if (page.includes("/auth/register")) {
  // Import register script if on register page
  import("./auth/register.js");
}
