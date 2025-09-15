class ObuvView:
    def show(self, obuv):
        print(obuv)

    def show_list(self, items):
        for item in items:
            print(item)

    def info(self, text):
        print(text)

    def error(self, text):
        print(f"[ОШИБКА] {text}")
