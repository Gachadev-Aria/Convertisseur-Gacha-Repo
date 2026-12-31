document.addEventListener('DOMContentLoaded', async function() {
    try {
        const response1 = await fetch('../static/pages/gl_gl2.json');
        if (!response1.ok) {
            throw new Error(`Fichier JSON1 introuvable (${response1.status})`);
        };
        const response2 = await fetch('../static/convertion/rapport.json');
        if (!response2.ok) {
            throw new Error(`Fichier JSON2 introuvable (${response2.status})`);
        };
        const data1 = await response1.json();
        const data2 = await response2.json();
        window.gl_gl2 = data1;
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
        if (!window.gl_gl2 || !window.gl_gl2[langue]) {
            console.error("window.gl_gl2 ou window.gl_gl2[langue] n'est pas défini !");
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
    const trad = window.gl_gl2[langue] || window.gl_gl2.en;
    window.traductionsActuelles = trad; // Met à jour les traductions actuelles
    
    // Met à jour les éléments HTML
    document.getElementById("titre").innerHTML = trad.titre;
    document.title = trad.html;
    document.getElementById("caracteristique").innerHTML = trad.caracteristique;
    document.getElementById("CodeGL").textContent = trad.CodeGL;
    document.getElementById("qbirthday").innerHTML = trad.qbirthday;
    document.getElementById("qquote").innerHTML = trad.qquote;
    document.getElementById("qrarete").innerHTML = trad.qrarete;
    document.getElementById("qcreator").innerHTML = trad.qcreator;
    document.getElementById("qfavcolor").innerHTML = trad.qfavcolor;
    document.getElementById("qfavfood").innerHTML = trad.qfavfood;
    document.getElementById("qlocation").innerHTML = trad.qlocation;
    document.getElementById("qgoal").innerHTML = trad.qgoal;
    document.getElementById("qhobby").innerHTML = trad.qhobby;
    document.getElementById("qchin").innerHTML = trad.qchin;
    document.getElementById("qhead").innerHTML = trad.qhead;
    document.getElementById("qelement").innerHTML = trad.qelement;
    document.getElementById("qage").innerHTML = trad.qage;
    document.getElementById("qhair").innerHTML = trad.qhair;
    document.getElementById("form").innerHTML = trad.form;
    document.getElementById("e1").innerHTML = `<option id="e1" value="${trad.e1}">${trad.e1}</option>`;
    document.getElementById("e2").innerHTML = `<option id="e2" value="${trad.e2}">${trad.e2}</option>`;
    document.getElementById("e3").innerHTML = `<option id="e3" value="${trad.e3}">${trad.e3}</option>`;
    document.getElementById("e4").innerHTML = `<option id="e4" value="${trad.e4}">${trad.e4}</option>`;
    document.getElementById("e5").innerHTML = `<option id="e5" value="${trad.e5}">${trad.e5}</option>`;
    document.getElementById("e6").innerHTML = `<option id="e6" value="${trad.e6}">${trad.e6}</option>`;
    document.getElementById("e7").innerHTML = `<option id="e7" value="${trad.e7}">${trad.e7}</option>`;
    document.getElementById("qshadow").innerHTML = trad.qshadow;
    document.getElementById("qpronoms").innerHTML = trad.qpronoms;
    document.getElementById("qoreille").innerHTML = trad.qoreille;
    document.getElementById("qcustom_pose").innerHTML = trad.qcustom_pose;
    document.getElementById("qblush").innerHTML = trad.qblush;
    document.getElementById("qhighlight").innerHTML = trad.qhighlight;
    document.getElementById("qview").innerHTML = trad.qview;
    document.getElementById("highlight").innerHTML =
    `<input type="checkbox" name="highlight" value="oui"> ${trad.oui}`;		
    document.getElementById("view").innerHTML =
        `<input type="checkbox" name="view" value="oui"> ${trad.oui}`;						
    document.getElementById("shadow").innerHTML =
        `<input type="checkbox" name="shadow" value="oui" checked> ${trad.oui}`;
    document.getElementById("hair").innerHTML =
        `<input type="checkbox" name="hair" value="oui"> ${trad.oui}`;		
    document.getElementById("V1").innerHTML =
        `<input type="checkbox" name="ears" value="oui" checked> ${trad.oui}`;				
    document.getElementById("V2").innerHTML =
        `<input type="checkbox" name="blush" value="oui" checked> ${trad.oui}`;				
    
    document.getElementById("button1").textContent = trad.button1;
    document.getElementById("rapport").textContent = trad.rapport;
    document.getElementById("button3").textContent = trad.button3;
    document.getElementById("CodeGL2").textContent = trad.CodeGL2;
    document.getElementById("button2").textContent = trad.button2;
    document.getElementById("code_poseGL2").textContent = trad.code_poseGL2;
    document.getElementById("button4").textContent = trad.button4;
    document.getElementById("explications").innerHTML = trad.explications || "";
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
    document.getElementById("resultat1Textarea").value = "";
    document.getElementById("resultat2Textarea").value = "";
    document.getElementById("resultat3Textarea").value = "";

    let resultat3Textarea = "";

    const codeGL = document.getElementById("codeInput").value;
    if (!codeGL.trim()) {
        document.getElementById("resultat3Textarea").value = `${trad.code_gl_vide}`;
        return;
    };
        
    const checkboxes = document.querySelectorAll('input[type="checkbox"]');
    const numberInputs = document.querySelectorAll('input[type="number"]');
    const textInputs = document.querySelectorAll('input[type="text"], textarea');
    const choiceInputs = document.querySelectorAll('input[type="choiceInputs"], select');
    const csrfToken = document.querySelector('meta[name="csrf-token"]').content;

    const data = {};
    const errors = [];

    checkboxes.forEach(checkbox => {
        data[checkbox.name] = checkbox.checked ? "oui" : "non";
    });

    numberInputs.forEach(input => {
        if (input.required && !input.value) {
            errors.push(`Le champ ${input.name} est requis.`);
        }
        data[input.name] = input.value || (input.name === "custom_pose" ? "18":"");
    });

    textInputs.forEach(input => {
        if (input.required && !input.value.trim()) {
            errors.push(`Le champ ${input.name} est requis.`);
        }
        data[input.name] = input.value.trim() || "";
    });
    choiceInputs.forEach(input => {
        data[input.name] = input.value.trim() || "";
    });


    if (errors.length > 0) {
        alert("Erreurs:\n" + errors.join("\n"));
        return;
    };
    console.log("Données envoyées :", { langue: langue, code_gl: codeGL, questions: data });
    // Envoie les données pour conversion et attend la réponse
        const response = await fetch('GL_GL2/convertir-GL-GL2', {
            method: "POST",
            headers: { "Content-Type": "application/json", "X-CSRFToken": csrfToken },
            body: JSON.stringify({langue: langue, code_gl: codeGL, questions: data})
        });
        console.log("Données envoyées :", { langue: langue, code_gl: codeGL, questions: data });
        // Affiche le statut et le contenu brut
        console.log("Statut HTTP :", response.status);
        if (!response.ok) {
            const errorData = await response.json();
            if (response.code === 429) {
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
            resultat3Textarea += `${trad.code_gc_non_reçu} ${retour.error}\n\n`;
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
        resultat3Textarea += `${trad.erreur.conversion} ${error.message}\n\n`;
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