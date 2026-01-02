const rangevalue = document.querySelector(".slider .price-slider");
const rangeInputs = document.querySelectorAll(".range-input input");
const priceInputs = document.querySelectorAll(".price-input input");

const step = 10;

window.addEventListener('DOMContentLoaded', () => {
    const minVal = parseInt(document.querySelector('.min-input').value);
    const maxVal = parseInt(document.querySelector('.max-input').value);

    const rangeInputs = document.querySelectorAll(".range-input input");
    const rangevalue = document.querySelector(".slider .price-slider");

    rangeInputs[0].value = minVal;
    rangeInputs[1].value = maxVal;

    rangevalue.style.left = `${(minVal / rangeInputs[0].max) * 100}%`;
    rangevalue.style.right = `${100 - (maxVal / rangeInputs[1].max) * 100}%`;
});


function roundStep(value, step) {
    return Math.round(value / step) * step;
}

priceInputs.forEach((input, idx) => {
    input.addEventListener("input", () => {
        let minVal = roundStep(parseInt(priceInputs[0].value), step);
        let maxVal = roundStep(parseInt(priceInputs[1].value), step);

        if (minVal < 0) minVal = 0;
        if (maxVal > 1000) maxVal = 1000;
        if (minVal > maxVal) minVal = maxVal;

        priceInputs[0].value = minVal;
        priceInputs[1].value = maxVal;

        rangeInputs[0].value = minVal;
        rangeInputs[1].value = maxVal;

        rangevalue.style.left = `${(minVal / rangeInputs[0].max) * 100}%`;
        rangevalue.style.right = `${100 - (maxVal / rangeInputs[1].max) * 100}%`;
    });
});

rangeInputs.forEach((input, idx) => {
    input.addEventListener("input", () => {
        let minVal = roundStep(parseInt(rangeInputs[0].value), step);
        let maxVal = roundStep(parseInt(rangeInputs[1].value), step);

        if (minVal > maxVal) {
            if (input.className === "min-range") minVal = maxVal;
            else maxVal = minVal;
        }

        priceInputs[0].value = minVal;
        priceInputs[1].value = maxVal;

        rangevalue.style.left = `${(minVal / rangeInputs[0].max) * 100}%`;
        rangevalue.style.right = `${100 - (maxVal / rangeInputs[1].max) * 100}%`;
    });
});
