document.addEventListener("DOMContentLoaded", () => {
    const sidebar = document.getElementById("sidebar");
    const toggleButton = document.getElementById("toggleSidebar");
    const menuTexts = document.querySelectorAll(".menu-text");

    if (!sidebar || !toggleButton) return;

    toggleButton.addEventListener("click", () => {
        sidebar.classList.toggle("w-60");
        sidebar.classList.toggle("w-15");

        menuTexts.forEach(text => {
            text.classList.toggle("hidden");
        });
    });
});