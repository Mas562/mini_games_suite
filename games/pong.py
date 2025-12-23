import customtkinter as ctk
import random


class PongGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Понг")

        # Настройки игры
        self.width = 600
        self.height = 400
        self.paddle_width = 10
        self.paddle_height = 80
        self.ball_size = 15

        # Позиции
        self.paddle1_y = self.height // 2 - self.paddle_height // 2
        self.paddle2_y = self.height // 2 - self.paddle_height // 2
        self.ball_x = self.width // 2
        self.ball_y = self.height // 2
        self.ball_dx = random.choice([-4, 4])
        self.ball_dy = random.choice([-3, 3])

        # Счет
        self.score1 = 0
        self.score2 = 0
        self.game_over = False

        # Управление
        self.paddle1_up = False
        self.paddle1_down = False
        self.paddle2_up = False
        self.paddle2_down = False

        self.setup_ui()
        self.master.bind("<KeyPress>", self.key_press)
        self.master.bind("<KeyRelease>", self.key_release)
        self.update()

    def setup_ui(self):
        self.main_frame = ctk.CTkFrame(self.master)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Счет
        self.score_label = ctk.CTkLabel(
            self.main_frame,
            text=f"Игрок 1: {self.score1}  |  Игрок 2: {self.score2}",
            font=("Arial", 24, "bold")
        )
        self.score_label.pack(pady=10)

        # Игровое поле
        self.canvas = ctk.CTkCanvas(
            self.main_frame,
            width=self.width,
            height=self.height,
            bg="black",
            highlightthickness=0
        )
        self.canvas.pack(pady=10)

        # Центральная линия
        for i in range(0, self.height, 20):
            self.canvas.create_line(
                self.width // 2,
                i,
                self.width // 2,
                i + 10,
                fill="white",
                width=2
            )

        # Инструкции
        instructions = """
        Управление:
        Игрок 1: W/S
        Игрок 2: Стрелки ↑/↓
        """

        info_label = ctk.CTkLabel(
            self.main_frame,
            text=instructions,
            font=("Arial", 12),
            justify="left"
        )
        info_label.pack(pady=10)

        # Кнопка рестарта
        self.restart_btn = ctk.CTkButton(
            self.main_frame,
            text="Начать заново",
            command=self.restart_game,
            width=150,
            height=40
        )
        self.restart_btn.pack(pady=10)

    def key_press(self, event):
        key = event.keysym
        if key == "w":
            self.paddle1_up = True
        elif key == "s":
            self.paddle1_down = True
        elif key == "Up":
            self.paddle2_up = True
        elif key == "Down":
            self.paddle2_down = True

    def key_release(self, event):
        key = event.keysym
        if key == "w":
            self.paddle1_up = False
        elif key == "s":
            self.paddle1_down = False
        elif key == "Up":
            self.paddle2_up = False
        elif key == "Down":
            self.paddle2_down = False

    def move_paddles(self):
        speed = 8

        if self.paddle1_up and self.paddle1_y > 0:
            self.paddle1_y -= speed
        if self.paddle1_down and self.paddle1_y < self.height - self.paddle_height:
            self.paddle1_y += speed
        if self.paddle2_up and self.paddle2_y > 0:
            self.paddle2_y -= speed
        if self.paddle2_down and self.paddle2_y < self.height - self.paddle_height:
            self.paddle2_y += speed

    def move_ball(self):
        self.ball_x += self.ball_dx
        self.ball_y += self.ball_dy

        # Отскок от верхней и нижней стенок
        if self.ball_y <= 0 or self.ball_y >= self.height - self.ball_size:
            self.ball_dy *= -1

        # Отскок от левой ракетки
        if (self.ball_x <= self.paddle_width and
                self.paddle1_y <= self.ball_y <= self.paddle1_y + self.paddle_height):
            self.ball_dx *= -1
            # Добавляем немного случайности
            self.ball_dy += random.uniform(-1, 1)

        # Отскок от правой ракетки
        if (self.ball_x >= self.width - self.paddle_width - self.ball_size and
                self.paddle2_y <= self.ball_y <= self.paddle2_y + self.paddle_height):
            self.ball_dx *= -1
            self.ball_dy += random.uniform(-1, 1)

        # Забитие гола
        if self.ball_x < 0:
            self.score2 += 1
            self.reset_ball()
        elif self.ball_x > self.width:
            self.score1 += 1
            self.reset_ball()

    def reset_ball(self):
        self.ball_x = self.width // 2
        self.ball_y = self.height // 2
        self.ball_dx = random.choice([-4, 4])
        self.ball_dy = random.choice([-3, 3])
        self.score_label.configure(
            text=f"Игрок 1: {self.score1}  |  Игрок 2: {self.score2}"
        )

    def draw(self):
        self.canvas.delete("all")

        # Центральная линия
        for i in range(0, self.height, 20):
            self.canvas.create_line(
                self.width // 2,
                i,
                self.width // 2,
                i + 10,
                fill="white",
                width=2
            )

        # Ракетки
        self.canvas.create_rectangle(
            0,
            self.paddle1_y,
            self.paddle_width,
            self.paddle1_y + self.paddle_height,
            fill="cyan",
            outline="white"
        )

        self.canvas.create_rectangle(
            self.width - self.paddle_width,
            self.paddle2_y,
            self.width,
            self.paddle2_y + self.paddle_height,
            fill="orange",
            outline="white"
        )

        # Мяч
        self.canvas.create_oval(
            self.ball_x,
            self.ball_y,
            self.ball_x + self.ball_size,
            self.ball_y + self.ball_size,
            fill="yellow",
            outline="white"
        )

    def update(self):
        if not self.game_over:
            self.move_paddles()
            self.move_ball()
            self.draw()
            self.master.after(20, self.update)

    def restart_game(self):
        self.score1 = 0
        self.score2 = 0
        self.reset_ball()
        self.paddle1_y = self.height // 2 - self.paddle_height // 2
        self.paddle2_y = self.height // 2 - self.paddle_height // 2
        self.game_over = False
        self.score_label.configure(
            text=f"Игрок 1: {self.score1}  |  Игрок 2: {self.score2}"
        )
        self.update()