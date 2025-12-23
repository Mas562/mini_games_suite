import customtkinter as ctk
from tkinter import messagebox


class TicTacToeGame:
    def __init__(self, master):
        self.master = master
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.game_over = False

        self.setup_ui()

    def setup_ui(self):
        self.main_frame = ctk.CTkFrame(self.master)
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Заголовок
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="Крестики-Нолики",
            font=("Arial", 28, "bold")
        )
        self.title_label.pack(pady=10)

        # Информация о ходе
        self.turn_label = ctk.CTkLabel(
            self.main_frame,
            text=f"Ходит: {self.current_player}",
            font=("Arial", 18)
        )
        self.turn_label.pack(pady=10)

        # Игровое поле
        self.board_frame = ctk.CTkFrame(self.main_frame)
        self.board_frame.pack(pady=20)

        self.buttons = []
        for i in range(3):
            row_buttons = []
            for j in range(3):
                btn = ctk.CTkButton(
                    self.board_frame,
                    text="",
                    width=100,
                    height=100,
                    font=("Arial", 40, "bold"),
                    command=lambda row=i, col=j: self.make_move(row, col)
                )
                btn.grid(row=i, column=j, padx=5, pady=5)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

        # Кнопка рестарта
        self.restart_btn = ctk.CTkButton(
            self.main_frame,
            text="Начать заново",
            command=self.restart_game,
            width=150,
            height=40
        )
        self.restart_btn.pack(pady=20)

    def make_move(self, row, col):
        if self.board[row][col] == "" and not self.game_over:
            self.board[row][col] = self.current_player
            self.buttons[row][col].configure(
                text=self.current_player,
                fg_color="light blue" if self.current_player == "X" else "light coral"
            )

            if self.check_winner():
                self.turn_label.configure(text=f"Победил: {self.current_player}!")
                self.game_over = True
            elif self.is_board_full():
                self.turn_label.configure(text="Ничья!")
                self.game_over = True
            else:
                self.current_player = "O" if self.current_player == "X" else "X"
                self.turn_label.configure(text=f"Ходит: {self.current_player}")

    def check_winner(self):
        # Проверка строк
        for row in self.board:
            if row[0] == row[1] == row[2] != "":
                return True

        # Проверка столбцов
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != "":
                return True

        # Проверка диагоналей
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != "":
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != "":
            return True

        return False

    def is_board_full(self):
        for row in self.board:
            for cell in row:
                if cell == "":
                    return False
        return True

    def restart_game(self):
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.game_over = False

        self.turn_label.configure(text=f"Ходит: {self.current_player}")

        for i in range(3):
            for j in range(3):
                self.buttons[i][j].configure(text="", fg_color=["#3a7ebf", "#1f538d"])