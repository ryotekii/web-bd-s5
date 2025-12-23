const rangevalue = document.querySelector(".slider .price-slider");
const rangeInputvalue = document.querySelectorAll(".range-input input");

let priceGap = 0;
let step = 10; // pas du slider

function roundStep(value, step) {
    return Math.round(value / step) * step;
}

const priceInputvalue = document.querySelectorAll(".price-input input");
for (let i = 0; i < priceInputvalue.length; i++) {
    priceInputvalue[i].addEventListener("input", e => {

        let minp = roundStep(parseInt(priceInputvalue[0].value), step);
        let maxp = roundStep(parseInt(priceInputvalue[1].value), step);
        let diff = maxp - minp;

        if (minp < 0) {
            alert("minimum price cannot be less than 0");
            priceInputvalue[0].value = 0;
            minp = 0;
        }

        if (maxp > 1000) {
            alert("maximum price cannot be greater than 1000");
            priceInputvalue[1].value = 1000;
            maxp = 1000;
        }

        if (minp > maxp - priceGap) {
            minp = maxp - priceGap;
            minp = Math.max(minp, 0);
            priceInputvalue[0].value = minp;
        }

        if (diff >= priceGap && maxp <= rangeInputvalue[1].max) {
            if (e.target.className === "min-input") {
                rangeInputvalue[0].value = minp;
                let value1 = rangeInputvalue[0].max;
                rangevalue.style.left = `${(minp / value1) * 100}%`;
            } else {
                rangeInputvalue[1].value = maxp;
                let value2 = rangeInputvalue[1].max;
                rangevalue.style.right = `${100 - (maxp / value2) * 100}%`;
            }
        }
    });

    for (let i = 0; i < rangeInputvalue.length; i++) {
        rangeInputvalue[i].addEventListener("input", e => {
            let minVal = roundStep(parseInt(rangeInputvalue[0].value), step);
            let maxVal = roundStep(parseInt(rangeInputvalue[1].value), step);

            let diff = maxVal - minVal;

            if (diff < priceGap) {
                if (e.target.className === "min-range") {
                    rangeInputvalue[0].value = maxVal - priceGap;
                } else {
                    rangeInputvalue[1].value = minVal + priceGap;
                }
            } else {
                priceInputvalue[0].value = minVal;
                priceInputvalue[1].value = maxVal;
                rangevalue.style.left = `${(minVal / rangeInputvalue[0].max) * 100}%`;
                rangevalue.style.right = `${100 - (maxVal / rangeInputvalue[1].max) * 100}%`;
            }
        });
    }
}