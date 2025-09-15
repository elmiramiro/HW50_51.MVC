from view import ObuvView
from controller import ObuvController

if __name__ == "__main__":
    view = ObuvView()
    controller = ObuvController(view)

    # тест
    controller.add_obuv("мужская", "кроссовки", "черный", 5000, "Nike", 42)
    controller.add_obuv("женская", "сапоги", "красный", 8000, "Zara", 38)

    controller.list_obuv()
