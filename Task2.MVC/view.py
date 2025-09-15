class RecipeView:
    def show(self, recipe):
        print(recipe)

    def show_list(self, recipes):
        for r in recipes:
            print(r)

    def info(self, text):
        print(text)

    def error(self, text):
        print(f"[ОШИБКА] {text}")
