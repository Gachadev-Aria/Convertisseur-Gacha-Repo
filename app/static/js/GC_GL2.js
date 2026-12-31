
document.addEventListener('DOMContentLoaded', async function() {
    try {
        const response1 = await fetch('../static/pages/gc_gl2.json');
        const response2 = await fetch('../static/convertion/rapport.json');
        if (!response1.ok) {
            throw new Error(`Fichier JSON1 introuvable (${response1.status})`);
        };
        if (!response2.ok) {
            throw new Error(`Fichier JSON2 introuvable (${response2.status})`);
        };
        const data1 = await response1.json();
        const data2 = await response2.json();
        window.gc_gl2 = data1;
        window.rapport = data2;
    } catch (error) {
        console.error("Erreur lors du chargement des JSON :", error);
    };

    window.langueActuelle = "en"; // Valeur par défaut
    window.traductionsActuelles = {}; // Initialise aussi traductionsActuelles

    chargerTraductions();
});

async function chargerTraductions() {
    try {
        const langue = localStorage.getItem("langue") || "en";
        window.langueActuelle = langue;
        // Vérifie que window.GC_GL2 existe
        if (!window.gc_gl2 || !window.gc_gl2[langue]) {
            console.error("window.gc_gl2 ou window.gc_gl2[langue] est undefined !");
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
    const trad = window.gc_gl2[langue] || window.gc_gl2.en;
    window.traductionsActuelles = trad;
    
    // Met à jour les éléments HTML
    document.getElementById("titre").innerHTML = trad.titre;
    document.title = trad.html;
    document.getElementById("caracteristique").innerHTML = trad.caracteristique;
    document.getElementById("CodeGC").textContent = trad.CodeGC;
    document.getElementById("button1").textContent = trad.button1;
    document.getElementById("rapport").textContent = trad.rapport;
    document.getElementById("button3").textContent = trad.button3;
    document.getElementById("CodeGL2").textContent = trad.CodeGL2;
    document.getElementById("button2").textContent = trad.button2;
    document.getElementById("code_poseGL2").textContent = trad.code_poseGL2;
    document.getElementById("button4").textContent = trad.button4;
    document.getElementById("explications").innerHTML = trad.explications;
    document.getElementById("form").innerHTML = trad.form || "";
    document.getElementById("V1").innerHTML =
        `<input type="checkbox" name="ears" checked value="oui"> ${trad.oui}`;
    document.getElementById("V2").innerHTML =
        `<input type="checkbox" name="blush" checked value="oui"> ${trad.oui}`;
    document.getElementById("V3").innerHTML =
        `<input type="checkbox" name="l_forearm" value="oui"> ${trad.oui}`;
    document.getElementById("V4").innerHTML =
        `<input type="checkbox" name="r_forearm" value="oui"> ${trad.oui}`;
    document.getElementById("V5").innerHTML =
        `<input type="checkbox" name="l_arm" value="oui"> ${trad.oui}`;
    document.getElementById("V6").innerHTML =
        `<input type="checkbox" name="r_arm" value="oui"> ${trad.oui}`;
    document.getElementById("V7").innerHTML =
        `<input type="checkbox" name="l_thigh" value="oui"> ${trad.oui}`;
    document.getElementById("V8").innerHTML =
        `<input type="checkbox" name="r_thigh" value="oui"> ${trad.oui}`;
    document.getElementById("V9").innerHTML =
        `<input type="checkbox" name="l_calf" value="oui"> ${trad.oui}`;
    document.getElementById("V10").innerHTML =
        `<input type="checkbox" name="r_calf" value="oui"> ${trad.oui}`;
    document.getElementById("V11").innerHTML =
        `<input type="checkbox" name="head" value="oui"> ${trad.oui}`;
    document.getElementById("V12").innerHTML =
        `<input type="checkbox" name="torso" value="oui"> ${trad.oui}`;	
    document.getElementById("qpronoms").innerHTML = trad.qpronoms;
    document.getElementById("qoreille").innerHTML = trad.qoreille;
    document.getElementById("qcustom_pose").innerHTML = trad.qcustom_pose;
    document.getElementById("qblush").innerHTML = trad.qblush;
    document.getElementById("qavant_bras_dev").innerHTML = trad.qavant_bras_dev;
    document.getElementById("qavant_bras_der").innerHTML = trad.qavant_bras_der;
    document.getElementById("qbras_dev").innerHTML = trad.qbras_dev;
    document.getElementById("qbras_der").innerHTML = trad.qbras_der;
    document.getElementById("qcuisse_dev").innerHTML = trad.qcuisse_dev;
    document.getElementById("qcuisse_der").innerHTML = trad.qcuisse_der;
    document.getElementById("qmollet_dev").innerHTML = trad.qmollet_dev;
    document.getElementById("qmollet_der").innerHTML = trad.qmollet_der;
    document.getElementById("qtete").innerHTML = trad.qtete;
    document.getElementById("qtorse").innerHTML = trad.qtorse;
    document.getElementById("cgu").innerHTML = trad.cgu;
    document.getElementById("cred").innerHTML = trad.cred;
    document.getElementById("home").innerHTML = trad.home;

    window.traductionsActuelles = trad; // Stocke les traductions actuelles dans une variable globale
    localStorage.setItem('userLanguage', langue);
}

// Fonction pour initialiser la langue
function initialiserLangue() {
    const langue = localStorage.getItem("langue") || "fr";
    window.langueActuelle = langue;
    document.getElementById("langue-select").value = langue;
    appliquerLangue(langue);
}

document.getElementById("langue-select").addEventListener("click", function() {
    const select = document.getElementById("langue-select");
    const langue = select.value;
    localStorage.setItem("langue", langue);
    appliquerLangue(langue);
});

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
    document.getElementById("resultat2Textarea").value = "";
    document.getElementById("resultat3Textarea").value = "";

    let resultat3Textarea = "";

    const codeGC = document.getElementById("codeInput").value;
    if (!codeGC.trim()) {
        document.getElementById("resultat3Textarea").value = `${trad.code_gc_vide}`;
        return;
        }
    const checkboxes = document.querySelectorAll('input[type="checkbox"]');
    const numberInputs = document.querySelectorAll('input[type="number"]');
    const textInputs = document.querySelectorAll('input[type="text"], textarea');
    const csrfToken = document.querySelector('meta[name="csrf-token"]').content;

    const data = {};
    const errors = [];

    checkboxes.forEach(checkbox => {
        data[checkbox.name] = checkbox.checked ? "oui" : "non";
    });

    numberInputs.forEach(input => {
        data[input.name] = input.value || (input.name === "custom_pose" ? "18":"");
    });

    textInputs.forEach(input => {
        data[input.name] = input.value.trim() || (input.name === "pronouns" ? "":"");
    });

    if (errors.length > 0) {
        alert("Erreurs:\n" + errors.join("\n"));
        return;
    };
    console.log("Données envoyées :", { langue: langue, code_gc: codeGC, questions: data });
    // Envoie les données pour conversion et attend la réponse
        const response = await fetch('GC_GL2/convertir-GC-GL2', {
            method: "POST",
            headers: { "Content-Type": "application/json", "X-CSRFToken": csrfToken},
            body: JSON.stringify({langue: langue, code_gc: codeGC, questions: data})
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
        document.getElementById("resultat1Textarea").value = retour.code_gl2 || "";
        document.getElementById("resultat2Textarea").value = retour.code_pose || "";
        document.getElementById("resultat3Textarea").value = resultat3Textarea;

    } catch (error) {
        // Gère les erreurs réseau (ex: problème de connexion)
        resultat3Textarea += `${trad.erreur.reseau} ${error.message}\n\n`;
        document.getElementById("resultat3Textarea").value = resultat3Textarea.trim();
    };
};

document.getElementById("retour").addEventListener("click", function() {
    window.location.href = '/';
});
document.getElementById("form").addEventListener("click", function() {
    window.location.href = '/captcha';
});
document.getElementById("button1").addEventListener("click", function() {
    convertirCode();
});
document.getElementById("button2").addEventListener("click", function() {
    copierResultat('resultat1Textarea');
});
document.getElementById("button3").addEventListener("click", function() {
    copierResultat('resultat3Textarea');
});
document.getElementById("button4").addEventListener("click", function() {
    copierResultat('resultat2Textarea');
});