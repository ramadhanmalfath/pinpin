const buttons = document.querySelectorAll(".card button");

buttons.forEach(button => {
    button.addEventListener("click", () => {
        alert("Terima kasih telah memilih iPhone ini. Silakan login untuk melanjutkan proses sewa.");
    });
});

document.querySelector(".login-btn").addEventListener("click", () => {
    alert("Menu Login akan dibuka.");
});