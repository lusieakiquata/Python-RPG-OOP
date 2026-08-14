import random
import random


def generate_drop(monster):

    drops = {}

    for item_id, data in monster._Drop.items():

        chance, min_quantity, max_quantity = data

        if random.randint(1, 100) <= chance:

            quantity = random.randint(
                min_quantity,
                max_quantity
            )

            drops[item_id] = quantity

    return drops