document.addEventListener('DOMContentLoaded', async function() {
    try {
        const response1 = await fetch('../static/pages/gc_gn.json');
        const response2 = await fetch('../static/convertion/rapport.json');
        if (!response1.ok) {
            throw new Error(`Fichier JSON1 introuvable (${response1.status})`);
        }
        if (!response2.ok) {
            throw new Error(`Fichier JSON2 introuvable (${response2.status})`);
        }
        const data1 = await response1.json();
        const data2 = await response2.json();
        window.gc_gn = data1;
        window.rapport= data2;
        console.log("JSON chargés avec succès");
    } catch (error) {
        console.error("Erreur lors du chargement des JSON :", error);
    }

    window.langueActuelle = "en"; // Valeur par défaut
    window.traductionsActuelles = {}; // Initialise aussi traductionsActuelles

    chargerTraductions();
});

async function chargerTraductions() {
    try {
        const langue = localStorage.getItem("langue") || "en";
        window.langueActuelle = langue;
        // Vérifie que window.GC_GN existe
        if (!window.gc_gn || !window.gc_gn[langue]) {
            console.error("window.gc_gn ou window.gc_gn[langue] est undefined !");
            window.langueActuelle = "en";
            initialiserLangue();
        } else {
            window.langueActuelle = langue;
            initialiserLangue();
        }
    } catch (error) {
        console.error("Erreur :", error);
        window.langueActuelle = "en";
        initialiserLangue();
    }		
}

// Fonction pour appliquer la langue
function appliquerLangue(langue) {
    const trad = window.gc_gn[langue] || window.gc_gn.en;
    window.traductionsActuelles = trad;
    
    // Met à jour les éléments HTML
    document.getElementById("titre").innerHTML = trad.titre;
    document.title = trad.html;
    document.getElementById("CodeGC").textContent = trad.CodeGC;
    document.getElementById("button1").textContent = trad.button1;
    document.getElementById("rapport").textContent = trad.rapport;
    document.getElementById("button3").textContent = trad.button3;
    document.getElementById("CodeGN").textContent = trad.CodeGN;
    document.getElementById("button2").textContent = trad.button2;
    document.getElementById("download").textContent = trad.download;
    document.getElementById("form").textContent = trad.form;
    document.getElementById("explications").innerHTML = trad.explications;
    document.getElementById("cgu").innerHTML = trad.cgu;
    document.getElementById("cred").innerHTML = trad.cred;
    document.getElementById("home").innerHTML = trad.home;
    document.getElementById("GLGC").innerHTML = trad["GLGC"];
    document.getElementById("GLGL2").innerHTML = trad["GLGL2"];
    document.getElementById("GCGL2").innerHTML = trad["GCGL2"];
    document.getElementById("GLGN").innerHTML = trad["GLGN"];
    document.getElementById("GCGN").innerHTML = trad["GCGN"];
    
    window.traductionsActuelles = trad;
    localStorage.setItem('userLanguage', langue);
}

// Fonction pour initialiser la langue
function initialiserLangue() {
    const langue = localStorage.getItem("langue") || "en";
    window.langueActuelle = langue;
    appliquerLangue(langue);
}

function copierResultat(textareaId) {
    const textarea = document.getElementById(textareaId);
    textarea.select();
    navigator.clipboard.writeText(textarea.value)
    .catch(err => {
            console.error("Erreur lors de la copie:", err);
    });
}

async function convertirCode() {
    const langue = window.langueActuelle || "en";
    const trad = window.rapport[langue];

    // Initialise le contenu des resultat
    document.getElementById("resultat1Textarea").value = "";
    document.getElementById("resultat3Textarea").value = "";

    let resultat3Textarea = "";

    const codeGC = document.getElementById("codeInput").value;
    if (!codeGC.trim()) {
        document.getElementById("resultat3Textarea").value = `${trad.code_gc_vide}`;
        return;
        };
    
    const csrfToken = document.querySelector('meta[name="csrf-token"]').content;

    const errors = [];

    if (errors.length > 0) {
        alert("Erreurs:\n" + errors.join("\n"));
        return;
    };
    
    console.log("Données envoyées :", { langue: langue, code_gc: codeGC});
    // Envoie les données pour conversion et attend la réponse
    const response = await fetch('GC_GN/convertir-GC-GN', {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-CSRFToken": csrfToken},
        body: JSON.stringify({langue: langue, code_gc: codeGC})
    });
    // Affiche le statut et le contenu brut
    console.log("Statut HTTP :", response.status);
    if (!response.ok) {
        const errorData = await response.json();
        if (response.status === 429) {
            resultat3Textarea = `${errorData.error}\n\n`;
            document.getElementById("resultat3Textarea").value = resultat3Textarea.trim();
            return;
            };
        resultat3Textarea = `${trad.erreur.conversion} ${errorData.error}\n\n`;
        document.getElementById("resultat3Textarea").value = resultat3Textarea.trim();
        return;
    };

    const retour = await response.json();
    console.log("Données reçues :", retour);
    
    try {
        
        if (retour.error) {
            resultat3Textarea += `${trad.code_gC_non_reçu} ${retour.error}\n\n`;
        };
    
        // Ajoute le message si il existe
        const messageFromPython = retour.rapport || "";
        if (messageFromPython.trim() !== "") {
            resultat3Textarea += `${trad.message}\n${messageFromPython}\n\n`;
        };
        
        // Supprime les sauts de ligne en trop à la fin
        resultat3Textarea = resultat3Textarea.trim();

        // Met à jour les textareas
        document.getElementById("resultat1Textarea").value = retour.code_gn || "";
        document.getElementById("resultat3Textarea").value = resultat3Textarea;

    } catch (error) {
        // Gère les erreurs réseau (ex: problème de connexion)
        resultat3Textarea += `${trad.erreur.reseau} ${error.message}\n\n`;
        document.getElementById("resultat3Textarea").value = resultat3Textarea.trim();
    };
};

async function download() {
    
    const codeGN = document.getElementById("resultat1Textarea").value;
    const csrfToken = document.querySelector('meta[name="csrf-token"]').content;

    console.log("Données envoyées :", { codeGN: codeGN });
    fetch('GC_GN/download', {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-CSRFToken": csrfToken},
        body: JSON.stringify({ codeGN: codeGN })
    }).then(response => {
        if (!response.ok) throw new Error("Erreur serveur");

        const disposition = response.headers.get("Content-Disposition");
        let nomFichier = "codeOC_GL2.txt"; 
        if (disposition && disposition.includes("filename=")) {
            nomFichier = disposition.split("filename=")[1].replace(/"/g, "").trim();
        }
        return response.blob().then(blob => ({ blob, nomFichier }));
    }).then(({ blob, nomFichier })=> {
        // Créer un lien temporaire pour déclencher le téléchargement
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = nomFichier;
        document.body.appendChild(a);
        a.click();
        a.remove();
        URL.revokeObjectURL(url);        // nettoyage
    }).catch(err => console.error(err));
};

document.getElementById("button1").addEventListener("click", function() {
    convertirCode();
});
document.getElementById("download").addEventListener("click", function() {
    download();
});
document.getElementById("button2").addEventListener("click", function() {
    copierResultat('resultat1Textarea');
});
document.getElementById("button3").addEventListener("click", function() {
    copierResultat('resultat3Textarea');
});

document.getElementById("langue-select").style.display = 'none';
