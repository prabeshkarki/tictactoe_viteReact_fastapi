import { useState, useEffect } from "react";

export default function TicTacToe() {
  const [board, setBoard] = useState(Array(9).fill(""));
  const [currentPlayer, setCurrentPlayer] = useState("X");
  const [winner, setWinner] = useState(null);
  const [mode, setMode] = useState("pvp");

  useEffect(() => {
    fetch("http://localhost:8000/board")
      .then((res) => res.json())
      .then((data) => {
        setBoard(data.board);
        setCurrentPlayer(data.current_player);
      });
  }, []);

  const handleClick = (index) => {
    if (board[index] === "" && !winner) {
      fetch(`http://localhost:8000/move/${index}?mode=${mode}`, { method: "POST" })
        .then((res) => res.json())
        .then((data) => {
          setBoard(data.board);
          setCurrentPlayer(data.current_player);
          setWinner(data.winner);
        });
    }
  };

  const resetGame = () => {
    fetch("http://localhost:8000/reset", { method: "POST" })
      .then((res) => res.json())
      .then((data) => {
        setBoard(data.board);
        setCurrentPlayer(data.current_player);
        setWinner(null);
      });
  };

  return (
    <div className="game-container">
      <h2>Tic Tac Toe</h2>

      <div className="mode-buttons">
        <button onClick={() => setMode("pvp")} disabled={mode === "pvp"}>
          PvP
        </button>
        <button onClick={() => setMode("pvai")} disabled={mode === "pvai"}>
          PvAI
        </button>
      </div>

      {/* Show current player only if game not finished */}
      {!winner && <p>Current Player: {currentPlayer}</p>}

      <div className="board">
        {board.map((cell, i) => (
          <div key={i} className="cell" onClick={() => handleClick(i)}>
            {cell}
          </div>
        ))}
      </div>

      {winner && <h3>{winner === "Draw" ? "It's a Draw!" : `${winner} Wins!`}</h3>}

      <button className="reset" onClick={resetGame}>
        Reset Game
      </button>
    </div>
  );
}
