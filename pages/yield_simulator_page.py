
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage


class YieldSimulatorPage(BasePage):
    """Representa a tela do Simulador de Rentabilidade Mês a Mês."""

    def __init__(self, page: Page):
        super().__init__(page)

        # TODO: Adicionar os seletores reais do simulador:
        # - Campo ou slider de projeção (1 a 60 meses)
        # - Grid de meses
        # - Tabela discriminada por tipo de ativo

    # TODO: Criar os métodos de interação e consulta do simulador.
