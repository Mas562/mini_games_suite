import customtkinter as ctk
import random


class TetrisGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Тетрис")

        # Настройки игры
        self.width = 10
        self.height = 20
        self.cell_size = 30
        self.speed = 500

        # Фигуры тетриса
        self.shapes = [
            [[1, 1, 1, 1]],
            [[1, 1], [1, 1]],
            [[1, 1, 1], [0, 1, 0]],
            [[1, 1, 1], [1, 0, 0]],
            [[1, 1, 1], [0, 0, 1]],
            [[1, 1, 0], [0, 1, 1]],
            [[0, 1, 1], [1, 1, 0]]
        ]

        self.colors = [
            "cyan", "yellow", "purple", "blue",
            "orange", "green", "red"
        ]

        # Инициализация
        self.board = [[0 for _ in range(self.width)] for _ in range(self.height)]
        self.current_shape = None
        self.current_color = None
        self.current_x = 0
        self.current_y = 0
        self.score = 0
        self.game_over = False

        self.setup_ui()
        self.new_shape()
        self.master.bind("<KeyPress>", self.handle_keypress)
        self.update()

    def setup_ui(self):
        self.main_frame = ctk.CTkFrame(self.master)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Верхняя панель
        top_frame = ctk.CTkFrame(self.main_frame)
        top_frame.pack(fill="x", pady=10)

        self.score_label = ctk.CTkLabel(
            top_frame,
            text=f"Счет: {self.score}",
            font=("Arial", 20, "bold")
        )
        self.score_label.pack(side="left", padx=20)

        self.restart_btn = ctk.CTkButton(
            top_frame,
            text="Начать заново",
            command=self.restart_game,
            width=150,
            height=40
        )
        self.restart_btn.pack(side="right", padx=20)

        # Игровое поле
        game_frame = ctk.CTkFrame(self.main_frame)
        game_frame.pack(pady=10)

        self.canvas = ctk.CTkCanvas(
            game_frame,
            width=self.width * self.cell_size,
            height=self.height * self.cell_size,
            bg="black",
            highlightthickness=0
        )
        self.canvas.pack()

        # Инструкции
        instructions = """
        Управление:
        ← → - движение влево/вправо
        ↓ - ускорить падение
        Пробел - поворот фигуры
        """

        info_label = ctk.CTkLabel(
            self.main_frame,
            text=instructions,
            font=("Arial", 12),
            justify="left"
        )
        info_label.pack(pady=10)

    def new_shape(self):
        shape_idx = random.randint(0, len(self.shapes) - 1)
        self.current_shape = self.shapes[shape_idx]
        self.current_color = self.colors[shape_idx]
        self.current_x = self.width // 2 - len(self.current_shape[0]) // 2
        self.current_y = 0

        if self.check_collision():
            self.game_over = True

    def check_collision(self):
        for y, row in enumerate(self.current_shape):
            for x, cell in enumerate(row):
                if cell:
                    board_x = self.current_x + x
                    board_y = self.current_y + y

                    if (board_x < 0 or board_x >= self.width or
                            board_y >= self.height or
                            (board_y >= 0 and self.board[board_y][board_x])):
                        return True
        return False

    def merge_shape(self):
        for y, row in enumerate(self.current_shape):
            for x, cell in enumerate(row):
                if cell:
                    board_x = self.current_x + x
                    board_y = self.current_y + y
                    if board_y >= 0:
                        self.board[board_y][board_x] = self.current_color

    def clear_lines(self):
        lines_to_clear = []
        for y in range(self.height):
            if all(self.board[y]):
                lines_to_clear.append(y)

        for line in lines_to_clear:
            del self.board[line]
            self.board.insert(0, [0 for _ in range(self.width)])

        self.score += len(lines_to_clear) * 100
        self.score_label.configure(text=f"Счет: {self.score}")

    def move(self, dx, dy):
        self.current_x += dx
        self.current_y += dy

        if self.check_collision():
            self.current_x -= dx
            self.current_y -= dy

            if dy > 0:  # Если движение вниз
                self.merge_shape()
                self.clear_lines()
                self.new_shape()
            return False
        return True

    def rotate_shape(self):
        old_shape = self.current_shape
        # Поворот матрицы
        self.current_shape = [list(row) for row in zip(*self.current_shape[::-1])]

        if self.check_collision():
            self.current_shape = old_shape

    def handle_keypress(self, event):
        if self.game_over:
            return

        key = event.keysym
        if key == "Left":
            self.move(-1, 0)
        elif key == "Right":
            self.move(1, 0)
        elif key == "Down":
            self.move(0, 1)
        elif key == "space":
            self.rotate_shape()

    def draw(self):
        self.canvas.delete("all")

        # Рисуем старые фигуры
        for y in range(self.height):
            for x in range(self.width):
                if self.board[y][x]:
                    self.canvas.create_rectangle(
                        x * self.cell_size,
                        y * self.cell_size,
                        (x + 1) * self.cell_size,
                        (y + 1) * self.cell_size,
                        fill=self.board[y][x],
                        outline="white"
                    )

        # Рисуем текущую фигуру
        if self.current_shape:
            for y, row in enumerate(self.current_shape):
                for x, cell in enumerate(row):
                    if cell:
                        board_x = self.current_x + x
                        board_y = self.current_y + y

                        if board_y >= 0:
                            self.canvas.create_rectangle(
                                board_x * self.cell_size,
                                board_y * self.cell_size,
                                (board_x + 1) * self.cell_size,
                                (board_y + 1) * self.cell_size,
                                fill=self.current_color,
                                outline="white"
                            )

    def update(self):
        if not self.game_over:
            self.move(0, 1)
            self.draw()
            self.master.after(self.speed, self.update)
        else:
            self.canvas.create_text(
                self.width * self.cell_size // 2,
                self.height * self.cell_size // 2,
                text=f"Игра окончена!\nСчет: {self.score}",
                fill="white",
                font=("Arial", 24, "bold")
            )

    def restart_game(self):
        self.board = [[0 for _ in range(self.width)] for _ in range(self.height)]
        self.current_shape = None
        self.score = 0
        self.game_over = False
        self.score_label.configure(text=f"Счет: {self.score}")
        self.new_shape()
        self.update()