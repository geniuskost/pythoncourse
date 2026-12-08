# view.py — власна версія вью: рамки, кольори та лічильник виконаних завдань.
# Інтерфейс класу той самий, тому model.py та controller.py не змінювались.

RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
GRAY = "\033[90m"

WIDTH = 46


class ConsoleView:
    @staticmethod
    def _box(title: str, lines: list[tuple[str, str]]):
        """Малює рамку. Кожен рядок — пара (текст, колір)."""
        print(f"{CYAN}╔{'═' * WIDTH}╗{RESET}")
        print(f"{CYAN}║{RESET}{BOLD}{title.center(WIDTH)}{RESET}{CYAN}║{RESET}")
        print(f"{CYAN}╠{'═' * WIDTH}╣{RESET}")
        for text, color in lines:
            text = text if len(text) <= WIDTH - 2 else text[: WIDTH - 3] + "…"
            print(f"{CYAN}║{RESET} {color}{text.ljust(WIDTH - 2)}{RESET} {CYAN}║{RESET}")
        print(f"{CYAN}╚{'═' * WIDTH}╝{RESET}")

    @classmethod
    def show_tasks(cls, tasks: list["Task"]):
        if not tasks:
            cls._box("МОЇ ЗАВДАННЯ", [("Поки порожньо. Додайте перше!", GRAY)])
            return

        lines = []
        for number, task in enumerate(tasks, 1):
            mark, color = ("✔", GREEN) if task.done else ("○", YELLOW)
            lines.append((f"{mark} {number}. {task.description}", color))

        done = sum(task.done for task in tasks)
        bar = ("█" * round(20 * done / len(tasks))).ljust(20, "░")
        lines.append(("", RESET))
        lines.append((f"{bar} {done}/{len(tasks)} виконано", CYAN))
        cls._box("МОЇ ЗАВДАННЯ", lines)

    @classmethod
    def show_menu(cls):
        cls._box("МЕНЮ", [
            ("[1] Додати завдання", RESET),
            ("[2] Показати всі завдання", RESET),
            ("[3] Позначити як виконане", RESET),
            ("[4] Видалити завдання", RESET),
            ("[0] Вихід", GRAY),
        ])

    @staticmethod
    def get_choice() -> str:
        return input(f"{BOLD}➤ Виберіть дію (0-4): {RESET}").strip()

    @staticmethod
    def get_task_description() -> str:
        return input(f"{BOLD}➤ Опис завдання: {RESET}").strip()

    @staticmethod
    def get_task_number(prompt: str) -> str:
        return input(f"{BOLD}➤ {prompt}{RESET}").strip()

    @staticmethod
    def show_message(msg: str):
        print(f"\n{YELLOW}★ {msg}{RESET}\n")
