# Вариант-4
from builder import BrickHouseBuilder, Director
from composite import File, Folder
from command import TextEditor, CopyCommand, SaveCommand, Button


def main():
    print("Строитель строит домик:")
    builder1 = BrickHouseBuilder()
    director1 = Director(builder1)
    director1.build_minimal_house()
    print(builder1.get_house())

    builder2 = BrickHouseBuilder()
    director2 = Director(builder2)
    director2.build_super_mansion()
    print(builder2.get_house())

    print("\nКомпоновщик файловой системы:")
    file1 = File("document.txt")
    file2 = File("photo.png")

    root = Folder("Главная")
    subfolder = Folder("Вложенная папка")

    subfolder.add(file2)
    root.add(file1)
    root.add(subfolder)

    root.show()

    print("\nКоманды от кнопок:")
    editor = TextEditor()

    save_cmd = SaveCommand(editor)
    copy_cmd = CopyCommand(editor)

    save_button = Button("Сохранить", save_cmd)
    copy_button = Button("Скопировать", copy_cmd)

    save_button.click()
    copy_button.click()


if __name__ == "__main__":
    main()
