from view import RecipeView
from controller import RecipeController

if __name__ == "__main__":
    view = RecipeView()
    controller = RecipeController(view)

    controller.create_recipe(
        "Борщ", "Оксана", "первое блюдо",
        "Классический украинский борщ", "",
        ["свекла", "капуста", "картофель", "мясо"],
        "украинская"
    )

    controller.create_recipe(
        "Паста Альфредо", "Марко", "второе блюдо",
        "Сливочная паста с пармезаном", "https://example.com",
        ["спагетти", "сливки", "пармезан"], "итальянская"
    )

    controller.list_recipes()
