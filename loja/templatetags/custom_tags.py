from django import template
from loja.models import GamesModel, GamesCategorias

register = template.Library()

@register.simple_tag
def filtrar_game_por_categoria(categoria):
    return GamesModel.objects.all().filter(categoria=categoria)

