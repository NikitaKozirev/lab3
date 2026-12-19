import tkinter as tk
from tkinter import messagebox
import random


class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Игра Найди пару")
        self.root.geometry("500x600")
        self.root.resizable(True, True)

        self.symbols = [
            "🍎", "🍌", "🍇", "🍒",
            "🍋", "🍉", "🥝", "🍓"
        ]

        self.cards = []
        self.buttons = []
        self.opened = []
        self.matched = []
        self.moves = 0
        self.locked = False

        self.create_menu()
        self.create_interface()
        self.new_game()

    # Создание меню приложения
    def create_menu(self):
        menu_bar = tk.Menu(self.root)

        game_menu = tk.Menu(menu_bar, tearoff=0)
        game_menu.add_command(
            label="Новая игра",
            command=self.new_game
        )
        game_menu.add_command(
            label="Настройки окна",
            command=self.settings
        )
        game_menu.add_separator()
        game_menu.add_command(
            label="Выход",
            command=self.root.quit
        )

        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(
            label="Правила игры",
            command=self.show_rules
        )
        help_menu.add_command(
            label="О программе",
            command=self.about
        )

        menu_bar.add_cascade(
            label="Игра",
            menu=game_menu
        )
        menu_bar.add_cascade(
            label="Справка",
            menu=help_menu
        )

        self.root.config(menu=menu_bar)

    # Создание графического интерфейса
    def create_interface(self):
        title = tk.Label(
            self.root,
            text="НАЙДИ ПАРУ",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=15)

        self.info_label = tk.Label(
            self.root,
            text="Количество ходов: 0",
            font=("Arial", 14)
        )
        self.info_label.pack(pady=5)

        self.game_frame = tk.Frame(self.root)
        self.game_frame.pack(pady=20)

        self.new_button = tk.Button(
            self.root,
            text="Новая игра",
            font=("Arial", 12),
            command=self.new_game
        )
        self.new_button.pack(pady=10)

    # Начало новой игры
    def new_game(self):
        try:
            self.moves = 0
            self.opened = []
            self.matched = []
            self.locked = False

            self.info_label.config(
                text="Количество ходов: 0"
            )

            for widget in self.game_frame.winfo_children():
                widget.destroy()

            self.cards = self.symbols * 2
            random.shuffle(self.cards)

            self.buttons = []

            for i in range(16):
                button = tk.Button(
                    self.game_frame,
                    text="?",
                    font=("Arial", 22),
                    width=6,
                    height=3,
                    command=lambda index=i: self.open_card(index)
                )

                button.grid(
                    row=i // 4,
                    column=i % 4,
                    padx=5,
                    pady=5
                )

                self.buttons.append(button)

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось начать игру: {error}"
            )

    # Открытие карточки
    def open_card(self, index):
        try:
            if self.locked:
                return

            if index in self.matched or index in self.opened:
                return

            self.buttons[index].config(
                text=self.cards[index],
                state="disabled"
            )

            self.opened.append(index)

            if len(self.opened) == 2:
                self.moves += 1

                self.info_label.config(
                    text=f"Количество ходов: {self.moves}"
                )

                self.check_match()

        except Exception as error:
            self.locked = False
            messagebox.showerror(
                "Ошибка",
                f"Произошла ошибка: {error}"
            )

    # Проверка совпадения карточек
    def check_match(self):
        first, second = self.opened

        if self.cards[first] == self.cards[second]:
            self.matched.extend(self.opened)

            for index in self.opened:
                self.buttons[index].config(
                    bg="lightgreen"
                )

            self.opened = []

            if len(self.matched) == len(self.cards):
                messagebox.showinfo(
                    "Победа!",
                    f"Поздравляем! Вы нашли все пары!\n"
                    f"Количество ходов: {self.moves}"
                )

        else:
            self.locked = True
            self.root.after(1000, self.close_cards)

    # Закрытие несовпавших карточек
    def close_cards(self):
        try:
            for index in self.opened:
                self.buttons[index].config(
                    text="?",
                    state="normal"
                )

            self.opened = []
            self.locked = False

        except Exception as error:
            self.locked = False
            messagebox.showerror(
                "Ошибка",
                f"Не удалось закрыть карточки: {error}"
            )

    # Настройки размера окна
    def settings(self):
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Настройки")
        settings_window.geometry("300x200")
        settings_window.resizable(False, False)

        tk.Label(
            settings_window,
            text="Выберите размер окна:",
            font=("Arial", 12)
        ).pack(pady=15)

        def set_size(width, height):
            try:
                self.root.geometry(
                    f"{width}x{height}"
                )
                settings_window.destroy()

            except Exception as error:
                messagebox.showerror(
                    "Ошибка",
                    str(error)
                )

        tk.Button(
            settings_window,
            text="500 x 600",
            command=lambda: set_size(500, 600)
        ).pack(pady=5)

        tk.Button(
            settings_window,
            text="700 x 700",
            command=lambda: set_size(700, 700)
        ).pack(pady=5)

        tk.Button(
            settings_window,
            text="900 x 800",
            command=lambda: set_size(900, 800)
        ).pack(pady=5)

    # Правила игры
    def show_rules(self):
        messagebox.showinfo(
            "Правила игры",
            "На игровом поле расположены 16 закрытых карточек.\n\n"
            "Необходимо открывать по две карточки "
            "и находить одинаковые символы.\n\n"
            "Если символы совпадают, карточки остаются открытыми.\n"
            "Если не совпадают, они закрываются через секунду.\n\n"
            "Цель игры — найти все 8 пар."
        )

    # Информация о программе
    def about(self):
        messagebox.showinfo(
            "О программе",
            "Игра «Найди пару»\n"
            "Разработана на языке Python.\n"
            "Графическая библиотека: Tkinter."
        )


# Запуск приложения
if __name__ == "__main__":
    try:
        root = tk.Tk()
        game = MemoryGame(root)
        root.mainloop()

    except Exception as error:
        messagebox.showerror(
            "Критическая ошибка",
            f"Программа завершилась с ошибкой:\n{error}"
        )