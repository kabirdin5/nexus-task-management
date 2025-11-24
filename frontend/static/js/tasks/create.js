document.addEventListener("DOMContentLoaded", function () {
    // AI Generated (3 lines below)
    const pathParts = window.location.pathname.split("/");
    const projectIdIndex = pathParts.indexOf("create");
    const projectId = parseInt(pathParts[projectIdIndex + 1]);

    taskForm.addEventListener("submit", async function (e) {
      e.preventDefault();
      const formData = {
        name: document.getElementById("taskName").value,
        description: document.getElementById("taskDescription").value,
      };
      console.log(formData);
      try {
        const response = await fetch(`/tasks/${projectId}`, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(formData),
        });
        if (response.ok) {
          window.location.href = `/projects/${projectId}`;
        } 
        else {
            showMessage("test");
        }
      } catch (error) {
        showMessage("Failed to create task (Error)", "error");
      }
    });
});
