import customtkinter as ctk
from tkinter import messagebox
import sys
import os

# Добавляем папку с играми в путь
sys.path.append(os.path.join(os.path.dirname(__file__), 'games'))

# Импортируем игры
try:
    from games.snake import SnakeGame
    from games.tictactoe import TicTacToeGame
    from games.tetris import TetrisGame
    from games.pong import PongGame

    GAMES_AVAILABLE = True
except ImportError as e:
    print(f"Ошибка импорта игр: {e}")
    GAMES_AVAILABLE = False


class MiniGamesApp:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Мини-Игры Collection")
        self.root.geometry("800x600")

        # Настройка темы
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.current_game = None
        self.setup_ui()

    def setup_ui(self):
        # Создаем основной контейнер
        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Заголовок
        title_label = ctk.CTkLabel(
            self.main_frame,
            text="🎮 Коллекция Мини-Игр",
            font=("Arial", 32, "bold")
        )
        title_label.pack(pady=(20, 40))

        # Кнопки для выбора игры
        games_frame = ctk.CTkFrame(self.main_frame)
        games_frame.pack(pady=20)

        games = [
            ("🐍 Змейка", self.start_snake),
            ("⭕ Крестики-Нолики", self.start_tictactoe),
            ("🧩 Тетрис", self.start_tetris),
            ("🏓 Понг", self.start_pong)
        ]

        for game_name, command in games:
            btn = ctk.CTkButton(
                games_frame,
                text=game_name,
                command=command,
                width=250,
                height=50,
                font=("Arial", 18),
                corner_radius=10
            )
            btn.pack(pady=10)

        # Информация об управлении
        info_text = """
        Управление в играх:
        • Змейка: Стрелки для движения
        • Крестики-Нолики: Клик мышью
        • Тетрис: Стрелки (← → ↓) и пробел
        • Понг: W/S и ↑/↓ для управления ракетками

        Для возврата в меню закройте окно игры
        """

        info_label = ctk.CTkLabel(
            self.main_frame,
            text=info_text,
            font=("Arial", 12),
            justify="left"
        )
        info_label.pack(pady=30)

        # Кнопка выхода
        exit_btn = ctk.CTkButton(
            self.main_frame,
            text="Выход",
            command=self.root.quit,
            width=150,
            height=40,
            font=("Arial", 14),
            fg_color="red",
            hover_color="dark red"
        )
        exit_btn.pack(pady=20)

    def start_snake(self):
        if not GAMES_AVAILABLE:
            messagebox.showerror("Ошибка", "Игра 'Змейка' недоступна")
            return
        self.root.withdraw()
        game_window = ctk.CTkToplevel(self.root)
        game_window.title("Змейка")
        game_window.geometry("600x600")
        game_window.protocol("WM_DELETE_WINDOW", lambda: self.on_game_close(game_window))
        SnakeGame(game_window)

    def start_tictactoe(self):
        if not GAMES_AVAILABLE:
            messagebox.showerror("Ошибка", "Игра 'Крестики-Нолики' недоступна")
            return
        self.root.withdraw()
        game_window = ctk.CTkToplevel(self.root)
        game_window.title("Крестики-Нолики")
        game_window.geometry("500x600")
        game_window.protocol("WM_DELETE_WINDOW", lambda: self.on_game_close(game_window))
        TicTacToeGame(game_window)

    def start_tetris(self):
        if not GAMES_AVAILABLE:
            messagebox.showerror("Ошибка", "Игра 'Тетрис' недоступна")
            return
        self.root.withdraw()
        game_window = ctk.CTkToplevel(self.root)
        game_window.title("Тетрис")
        game_window.geometry("400x800")
        game_window.protocol("WM_DELETE_WINDOW", lambda: self.on_game_close(game_window))
        TetrisGame(game_window)

    def start_pong(self):
        if not GAMES_AVAILABLE:
            messagebox.showerror("Ошибка", "Игра 'Понг' недоступна")
            return
        self.root.withdraw()
        game_window = ctk.CTkToplevel(self.root)
        game_window.title("Понг")
        game_window.geometry("700x500")
        game_window.protocol("WM_DELETE_WINDOW", lambda: self.on_game_close(game_window))
        PongGame(game_window)

    def on_game_close(self, game_window):
        game_window.destroy()
        self.root.deiconify()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = MiniGamesApp()
    app.run()