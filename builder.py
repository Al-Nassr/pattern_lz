# Вариант-4
class House:
    def __init__(self):
        self.wall_type = None
        self.door_list = []
        self.window_list = []
        self.roof_type = None
        self.has_garage = False
        self.bbq_zone = False

    def __str__(self):
        return (
            f"Дом: Стены ({self.wall_type}), Крыша ({self.roof_type})\n"
            f"Окон: {len(self.window_list)}, Дверей: {len(self.door_list)}\n"
            f"Гараж: {'Есть' if self.has_garage else 'Нет'}\n"
            f"Барбекю-зона: {'Есть' if self.bbq_zone else 'Нет'}\n"
        )


class HouseBuilder:
    def make_walls(self): pass
    def make_doors(self): pass
    def make_windows(self): pass
    def make_roof(self): pass
    def add_garage(self): pass
    def add_bbq_zone(self): pass
    def get_house(self): pass


class BrickHouseBuilder(HouseBuilder):
    def __init__(self):
        self._house = House()

    def make_walls(self):
        self._house.wall_type = "Кирпичные стены"

    def make_doors(self):
        self._house.door_list.append("Металлическая дверь")

    def make_windows(self):
        self._house.window_list.append("Пластиковое окно")

    def make_roof(self):
        self._house.roof_type = "Черепичная крыша"

    def add_garage(self):
        self._house.has_garage = True

    def add_bbq_zone(self):
        self._house.bbq_zone = True

    def get_house(self):
        return self._house


class Director:
    def __init__(self, builder=None):
        self.builder = builder

    def build_minimal_house(self):
        self.builder.make_walls()
        self.builder.make_roof()
        self.builder.make_doors()
        self.builder.make_windows()

    def build_super_mansion(self):
        self.builder.make_walls()
        self.builder.make_roof()
        self.builder.make_doors()
        self.builder.make_windows()
        self.builder.make_windows()
        self.builder.add_garage()
        self.builder.add_bbq_zone()
