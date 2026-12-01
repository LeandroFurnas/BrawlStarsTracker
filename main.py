
import re
from threading import Thread

from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp, sp
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle

# Comunicação com o nosso backend FastAPI
from services.backend_client import (
    get_player,
    get_battlelog,
    get_brawlers
)

from models.player import Player
from models.battle import Battle


# Configuração da janela
# Nao definir Window.size: o Android deve usar o tamanho real do ecrã.
Window.clearcolor = (0.035, 0.075, 0.16, 1)


# Formatar nomes dos modos e mapas
def format_name(name):
    if not name:
        return "Desconhecido"

    name = re.sub(
        r"(?<=[a-z])(?=[A-Z])",
        " ",
        str(name)
    )

    return name.replace("_", " ").title()


# Cartões da interface
class Card(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        with self.canvas.before:
            Color(0.07, 0.13, 0.25, 1)

            self.background = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(15)]
            )

        self.bind(
            pos=self.update_background,
            size=self.update_background
        )

    def update_background(self, *args):
        self.background.pos = self.pos
        self.background.size = self.size


# Ecrã principal
class MainScreen(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"

        # Scroll geral para adaptar o conteúdo a ecrãs de telemóvel.
        page_scroll = ScrollView(
            do_scroll_x=False,
            do_scroll_y=True,
            bar_width=dp(4),
            scroll_type=["bars", "content"]
        )

        content = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(12),
            padding=[dp(16), dp(18), dp(16), dp(20)]
        )
        content.bind(minimum_height=content.setter("height"))

        page_scroll.add_widget(content)
        self.add_widget(page_scroll)

        # Cabeçalho
        content.add_widget(Label(
            text="[color=FFD43B]BRAWL STARS[/color] [color=FFFFFF]TRACKER[/color]",
            markup=True,
            font_size=sp(30),
            bold=True,
            size_hint_y=None,
            height=dp(55)
        ))

        content.add_widget(Label(
            text="Consulta as estatísticas do teu jogador",
            font_size=sp(16),
            color=(0.7, 0.78, 0.9, 1),
            size_hint_y=None,
            height=dp(25)
        ))

        # Cartão de pesquisa
        search_card = Card(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(12),
            size_hint_y=None,
            height=dp(190)
        )

        search_card.add_widget(Label(
            text="PESQUISAR JOGADOR",
            font_size=sp(18),
            bold=True,
            color=(1, 1, 1, 1)
        ))

        self.player_input = TextInput(
            hint_text="Introduz o teu Player Tag (#...)",
            multiline=False,
            size_hint_y=None,
            height=dp(48),
            font_size=sp(16),
            background_color=(0.12, 0.19, 0.31, 1),
            foreground_color=(1, 1, 1, 1),
            hint_text_color=(0.6, 0.67, 0.78, 1),
            cursor_color=(1, 0.83, 0.2, 1),
            padding=[dp(12), dp(13)]
        )

        search_card.add_widget(self.player_input)

        self.search_button = Button(
            text="PESQUISAR",
            size_hint_y=None,
            height=dp(45),
            background_normal="",
            background_color=(0.95, 0.65, 0.12, 1),
            color=(0.05, 0.08, 0.15, 1),
            bold=True,
            font_size=sp(16)
        )

        self.search_button.bind(
            on_press=self.search_player
        )

        search_card.add_widget(self.search_button)
        content.add_widget(search_card)

        # Cartão do perfil
        player_card = Card(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(8),
            size_hint_y=None,
            height=dp(180)
        )

        player_card.add_widget(Label(
            text="[color=FFD43B]PERFIL DO JOGADOR[/color]",
            markup=True,
            font_size=sp(18),
            bold=True,
            size_hint_y=None,
            height=dp(30)
        ))

        self.player_result = Label(
            text="Nenhum jogador pesquisado.",
            font_size=sp(15),
            color=(0.85, 0.89, 0.96, 1)
        )

        player_card.add_widget(self.player_result)
        content.add_widget(player_card)

        # Cartão do histórico
        battle_card = Card(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(8),
            size_hint_y=None,
            height=dp(330)
        )

        battle_card.add_widget(Label(
            text="[color=FFD43B]ÚLTIMAS BATALHAS[/color]",
            markup=True,
            font_size=sp(18),
            bold=True,
            size_hint_y=None,
            height=dp(30)
        ))

        # Área com scroll
        battle_scroll = ScrollView(
            do_scroll_x=False,
            do_scroll_y=True,
            bar_width=dp(5),
            scroll_type=["bars", "content"]
        )

        self.battle_result = Label(
            text="O histórico aparecerá aqui.",
            font_size=sp(14),
            color=(0.85, 0.89, 0.96, 1),
            halign="left",
            valign="top",
            size_hint_y=None
        )

        # Ajustar largura do texto
        self.battle_result.bind(
            width=lambda instance, value:
            setattr(instance, "text_size", (value, None))
        )

        # Ajustar altura à quantidade de texto
        self.battle_result.bind(
            texture_size=lambda instance, value:
            setattr(instance, "height", value[1])
        )

        battle_scroll.add_widget(self.battle_result)
        battle_card.add_widget(battle_scroll)

        content.add_widget(battle_card)

    # Iniciar pesquisa
    def search_player(self, instance):

        player_tag = self.player_input.text.strip()

        if not player_tag:
            self.player_result.text = "Introduz um Player Tag!"
            return

        self.search_button.disabled = True
        self.search_button.text = "A PESQUISAR..."

        self.player_result.text = "A consultar o backend..."
        self.battle_result.text = "A carregar histórico..."

        Thread(
            target=self.load_player_data,
            args=(player_tag,),
            daemon=True
        ).start()

    # Consultar os dados através do FastAPI
    def load_player_data(self, player_tag):

        # Primeiro pedido: perfil do jogador
        try:
            player_data = get_player(player_tag)
            player = Player.from_api_data(player_data)

        except Exception as error:

            error_message = str(error)

            Clock.schedule_once(
                lambda dt, message=error_message:
                self.show_error(message)
            )

            return

        # Segundo pedido: histórico de batalhas
        try:
            battle_data = get_battlelog(player_tag)

            battles = [
                Battle.from_api_data(item)
                for item in battle_data.get("items", [])
            ]

            battle_error = None

        except Exception as error:

            battles = []
            battle_error = str(error)

        # Enviar os resultados para a interface
        Clock.schedule_once(
            lambda dt, p=player, b=battles, e=battle_error:
            self.show_results(p, b, e)
        )

    # Apresentar os resultados
    def show_results(self, player, battles, battle_error=None):

        # Dados do jogador
        self.player_result.text = (
            f"Nome: {player.name}\n"
            f"Tag: {player.tag}\n"
            f"Troféus: {player.trophies:,}\n"
            f"Recorde: {player.highest_trophies:,}\n"
            f"Nível: {player.exp_level}"
        )

        # Dados das batalhas
        if battle_error:

            self.battle_result.text = (
                "Perfil carregado!\n"
                f"Erro no histórico: {battle_error}"
            )

        elif not battles:

            self.battle_result.text = (
                "Não foram encontradas batalhas."
            )

        else:

            battle_text = ""

            for battle in battles[:20]:

                mode = format_name(battle.mode)
                map_name = format_name(battle.map_name)

                if battle.trophy_change is not None:
                    trophy_text = f"{battle.trophy_change:+}"
                else:
                    trophy_text = "N/D"

                battle_text += (
                    f"\n{mode} | {map_name}\n"
                    f"Tipo: {battle.battle_type}\n"
                    f"Resultado: {battle.result}\n"
                    f"Troféus: {trophy_text}\n"
                    "-------------------------\n"
                )

            self.battle_result.text = battle_text

    # Apresentar erros do perfil
    def show_error(self, error):

        self.player_result.text = f"Erro: {error}"

        self.battle_result.text = (
            "Não foi possível carregar o histórico."
        )

        self.search_button.disabled = False
        self.search_button.text = "PESQUISAR"

    # Reativar botão após apresentar resultados
    def show_results(self, player, battles, battle_error=None):

        # Dados do jogador
        self.player_result.text = (
            f"Nome: {player.name}\n"
            f"Tag: {player.tag}\n"
            f"Troféus: {player.trophies:,}\n"
            f"Recorde: {player.highest_trophies:,}\n"
            f"Nível: {player.exp_level}"
        )

        if battle_error:
            self.battle_result.text = (
                "Perfil carregado!\n"
                f"Erro no histórico: {battle_error}"
            )

        elif not battles:
            self.battle_result.text = (
                "Não foram encontradas batalhas."
            )

        else:
            battle_text = ""

            for battle in battles[:20]:

                mode = format_name(battle.mode)
                map_name = format_name(battle.map_name)

                trophy_text = (
                    f"{battle.trophy_change:+}"
                    if battle.trophy_change is not None
                    else "N/D"
                )

                battle_text += (
                    f"\n{mode} | {map_name}\n"
                    f"Tipo: {battle.battle_type}\n"
                    f"Resultado: {battle.result}\n"
                    f"Troféus: {trophy_text}\n"
                    "-------------------------\n"
                )

            self.battle_result.text = battle_text

        self.search_button.disabled = False
        self.search_button.text = "PESQUISAR"


# Aplicação
class BrawlStarsTrackerApp(App):

    def build(self):
        self.title = "Brawl Stats Tracker"
        return MainScreen()


if __name__ == "__main__":
    BrawlStarsTrackerApp().run()
