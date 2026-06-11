window.onload = function () {

    showMessage("Bienvenue sur Songo Online");

    document.getElementById("turnDisplay").innerText = "";
    document.getElementById("scoreNorth").innerText = "0";
    document.getElementById("scoreSouth").innerText = "0";

    // 🔥 IMPORTANT : initialise le refresh automatiquement
    if (typeof startRefresh === "function") {
        startRefresh();
    }

    // 🔥 sécurité : message si rien ne se passe
    setTimeout(() => {

        const board = document.getElementById("northRow");

        if (board && board.innerHTML.trim() === "") {
            showMessage("Clique sur Créer ou Rejoindre une partie");
        }

    }, 1500);
};
