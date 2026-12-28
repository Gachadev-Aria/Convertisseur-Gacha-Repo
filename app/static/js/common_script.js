function redirigerACCUEIL() {
    window.location.href = '/'
}
function redirigerCAPTCHA() {
    window.location.href = '/captcha'
}

function copierResultat(textareaId) {
    const textarea = document.getElementById(textareaId);
    textarea.select();
    navigator.clipboard.writeText(textarea.value)
    .catch(err => {
            console.error("Erreur lors de la copie:", err);
    });
}

// Pour la modale
// const modal = document.getElementById("tutorialModal");
// const buttoninfo = document.getElementById("buttoninfo");
// const carouselInner = document.getElementById("carouselInner");
// const prevBtn = document.getElementById("prevBtn");
// const nextBtn = document.getElementById("nextBtn");
// const stepCounter = document.getElementById("stepCounter");

// Variables pour le carrousel
// let currentStep = 0;
// const totalSteps = carouselInner.children.length;

// Ouvrir la modale
// buttoninfo.addEventListener("click", () => {
//    modal.style.display = "block";
// });

// Fermer la modale en cliquant en dehors
// window.addEventListener("click", (event) => {
//    if (event.target === modal) {
//        modal.style.display = "none";
//    }
// });

// Navigation dans le carrousel
// function updateCarousel() {
//    carouselInner.style.transform = `translateX(-${currentStep * 100}%)`;
//    stepCounter.textContent = `${currentStep + 1}/${totalSteps}`;
// }

// prevBtn.addEventListener("click", () => {
//    if (currentStep > 0) {
//        currentStep--;
//        updateCarousel();
//    }
// });

// nextBtn.addEventListener("click", () => {
//    if (currentStep < totalSteps - 1) {
//        currentStep++;
//        updateCarousel();
//    }
// });

// Initialisation
// updateCarousel();