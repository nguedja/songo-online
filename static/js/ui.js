
function showMessage(message) {
    document.getElementById("message").innerText = message;
}

function updateScores(game) {
    document.getElementById("scoreNorth").innerText = game.scores[0];
    document.getElementById("scoreSouth").innerText = game.scores[1];
}

function updateTurn(game) {

    let text = "";

    if (game.turn === 0) {
        text = "Tour du joueur NORD";
    } else {
        text = "Tour du joueur SUD";
    }

    document.getElementById("turnDisplay").innerText = text;
}

function updateBoard(game) {

    const northRow = document.getElementById("northRow");
    const southRow = document.getElementById("southRow");

    northRow.innerHTML = "";
    southRow.innerHTML = "";

    // NORD (0 → 6)
    for (let i = 0; i < 7; i++) {

        const pit = document.createElement("div");
        pit.className = "pit north";
        pit.innerText = game.board[0][i];

        pit.onclick = () => {
            if (typeof currentPlayerSide !== "undefined" && currentPlayerSide === 0) {
                playMove(i);
            }
        };

        northRow.appendChild(pit);
    }

    // SUD (6 → 0)
    for (let i = 6; i >= 0; i--) {

        const pit = document.createElement("div");
        pit.className = "pit south";
        pit.innerText = game.board[1][i];

        pit.onclick = () => {
            if (typeof currentPlayerSide !== "undefined" && currentPlayerSide === 1) {
                playMove(i);
            }
        };

        southRow.appendChild(pit);
    }
}