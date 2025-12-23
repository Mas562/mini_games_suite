import customtkinter as ctk
import random
from collections import deque


class SnakeGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Змейка")

        # Настройки игры
        self.cell_size = 20
        self.width = 30
        self.height = 30
        self.speed = 150

        # Инициализация
        self.snake = deque([(15, 15)])
        self.direction = "Right"
        self.food = None
        self.score = 0
        self.game_over = False

        self.setup_ui()
        self.place_food()
        self.master.bind("<KeyPress>", self.change_direction)
        self.update()

    def setup_ui(self):
        # Основной фрейм
        self.main_frame = ctk.CTkFrame(self.master)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Счет
        self.score_label = ctk.CTkLabel(
            self.main_frame,
            text=f"Счет: {self.score}",
            font=("Arial", 20, "bold")
        )
        self.score_label.pack(pady=10)

        # Холст для игры
        self.canvas = ctk.CTkCanvas(
            self.main_frame,
            width=self.width * self.cell_size,
            height=self.height * self.cell_size,
            bg="black",
            highlightthickness=0
        )
        self.canvas.pack(pady=10)

        # Кнопка рестарта
        self.restart_btn = ctk.CTkButton(
            self.main_frame,
            text="Начать заново",
            command=self.restart_game,
            width=150,
            height=40
        )
        self.restart_btn.pack(pady=10)

    def place_food(self):
        while True:
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            if (x, y) not in self.snake:
                self.food = (x, y)
                break

    def change_direction(self, event):
        key = event.keysym
        opposites = {
            "Up": "Down", "Down": "Up",
            "Left": "Right", "Right": "Left"
        }

        if key in opposites and opposites[key] != self.direction:
            self.direction = key

    def move_snake(self):
        head_x, head_y = self.snake[0]

        if self.direction == "Up":
            new_head = (head_x, head_y - 1)
        elif self.direction == "Down":
            new_head = (head_x, head_y + 1)
        elif self.direction == "Left":
            new_head = (head_x - 1, head_y)
        elif self.direction == "Right":
            new_head = (head_x + 1, head_y)

        # Проверка столкновения со стенами
        if (new_head[0] < 0 or new_head[0] >= self.width or
                new_head[1] < 0 or new_head[1] >= self.height):
            self.game_over = True
            return

        # Проверка столкновения с собой
        if new_head in self.snake:
            self.game_over = True
            return

        self.snake.appendleft(new_head)

        # Проверка поедания еды
        if new_head == self.food:
            self.score += 10
            self.score_label.configure(text=f"Счет: {self.score}")
            self.place_food()
        else:
            self.snake.pop()

    def draw(self):
        self.canvas.delete("all")

        # Рисуем еду
        food_x, food_y = self.food
        self.canvas.create_rectangle(
            food_x * self.cell_size,
            food_y * self.cell_size,
            (food_x + 1) * self.cell_size,
            (food_y + 1) * self.cell_size,
            fill="red",
            outline="dark red"
        )

        # Рисуем змейку
        for i, (x, y) in enumerate(self.snake):
            color = "green" if i == 0 else "lime green"
            self.canvas.create_rectangle(
                x * self.cell_size,
                y * self.cell_size,
                (x + 1) * self.cell_size,
                (y + 1) * self.cell_size,
                fill=color,
                outline="dark green"
            )

    def update(self):
        if not self.game_over:
            self.move_snake()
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
        self.snake = deque([(15, 15)])
        self.direction = "Right"
        self.score = 0
        self.game_over = False
        self.score_label.configure(text=f"Счет: {self.score}")
        self.place_food()
        self.update()