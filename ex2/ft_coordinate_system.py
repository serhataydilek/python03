import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        numbers = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        coordinates = numbers.split(",")

        if len(coordinates) != 3:
            print("Invalid syntax")
            continue
        values: list[float] = []
        for num in coordinates:
            try:
                values.append(float(num))
            except ValueError as error:
                print(f"Error on parameter '{num}': {error}")
        if len(values) == 3:
            return (values[0], values[1], values[2])


def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    first_position = get_player_pos()
    print(f"Got a first tuple: {first_position}")
    x, y, z = first_position
    print(f"It includes: X={x}, Y={y}, Z={z}")
    distance_to_center = calculate_distance(first_position, (0.0, 0.0, 0.0))
    print(f"Distance to center: {round(distance_to_center, 4)}")

    print("\nGet a second set of coordinates")
    second_position = get_player_pos()
    second_x, second_y, second_z = second_position
    second_distance = calculate_distance(first_position, second_position)
    print("Distance between the 2 sets of coordinates: "
          f"{second_distance}")


def calculate_distance(pos1: tuple[float, float, float],
                       pos2: tuple[float, float, float]
                       ) -> float:
    first_x, first_y, first_z = pos1
    second_x, second_y, second_z = pos2

    return math.sqrt(
        (second_x - first_x)**2
        + (second_y - first_y)**2
        + (second_z - first_z)**2
    )


if __name__ == "__main__":
    ft_coordinate_system()
