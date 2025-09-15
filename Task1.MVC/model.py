# model.py

class ValidationError(Exception):
    """Ошибка валидации полей модели."""
    pass


class Obuv:
    """
    Модель «Обувь».
    Поля:
      tip           — 'мужская' | 'женская'
      vid           — вид (кроссовки, сапоги, туфли, ...)
      color         — цвет
      price         — цена (>= 0)
      manufacturer  — производитель (строка)
      size          — размер (> 0)
    """

    def __init__(self, tip, vid, color, price, manufacturer, size):
        # --- простая валидация ---
        if not isinstance(tip, str) or tip.strip().lower() not in ("мужская", "женская"):
            raise ValidationError("Тип должен быть 'мужская' или 'женская'.")
        if not isinstance(vid, str) or not vid.strip():
            raise ValidationError("Вид обуви должен быть непустой строкой.")
        if not isinstance(color, str) or not color.strip():
            raise ValidationError("Цвет должен быть непустой строкой.")
        try:
            price = float(price)
        except Exception:
            raise ValidationError("Цена должна быть числом.")
        if price < 0:
            raise ValidationError("Цена не может быть отрицательной.")
        if not isinstance(manufacturer, str) or not manufacturer.strip():
            raise ValidationError("Производитель должен быть непустой строкой.")
        try:
            size = float(size)
        except Exception:
            raise ValidationError("Размер должен быть числом.")
        if size <= 0:
            raise ValidationError("Размер должен быть > 0.")

        # --- присваиваем в атрибуты ИМЕННО через self.<имя> ---
        self.tip = tip.strip().lower()
        self.vid = vid.strip()
        self.color = color.strip()
        self.price = price
        self.manufacturer = manufacturer.strip()
        self.size = size

    # -------- полезные методы экземпляра (у всех первый аргумент — self!) --------
    def apply_discount(self, percent):
        """Снизить цену на percent%."""
        self.price = self.price * (1 - float(percent) / 100.0)

    def set_price(self, new_price):
        self.price = float(new_price)

    def change_color(self, new_color):
        self.color = str(new_color).strip()

    def resize(self, new_size):
        self.size = float(new_size)

    def to_dict(self):
        return {
            "tip": self.tip,
            "vid": self.vid,
            "color": self.color,
            "price": self.price,
            "manufacturer": self.manufacturer,
            "size": self.size,
        }

    def __str__(self):
        return (f"{self.tip.capitalize()} {self.vid}; цвет: {self.color}; "
                f"размер: {self.size}; производитель: {self.manufacturer}; "
                f"цена: {self.price:.2f} руб.")
