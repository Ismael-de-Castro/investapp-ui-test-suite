
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage


class YieldSimulatorPage(BasePage):
    """Representa a tela do Simulador de Rentabilidade Mês a Mês."""

    def __init__(self, page: Page):
        super().__init__(page)

        self.months_input: Locator = page.get_by_test_id("input-sim-months")
        self.calculate_button: Locator = page.get_by_test_id("btn-calc-monthly")
        self.monthly_projection_table: Locator = page.get_by_test_id("table-monthly-projection")

    def set_months(self, months: int):
        self.months_input.fill(str(months))

    def calculate_projection(self):
        self.calculate_button.click()

    def get_monthly_rows(self) -> Locator:
        return self.monthly_projection_table.locator("tbody tr")

    def get_monthly_row_count(self) -> int:
        return self.get_monthly_rows().count()

    def get_monthly_headers(self) -> Locator:
        return self.monthly_projection_table.locator("thead th")
