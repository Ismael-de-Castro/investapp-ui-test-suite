
from playwright.sync_api import Page, expect
from pages.navbar_component import NavbarComponent
from pages.yield_simulator_page import YieldSimulatorPage


def test_visualizar_tabela_de_projecao(
    logged_page: Page,
    navbar: NavbarComponent,
    yield_simulator_page: YieldSimulatorPage,
):
    """US03: o simulador exibe a tabela de projeção mês a mês."""
    navbar.navegar_para_simulador()

    yield_simulator_page.set_months(12)
    yield_simulator_page.calculate_projection()

    expect(yield_simulator_page.monthly_projection_table).to_be_visible(timeout=10000)


def test_calcular_projecao_de_12_meses(
    logged_page: Page,
    navbar: NavbarComponent,
    yield_simulator_page: YieldSimulatorPage,
):
    """US03: o simulador permite calcular uma projeção de 12 meses."""
    navbar.navegar_para_simulador()

    yield_simulator_page.set_months(12)
    yield_simulator_page.calculate_projection()

    expect(yield_simulator_page.get_monthly_rows()).to_have_count(12)


def test_calcular_projecao_de_60_meses(
    logged_page: Page,
    navbar: NavbarComponent,
    yield_simulator_page: YieldSimulatorPage,
):
    """US03: o simulador permite calcular uma projeção de 60 meses."""
    navbar.navegar_para_simulador()

    yield_simulator_page.set_months(60)
    yield_simulator_page.calculate_projection()

    expect(yield_simulator_page.get_monthly_rows()).to_have_count(60)


def test_visualizar_tipos_de_ativos_na_tabela(
    logged_page: Page,
    navbar: NavbarComponent,
    yield_simulator_page: YieldSimulatorPage,
):
    """US03: valida as colunas dos tipos de ativos."""
    navbar.navegar_para_simulador()

    yield_simulator_page.set_months(12)
    yield_simulator_page.calculate_projection()

    expect(yield_simulator_page.get_monthly_headers()).to_contain_text(
        ["Mês", "Poupança", "CDB"]
    )
