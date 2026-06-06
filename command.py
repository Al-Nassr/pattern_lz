# Вариант-4
class TextEditor:
    def save(self):
        print("Документ сохранён.")

    def copy(self):
        print("Текст скопирован.")


class SaveCommand:
    def __init__(self, editor):
        self.editor = editor

    def execute(self):
        self.editor.save()


class CopyCommand:
    def __init__(self, editor):
        self.editor = editor

    def execute(self):
        self.editor.copy()


class Button:
    def __init__(self, name, command):
        self.name = name
        self.command = command

    def click(self):
        print(f"[Нажата кнопка '{self.name}']")
        self.command.execute()
