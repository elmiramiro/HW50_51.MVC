from model import Recipe, ValidationError

class RecipeController:
    def __init__(self, view):
        self.view = view
        self.recipes = []

    def create_recipe(self, title, author, kind, description, video_url, ingredients, cuisine):
        try:
            recipe = Recipe(title, author, kind, description, video_url, ingredients, cuisine)
            self.recipes.append(recipe)
            self.view.info("Рецепт добавлен")
        except ValidationError as e:
            self.view.error(str(e))

    def list_recipes(self):
        self.view.show_list(self.recipes)
