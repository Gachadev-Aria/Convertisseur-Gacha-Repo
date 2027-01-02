document.addEventListener('DOMContentLoaded', async function() {
    try {
        const response = await fetch('../static/pages/legal/credits.json');
        if (!response.ok) {
            throw new Error(`Fichier JSON introuvable (${response.status})`);
        };
        const data = await response.json();
        window.cgu = data;
    } catch (error) {
        console.error("Erreur lors du chargement du JSON :", error);
    };

    window.langueActuelle = "en"; // Valeur par défaut
    window.traductionsActuelles = {}; // Initialise aussi traductionsActuelles

    chargerTraduction();
});

async function chargerTraduction() {
    try {
        const langue = localStorage.getItem("langue") || "en";
        window.langueActuelle = langue;
        if (!window.cgu || !window.cgu[langue]) {
            console.error("window.cgu ou window.cgu[langue] n'est pas défini !");
            window.langueActuelle = "en";
            initialiserLangue();
        } else {
            window.langueActuelle = langue;
            initialiserLangue();
        };
    } catch (error) {
        console.error("Erreur :", error);
        window.langueActuelle = "en";
        initialiserLangue();
    };
}

// Fonction pour appliquer la langue
function appliquerLangue(langue) {
    const trad = window.cgu[langue] || window.cgu.en;
    window.traductionsActuelles = trad;
    document.title = trad.html;
    document.getElementById("titre").innerHTML = trad.titre;
    document.getElementById("titre1").innerHTML = trad.titre1;
    document.getElementById("c1").innerHTML = trad.c1;
    document.getElementById("titre2").innerHTML = trad.titre2;
    document.getElementById("testeurs").innerHTML = trad.testeurs;
    document.getElementById("UI").innerHTML = trad["UI"];
    document.getElementById("t1").innerHTML = trad.t1;
    document.getElementById("auteurs").innerHTML = trad.auteurs;
    document.getElementById("a1").innerHTML = trad.a1;
    document.getElementById("cgu").innerHTML = trad.cgu;
    document.getElementById("cred").innerHTML = trad.cred;
    document.getElementById("home").innerHTML = trad.home;
};

// Fonction pour initialiser la langue
function initialiserLangue() {
    const langue = localStorage.getItem("langue") || "en";
    window.langueActuelle = langue;
    appliquerLangue(langue);
}

document.getElementById("langue-select").style.display = 'none';
