from database.connection import get_connection
from entities.habitat import Habitat

class HabitatService:
    def __init__(self, habitat):
        self.habitat = habitat
