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

    window.langueActuelle = "en"; // Valeur par défaut
    window.traductionsActuelles = {}; // Initialise aussi traductionsActuelles

    chargerTraductions();
});

async function chargerTraductions() {
    try {
        const langue = localStorage.getItem("langue") || "en";
        window.langueActuelle = langue;
        if (!window.accueil || !window.accueil[langue]) {
            console.error("window.accueil ou window.accueil[langue] n'est pas défini !");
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
};

// Fonction pour appliquer la langue
function appliquerLangue(langue) {
    const trad = window.accueil[langue] || window.accueil.en;
    window.traductionsActuelles = trad;
    
    document.getElementById("titre").innerHTML = trad.titre
    document.title = trad.html;
    document.getElementById("cgu").innerHTML = trad.cgu;
    document.getElementById("cred").innerHTML = trad.cred;
    document.getElementById("home").innerHTML = trad.home;
    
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

// Evenement pour changer la langue
document.getElementById("langue-select").addEventListener("click", function() {
    const select = document.getElementById("langue-select");
    const langue = select.value;
    localStorage.setItem("langue", langue);
    appliquerLangue(langue);
});