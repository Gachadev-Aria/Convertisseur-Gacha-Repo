document.addEventListener('DOMContentLoaded', async function() {
    try {
        const response = await fetch('../static/pages/legal/cgu.json');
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
    document.getElementById("maj").innerHTML = trad.maj;
    document.getElementById("a1").innerHTML = trad.a1;
    document.getElementById("a1-1").innerHTML = trad["a1-1"];
    document.getElementById("a1-2").innerHTML = trad["a1-2"];
    document.getElementById("a2").innerHTML = trad.a2;
    document.getElementById("a2-1").innerHTML = trad["a2-1"];
    document.getElementById("a2-2").innerHTML = trad["a2-2"];
    document.getElementById("a3").innerHTML = trad.a3;
    document.getElementById("a3-1").innerHTML = trad["a3-1"];
    document.getElementById("s1").innerHTML = trad.s1;
    document.getElementById("s2").innerHTML = trad.s2;
    document.getElementById("s3").innerHTML = trad.s3;
    document.getElementById("s4").innerHTML = trad.s4;
    document.getElementById("s5").innerHTML = trad.s5;
    document.getElementById("a3-2").innerHTML = trad["a3-2"];
    document.getElementById("a3-3").innerHTML = trad["a3-3"];
    document.getElementById("a4").innerHTML = trad.a4;
    document.getElementById("a4-1").innerHTML = trad["a4-1"];
    document.getElementById("a4-2").innerHTML = trad["a4-2"];
    document.getElementById("a4-3").innerHTML = trad["a4-3"];
    document.getElementById("a4-4").innerHTML = trad["a4-4"];
    document.getElementById("a5").innerHTML = trad.a5;
    document.getElementById("a5-1").innerHTML = trad["a5-1"];
    document.getElementById("a6").innerHTML = trad.a6;
    document.getElementById("a6-1").innerHTML = trad["a6-1"];
    document.getElementById("a7").innerHTML = trad.a7;
    document.getElementById("a7-1").innerHTML = trad["a7-1"];
    document.getElementById("a8").innerHTML = trad.a8;
    document.getElementById("a8-1").innerHTML = trad["a8-1"];
    document.getElementById("a9").innerHTML = trad.a9;
    document.getElementById("a9-1").innerHTML = trad["a9-1"];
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
