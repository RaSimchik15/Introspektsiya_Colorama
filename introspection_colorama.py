import colorama
from colorama import Fore, Back, Style
import inspect


def module_introspection(module):
    print(f"\nИнтроспекция модуля: {module.__name__}")
    print("-" * 50)

    print("Атрибуты и методы:")
    for name in dir(module):
        attr = getattr(module, name)
        if not name.startswith("_"):
            print(f"{name}: {type(attr)}")


def class_introspection(obj):
    # Если есть __name__, используем его, иначе тип объекта
    name = getattr(obj, "__name__", type(obj).__name__)
    print(f"\nИнтроспекция класса/объекта: {name}")
    print("-" * 50)

    # Если это реально класс, печатаем методы
    if isinstance(obj, type):
        for name, member in inspect.getmembers(obj, inspect.isfunction):
            print(f"{name}()")


def main():
    colorama.init(autoreset=True)

    module_introspection(colorama)
    # Для объектов Fore, Back, Style просто покажем их тип
    class_introspection(Fore)
    class_introspection(Back)
    class_introspection(Style)

    print(Fore.GREEN + "\nColorama успешно проинициализирована")
    input("\nНажмите Enter для выхода...")  # Чтобы окно не закрывалось сразу


if __name__ == "__main__":
    main()
