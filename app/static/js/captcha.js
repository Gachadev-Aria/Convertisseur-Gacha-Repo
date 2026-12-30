function getLangue() {
    try {
        // Essaie de récupérer depuis localStorage
        return localStorage.getItem('userLanguage') || 'en';
        } catch (error) {
        console.warn("Impossible d'accéder à localStorage :", error);
        // Fallback : utilise un cookie ou une valeur par défaut
        const cookieLangue = document.cookie
            .split('; ')
            .find(row => row.startsWith('userLanguage='))
            ?.split('=')[1];
        return cookieLangue || 'en';
    }
}
// Fonction pour charger les données JSON
async function chargerDonnees() {
    try {
        const response = await fetch('../static/pages/captcha.json');
        if (!response.ok) {
            throw new Error(`Fichier JSON introuvable (${response.status})`);
        };
        const data = await response.json();
        window.captcha = data;

        // Récupère la langue
        window.langue = getLangue();

        // Vérifie que window.captcha et window.captcha[window.langue] existent
        if (!window.captcha || !window.captcha[window.langue]) {
            console.error("window.captcha ou window.captcha[window.langue] n'est pas défini !");
            return;
        };

        const trad = window.captcha[window.langue];

        // Met à jour les éléments HTML
        document.getElementById("titre").innerText = trad.titre;
        document.getElementById("corps").innerText = trad.corps;
        document.getElementById("validateButton").innerText = trad.validateButton;
    } catch (error) {
        console.error("Erreur lors du chargement du JSON :", error);
    };
};

// Active le bouton une fois que le CAPTCHA est validé
function onCaptchaSuccess() {
    const validateButton = document.getElementById("validateButton");
    const errorMessage = document.getElementById("errorMessage");
    if (validateButton) validateButton.disabled = false;
    if (errorMessage) errorMessage.textContent = "";
};

// Gère le clic sur le bouton
document.getElementById("validateButton").addEventListener("click", function() {
    const trad = window.captcha[window.langue];
    const response = grecaptcha.getResponse();
    if (response.length > 0) {
        // Envoie le token au backend pour vérification
        const csrfToken = document.querySelector('meta[name="csrf-token"]').content;
            fetch('/verify-recaptcha', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                "X-CSRFToken": csrfToken
            },
            body: JSON.stringify({ token: response }),
        }).then(response => response.json()).then(data => {
            if (data.success) {
                redirigerVers();
            } else {
                alert(trad["invalide"]);
            };
        }).catch(error => {
            console.error("Erreur lors de la vérification :", error);
            alert(trad["erreur_surv"]);
        });
    } else {
        alert(trad.titre);
    };
});

// Redirige vers le formulaire
function redirigerVers() {
    switch (window.langue) {
        case "fr":
        redirigerVersFormulaire("https://docs.google.com/forms/d/e/1FAIpQLSemgLCNqPeFHSxJ1MYEJaQXKPstpPzZP83grGraWSYMxXVsdg/viewform?usp=dialog");
        break;

        case "en":
        redirigerVersFormulaire("https://docs.google.com/forms/d/e/1FAIpQLSfVnp26DoTPZx9CioLSz14-MI-vdjxVNnYKlr368PlIeOVaJQ/viewform?usp=dialog");
        break;
        };
};

// Charge tout au chargement de la page
document.addEventListener('DOMContentLoaded', function() {
chargerDonnees();
});

function redirigerVersFormulaire(form) {
    window.open(form);
};
