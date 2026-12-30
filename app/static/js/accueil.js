const dico = new Map()
dico.set("button1", 'GL_GC') 
dico.set("button2", 'GC_GL2') 
dico.set("button3", 'GL_GL2') 
dico.set("button4", 'GC_GN') 
dico.set("button5", 'GL_GN')

for (const [button, chemin] of dico) {
    console.log(chemin)
    document.getElementById(button).addEventListener("click", function() {
        window.location.href = chemin;
    });
};

document.addEventListener('DOMContentLoaded', async function() {
    try {
        const response = await fetch('../static/pages/accueil.json');
        if (!response.ok) {
            throw new Error(`Fichier JSON introuvable (${response.status})`);
        };
        const data = await response.json();
        window.accueil = data;
        console.log("JSON chargé avec succès");
    } catch (error) {
        console.error("Erreur lors du chargement du JSON :", error);
    };

    window.langueActuelle = "fr"; // Valeur par défaut
    window.traductionsActuelles = {}; // Initialise aussi traductionsActuelles

    chargerTraductions();
});

async function chargerTraductions() {
    try {
        const langue = localStorage.getItem("langue") || "fr";
        window.langueActuelle = langue;
        if (!window.accueil || !window.accueil[langue]) {
            console.error("window.accueil ou window.accueil[langue] est undefined !");
            window.langueActuelle = "fr";
            initialiserLangue();
        } else {
            window.langueActuelle = langue;
            initialiserLangue();
        };
    } catch (error) {
        console.error("Erreur :", error);
        window.langueActuelle = "fr";
        initialiserLangue();
    };	
};

// Fonction pour appliquer la langue
function appliquerLangue(langue) {
    const trad = window.accueil[langue] || window.accueil.fr;
    window.traductionsActuelles = trad;
    
    document.getElementById("titre").innerHTML = trad.titre
    document.title = trad.html
    
    window.traductionsActuelles = trad;
    localStorage.setItem('userLanguage', langue);
};

// Fonction pour initialiser la langue
function initialiserLangue() {
    const langue = localStorage.getItem("langue") || "en";
    window.langueActuelle = langue;
    document.getElementById("langue-select").value = langue;
    appliquerLangue(langue);
}

// Fonction pour changer la langue
function changerLangue() {
    const select = document.getElementById("langue-select");
    const langue = select.value;
    localStorage.setItem("langue", langue);
    appliquerLangue(langue);
}
