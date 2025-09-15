from model import Obuv, ValidationError

class ObuvController:
    def __init__(self, view):
        self.items = []
        self.view = view

    def add_obuv(self, tip, vid, color, price, manufacturer, size):
        try:
            obuv = Obuv(tip, vid, color, price, manufacturer, size)
            self.items.append(obuv)
            self.view.info("Товар добавлен")
        except ValidationError as e:
            self.view.error(str(e))

    def list_obuv(self):
        self.view.show_list(self.items)
