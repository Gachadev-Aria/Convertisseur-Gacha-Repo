document.addEventListener('DOMContentLoaded', async function() {
    try {
        const response1 = await fetch('../static/pages/gl_gc.json');
        if (!response1.ok) {
            throw new Error(`Fichier JSON1 introuvable (${response1.status})`);
        };
        const response2 = await fetch('../static/convertion/rapport.json');
        if (!response2.ok) {
            throw new Error(`Fichier JSON2 introuvable (${response2.status})`);
        };
        const data1 = await response1.json();
        const data2 = await response2.json();
        window.gl_gc = data1;
        window.rapport = data2;
        console.log("JSON chargés avec succès");
    } catch (error) {
        console.error("Erreur lors du chargement des JSON :", error);
    };

    window.traductionsActuelles = {};

    chargerTraductions();
});

async function chargerTraductions() {
    try {
        const langue = localStorage.getItem("langue") || "en";
        langueActuelle = langue;
        // Vérifie que window.gl_gc existe
        if (!window.gl_gc || !window.gl_gc[langue]) {
            console.error("window.gl_gc ou window.gl_gc[langue] est undefined !");
            langueActuelle = "en";
            initialiserLangue();
        } else {
            langueActuelle = langue;
            initialiserLangue();
        };
    } catch (error) {
        console.error("Erreur :", error);
        langueActuelle = "en";
        initialiserLangue();
    };
};

// Fonction pour appliquer la langue
function appliquerLangue(langue) {
    const trad = window.gl_gc[langue] || window.gl_gc.en;
    window.traductionsActuelles = trad; 

    // Met à jour les éléments HTML
    document.getElementById("titre").innerHTML = trad.titre;
    document.title = trad.html;
    document.getElementById("formulaire").innerHTML = trad.formulaire;
    document.getElementById("qbirthday").innerHTML = trad.qbirthday;
    document.getElementById("qage").innerHTML = trad.qage;
    document.getElementById("qquote").innerHTML = trad.qquote;
    document.getElementById("qrarete").innerHTML = trad.qrarete;
    document.getElementById("qcreator").innerHTML = trad.qcreator;
    document.getElementById("qfavcolor").innerHTML = trad.qfavcolor;
    document.getElementById("qfavfood").innerHTML = trad.qfavfood;
    document.getElementById("qlocation").innerHTML = trad.qlocation;
    document.getElementById("qelement").innerHTML = trad.qelement;
    document.getElementById("explications").innerHTML = trad.explications;
    document.getElementById("form").innerHTML = trad.form;
    document.getElementById("qhead").innerHTML = trad.qhead;
    document.getElementById("e1").innerHTML = `<option id="e1" value="${trad.e1}">${trad.e1}</option>`;
    document.getElementById("e2").innerHTML = `<option id="e2" value="${trad.e2}">${trad.e2}</option>`;
    document.getElementById("e3").innerHTML = `<option id="e3" value="${trad.e3}">${trad.e3}</option>`;
    document.getElementById("e4").innerHTML = `<option id="e4" value="${trad.e4}">${trad.e4}</option>`;
    document.getElementById("e5").innerHTML = `<option id="e5" value="${trad.e5}">${trad.e5}</option>`;
    document.getElementById("e6").innerHTML = `<option id="e6" value="${trad.e6}">${trad.e6}</option>`;
    document.getElementById("e7").innerHTML = `<option id="e7" value="${trad.e7}">${trad.e7}</option>`;
    document.getElementById("CodeGL").innerHTML = trad.CodeGL;
    document.getElementById("button1").innerHTML = trad.button1;
    document.getElementById("button2").innerHTML = trad.button2;
    document.getElementById("button3").innerHTML = trad.button3;
    document.getElementById("CodeGC").innerHTML = trad.CodeGC;
    document.getElementById("rapport").innerHTML = trad.rapport;
    document.getElementById("qshadow").innerHTML = trad.qshadow;
    document.getElementById("qpreset").innerHTML = trad.qpreset;
    document.getElementById("qhighlight").innerHTML = trad.qhighlight;
    document.getElementById("qview").innerHTML = trad.qview;
    document.getElementById("qchin").innerHTML = trad.qchin;
    document.getElementById("qhair").innerHTML = trad.qhair;
    document.getElementById("highlight").innerHTML =
        `<input type="checkbox" name="highlight" value="oui"> ${trad.oui}`;		
    document.getElementById("view").innerHTML =
        `<input type="checkbox" name="view" value="oui"> ${trad.oui}`;						
    document.getElementById("shadow").innerHTML =
        `<input type="checkbox" name="shadow" value="oui" checked> ${trad.oui}`;
    document.getElementById("hair").innerHTML =
        `<input type="checkbox" name="hair" value="oui"> ${trad.oui}`;
    document.getElementById("cgu").innerHTML = trad.cgu;
    document.getElementById("cred").innerHTML = trad.cred;
     document.getElementById("home").innerHTML = trad.home;
    
    window.traductionsActuelles = trad; // Stocke les traductions actuelles dans une variable globale
    localStorage.setItem('userLanguage', langue);
};

