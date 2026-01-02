document.addEventListener("click", (e) => {
    if (e.target.matches(".qty-plus, .qty-minus")) {
        const container = e.target.closest(".quantite");
        const input = container.querySelector("input[type='number']");

        let value = parseInt(input.value, 10) || 1;

        if (e.target.classList.contains("qty-plus") && value < 10) {
            value++;
        }

        if (e.target.classList.contains("qty-minus") && value > 1) {
            value--;
        }

        input.value = value;
    }
});
