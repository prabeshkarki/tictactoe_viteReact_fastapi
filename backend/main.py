from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from game_logic import Game


app = FastAPI()

# enable CORS for react frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

game = Game()

@app.get("/board")
def get_board():
    return {"board": game.board, "current_player": game.current_player}

@app.post("/move/{position}")
def make_move(position: int, mode: str = "pvp"):
    success = game.make_move(position)
    winner = game.check_winner()

    if success and mode == "pvai" and not winner:
        game.ai_move()
        winner = game.check_winner()
    return {"board": game.board, "current_player": game.current_player, "winner": winner, "move_success":success}

@app.post("/reset")
def reset_game():
    global game
    game = Game()
    return {"board": game.board, "current_player": game.current_player}