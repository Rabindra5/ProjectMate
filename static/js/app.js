/* Small progressive enhancements; every form remains usable without JavaScript. */
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-confirm]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      if (!window.confirm(form.dataset.confirm)) event.preventDefault();
    });
  });
  document.querySelectorAll("[data-submit-once]").forEach((form) => {
    form.addEventListener("submit", () => {
      const button = form.querySelector("button[type=submit]");
      if (button) button.disabled = true;
    });
  });
});

// Automatically dismiss success and informational messages.
function dismissAlerts() {
    document.querySelectorAll(".alert-success, .alert-info")
        .forEach((alert) => {
            setTimeout(() => {
                if (alert.isConnected) {
                    bootstrap.Alert.getOrCreateInstance(alert).close();
                }
            }, 5000);
        });
}

if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", dismissAlerts);
} else {
    dismissAlerts();
}
