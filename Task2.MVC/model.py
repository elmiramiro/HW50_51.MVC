class ValidationError(Exception):
    pass

class Recipe:
    def __init__(self, title, author, kind, description, video_url, ingredients, cuisine):
        if not title:
            raise ValidationError("Название рецепта не может быть пустым")
        self.title = title
        self.author = author
        self.kind = kind
        self.description = description
        self.video_url = video_url
        self.ingredients = ingredients
        self.cuisine = cuisine

    def add_ingredient(self, name):
        self.ingredients.append(name)

    def __str__(self):
        return f"{self.title} ({self.cuisine}) — {self.kind}, автор: {self.author}"
