from maps.map_01 import Map01


class MapManager:
    def __init__(self):
        self.current_map = Map01()

    def update(self, dt):
        self.current_map.update(dt)

    def draw(self, screen):
        self.current_map.draw(screen)

    def handle_interaction(self):
        self.current_map.handle_interaction()