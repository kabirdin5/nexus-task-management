async function logout() {
  const response = await fetch("/auth/logout", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
  });

  if (response.ok) {
    window.location.href = "/";
  }
}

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
} else if (page.includes("/projects-page")) {
  import("./projects/display.js");
} else if (page.includes("/projects/create")) {
  import("./projects/create.js");
} else if (/^\/projects\/\d+$/.test(page)) {
  import("./tasks/display.js");
} else if (page.includes("/tasks/create")) {
  import("./tasks/create.js");
}
