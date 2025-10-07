// Example: simple alert for button clicks
document.addEventListener("DOMContentLoaded", () => {
    const buttons = document.querySelectorAll(".btn");
    buttons.forEach(btn => {
        btn.addEventListener("click", () => {
            console.log(`Button "${btn.textContent}" clicked.`);
        });
    });
});
