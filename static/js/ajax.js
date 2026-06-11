let currentGameCode = null;
let currentPlayer = null;
let currentPlayerSide = null;

function createGame() {

    const playerName = document.getElementById("playerName").value.trim();

    if (!playerName) {
        showMessage("Entrez votre nom");
        return;
    }

    fetch("/create_game", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ player: playerName })
    })
    .then(res => res.json())
    .then(data => {

        console.log("CREATE RESPONSE:", data);

        if (!data.success) {
            showMessage(data.message);
            return;
        }

        currentGameCode = data.code;
        currentPlayer = playerName;
        currentPlayerSide = 1; // SUD

        document.getElementById("codeDisplay").innerText =
            "Code: " + currentGameCode;

        showMessage("Partie créée - en attente joueur 2");

        startRefresh();
    })
    .catch(err => {
        console.log("ERROR:", err);
        showMessage("Erreur serveur (create)");
    });
}

function joinGame() {

    const playerName = document.getElementById("playerName").value.trim();
    const code = document.getElementById("gameCode").value.trim().toUpperCase();

    if (!playerName || !code) {
        showMessage("Nom et code requis");
        return;
    }

    fetch("/join_game", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            player: playerName,
            code: code
        })
    })
    .then(res => res.json())
    .then(data => {

        console.log("JOIN RESPONSE:", data);

        if (!data.success) {
            showMessage(data.message);
            return;
        }

        currentGameCode = code;
        currentPlayer = playerName;
        currentPlayerSide = 0; // NORD

        document.getElementById("codeDisplay").innerText =
            "Code: " + currentGameCode;

        showMessage("Partie rejointe");

        startRefresh();
    })
    .catch(err => {
        console.log("ERROR:", err);
        showMessage("Erreur serveur (join)");
    });
}

function playMove(pit) {

    if (!currentGameCode) return;

    fetch("/play", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            code: currentGameCode,
            player: currentPlayerSide,
            pit: pit
        })
    })
    .then(res => res.json())
    .then(data => {

        console.log("MOVE RESPONSE:", data);

        if (!data.success) {
            showMessage(data.message);
        }

        refreshGame();
    })
    .catch(err => {
        console.log("ERROR:", err);
        showMessage("Erreur serveur (move)");
    });
}

function refreshGame() {

    if (!currentGameCode) return;

    fetch("/state/" + currentGameCode)
    .then(res => res.json())
    .then(data => {

        if (!data.success) return;

        updateBoard(data.game);
        updateScores(data.game);
        updateTurn(data.game);

        if (data.game.finished) {

            if (data.game.winner === -1) {
                showMessage("Match nul");
            } else {
                showMessage("Vainqueur : Joueur " + data.game.winner);
            }
        }
    })
    .catch(err => {
        console.log("ERROR:", err);
    });
}

let refreshInterval = null;

function startRefresh() {

    if (refreshInterval) {
        clearInterval(refreshInterval);
    }

    refreshInterval = setInterval(refreshGame, 1000);

    refreshGame();
}