from django.shortcuts import render
from loja.models import InicioBannerImages, GamesModel,GamesCategorias

# Create your views here.

def index(request):
    banners_images = InicioBannerImages.objects.all()
    todos_games = GamesModel.objects.all()
    ultimos_lancamentos = GamesModel.ultimos_lancamentos()
    todas_categorias = GamesCategorias.pegar_todas_categorias()

    return render(request,"index.html",
                  {"banner_images":banners_images,
                   "ultimos_lancamentos":ultimos_lancamentos,
                   "todas_categorias":todas_categorias,
                   "todos_games":todos_games}
                   )
def game(request,game_id):
    game_query = GamesModel.objects.all().filter(id=game_id)
    game_model = game_query[0]
    return render(request,"game_page.html",{
        'game_model': game_model,
    })
def buscar(request):
    nome_jogo = request.GET.get('nome')
    game_query = GamesModel.objects.all().filter(titulo__icontains=nome_jogo)
    return render(request,"game_buscar.html",{
        'game_query': game_query,
        'busca_nome': nome_jogo,
    })