// Fonction pour initialiser la langue
function initialiserLangue() {
    const langue = localStorage.getItem("langue") || "en";
    window.langueActuelle = langue;
    document.getElementById("langue-select").value = langue;
    appliquerLangue(langue);
};

document.getElementById("langue-select").addEventListener("click", function() {
    const select = document.getElementById("langue-select");
    const langue = select.value;
    localStorage.setItem("langue", langue);
    appliquerLangue(langue);
});

function copierResultat(textareaId) {
    const textarea = document.getElementById(textareaId);
    textarea.select();
    navigator.clipboard.writeText(textarea.value).catch(err => {
            console.error("Erreur lors de la copie:", err);
    });
};

async function convertirCode() {
    const langue = window.langueActuelle || "en";
    const trad = window.rapport[langue];

    // Initialise le contenu des resultat
    document.getElementById("resultat1Textarea").value = ""
    document.getElementById("resultat2Textarea").value = ""

    let resultat2Textarea = "";

    const codeGL = document.getElementById("codeInput").value;
    if (!codeGL.trim()) {
        document.getElementById("resultat2Textarea").value = `${trad.code_gl_vide}`;
        return;
        };
    // Récupère tous les champs texte et textarea et token
    const textInputs = document.querySelectorAll('input[type="text"], textarea');
    const choiceInputs = document.querySelectorAll('input[type="choiceInputs"], select');
    const checkboxes = document.querySelectorAll('input[type="checkbox"]');
    const csrfToken = document.querySelector('meta[name="csrf-token"]').content;
    
    const data = {};
    const errors = [];

    textInputs.forEach(input => {
        data[input.name] = input.value.trim() || "";
    });

    choiceInputs.forEach(input => {
        data[input.name] = input.value.trim() || "";
    });

    checkboxes.forEach(checkbox => {
        data[checkbox.name] = checkbox.checked ? "oui" : "non";
    });

    if (errors.length > 0) {
        alert("Erreurs:\n" + errors.join("\n"));
        return;
    };

    try {
        // Envoie les données pour conversion et attend la réponse
        const response = await fetch('GL_GC/convertir-GL-GC', {
            method: "POST",
            headers: { "Content-Type": "application/json", "X-CSRFToken": csrfToken },
            body: JSON.stringify({langue: langue, code_gl: codeGL, data: data}),
        });
        console.log("Données envoyées :", { langue: langue, code_gl: codeGL, data: data });
        
        console.log("Statut HTTP :", response.status);
        if (!response.ok) {
            const errorData = await response.json();
            if (response.code === 429) {
                resultat2Textarea = `${errorData.error}\n\n`;
                document.getElementById("resultat2Textarea").value = resultat2Textarea.trim();
                return;
                };
            resultat2Textarea = `${trad.erreur.conversion} ${errorData.error}\n\n`;
            document.getElementById("resultat2Textarea").value = resultat2Textarea.trim();
            return;
        };

        const retour = await response.json();
        console.log("Données reçues :", retour);

        if (retour.error) {
            resultat2Textarea += `${trad.code_gl_non_reçu}\n${retour.error}\n\n`;
        };
    
        // Ajoute le message si il existe
        const messageFromPython = retour.rapport || "";
        if (messageFromPython.trim() !== "") {
            resultat2Textarea += `${trad.message}\n${messageFromPython}\n\n`;
        };

        // Met à jour les textareas
        document.getElementById("resultat1Textarea").value = retour.code_gc || "";
        document.getElementById("resultat2Textarea").value = resultat2Textarea;

    } catch (error) {
        // Gère les erreurs réseau (ex: problème de connexion)
        resultat2Textarea += `${trad.erreur.reseau} ${error.message}\n\n`;
        document.getElementById("resultat2Textarea").value = resultat2Textarea.trim();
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
    copierResultat('resultat2Textarea');
});