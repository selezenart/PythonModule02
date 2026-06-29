#!/usr/bin/python3
class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Not enough water in the tank!") -> None:
        super().__init__(message)

# Testing part


def check_plant(plant: str = "tomato") -> None:
    raise PlantError(f"The {plant} plant is wilting!")


def check_water() -> None:
    raise WaterError("Not enough water in the tank!")


def water_plant(plant_name: str):
    pass
