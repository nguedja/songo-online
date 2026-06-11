from flask import Flask, render_template, request, jsonify
from game_manager import GameManager

app = Flask(__name__)

manager = GameManager()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/create_game", methods=["POST"])
def create_game():
    data = request.get_json()

    player_name = data.get("player", "").strip()
     
    print("CREATE GAME REACHED")
    print("REQUEST JSON:", request.get_json())

    if not player_name:
        return jsonify({
            "success": False,
            "message": "Nom du joueur requis"
        })

    code = manager.create_game(player_name)

    return jsonify({
        "success": True,
        "code": code
    })


@app.route("/join_game", methods=["POST"])
def join_game():
    data = request.get_json()

    code = data.get("code", "").upper().strip()
    player_name = data.get("player", "").strip()

    result = manager.join_game(code, player_name)

    return jsonify(result)


@app.route("/state/<code>")
def get_state(code):
    game = manager.get_game(code.upper())

    if game is None:
        return jsonify({
            "success": False,
            "message": "Partie introuvable"
        })

    return jsonify({
        "success": True,
        "game": game.to_dict()
    })


@app.route("/play", methods=["POST"])
def play():
    data = request.get_json()

    code = data.get("code", "").upper()
    player = data.get("player")
    pit = data.get("pit")

    result = manager.play_move(code, player, pit)

    return jsonify(result)


import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
