from typing import List
from tabulate import tabulate
from config import GameConfig

class Renderer:
    def __init__(self, game_config: GameConfig):
        self.game_config = game_config

    def render_grid_template(self):
        print('{grid}\n'.format(grid=tabulate(tabular_data=self.game_config.grid_template, tablefmt='grid')))

    def show_result(self, data: List[List[str]]):
        d = data.copy()
        fill_rows_count = self.game_config.max_attempts - len(d)
        for _ in range(fill_rows_count):
            d.append(self.game_config.grid_row)

        print('{table}\n'.format(table=tabulate(tabular_data=d, tablefmt='grid')))