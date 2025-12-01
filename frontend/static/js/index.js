function showMessage(text, type) {
  const messageDiv = document.getElementById("message");
  messageDiv.textContent = text;
  messageDiv.className = `message ${type}`;
}

// AI Generated
function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}

window.escapeHtml = escapeHtml;

const page = window.location.pathname;
if (page.includes("/auth/login")) {
  import("./auth/login.js");
} else if (page.includes("/auth/register")) {
  import("./auth/register.js");
}
