import random
import string
from copy import deepcopy


class Game:

    def __init__(self, code, player1):

        self.code = code
        self.player1 = player1
        self.player2 = None

        self.board = [
            [5, 5, 5, 5, 5, 5, 5],
            [5, 5, 5, 5, 5, 5, 5]
        ]

        self.scores = [0, 0]
        self.turn = 1
        self.finished = False
        self.winner = None

        # 🔥 HISTORIQUE
        self.moves_history = []     # coups joués
        self.captures_history = []  # captures

        # boucle circulaire
        self.path = self.build_path()

    # =========================
    # PATH
    # =========================

    def build_path(self):
     return [
        (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6),
        (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)
    ]
    # =========================
    # INFO
    # =========================

    def to_dict(self):
        return {
            "code": self.code,
            "player1": self.player1,
            "player2": self.player2,
            "board": self.board,
            "scores": self.scores,
            "turn": self.turn,
            "finished": self.finished,
            "winner": self.winner,
            "moves_history": self.moves_history,
            "captures_history": self.captures_history
        }

    def opponent(self, player):
        return 1 - player

    def board_seeds(self):
        return sum(sum(row) for row in self.board)

    def camp_seeds(self, player):
        return sum(self.board[player])

    # =========================
    # CAPTURE + LOG
    # =========================

    def capture(self, player, row, col):

        opponent = self.opponent(player)

        if row != opponent:
            return 0

        captured = 0
        captured_cells = []

        while True:

            seeds = self.board[row][col]

            if seeds < 2 or seeds > 4:
                break

            captured += seeds
            captured_cells.append((row, col, seeds))
            self.board[row][col] = 0

            if row == 0:
                if col == 0:
                    break
                col -= 1
            else:
                if col == 6:
                    break
                col += 1

        if captured > 0:
            self.scores[player] += captured
            self.captures_history.append({
                "player": player,
                "captured": captured,
                "cells": captured_cells
            })

        return captured

    # =========================
    # FIN DE PARTIE
    # =========================

    def end_game(self):

        if self.scores[0] >= 40:
            self.finished = True
            self.winner = 0
        elif self.scores[1] >= 40:
            self.finished = True
            self.winner = 1
        elif self.board_seeds() < 10:

            self.scores[0] += self.camp_seeds(0)
            self.scores[1] += self.camp_seeds(1)

            self.finished = True

            if self.scores[0] > self.scores[1]:
                self.winner = 0
            elif self.scores[1] > self.scores[0]:
                self.winner = 1
            else:
                self.winner = -1

    # =========================
    # 🎮 JEU
    # =========================

    def play_move(self, player, pit):

        if self.finished:
            return {"success": False, "message": "Partie terminée"}

        if player != self.turn:
            return {"success": False, "message": "Ce n'est pas ton tour"}

        if pit < 0 or pit > 6:
            return {"success": False, "message": "Case invalide"}

        seeds = self.board[player][pit]

        if seeds == 0:
            return {"success": False, "message": "Case vide"}

        backup_board = deepcopy(self.board)
        backup_scores = self.scores[:]

        # 🔥 log du coup
        self.moves_history.append({
            "player": player,
            "pit": pit,
            "seeds": seeds
        })

        self.board[player][pit] = 0

        index = self.path.index((player, pit))

        # semaille
        while seeds > 0:
            index = (index + 1) % len(self.path)
            row, col = self.path[index]
            self.board[row][col] += 1
            seeds -= 1

        self.capture(player, row, col)

        opponent = self.opponent(player)

        # règle anti blocage
        if self.camp_seeds(opponent) == 0:
            self.board = backup_board
            self.scores = backup_scores
            return {"success": False, "message": "Coup interdit"}

        # fin de partie
        self.end_game()

        self.turn = opponent

        return {"success": True, "message": "Coup joué"}


class GameManager:

    def __init__(self):
        self.games = {}

    def generate_code(self):
        while True:
            code = ''.join(random.choices(string.ascii_uppercase, k=4))
            if code not in self.games:
                return code

    def create_game(self, player_name):
        code = self.generate_code()
        self.games[code] = Game(code, player_name)
        return code

    def join_game(self, code, player_name):

        game = self.games.get(code)

        if game is None:
            return {"success": False, "message": "Partie introuvable"}

        if game.player2 is not None:
            return {"success": False, "message": "Partie complète"}

        game.player2 = player_name

        return {"success": True, "message": "Partie rejointe"}

    def get_game(self, code):
        return self.games.get(code)

    def play_move(self, code, player, pit):

        game = self.games.get(code)

        if game is None:
            return {"success": False, "message": "Partie introuvable"}

        return game.play_move(player, pit)