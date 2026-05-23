from django.db import models
from decimal import Decimal

class GamesCategorias(models.Model):
    nome_categoria = models.CharField(max_length=100,null=False,blank=False,default="")
    @staticmethod
    def pegar_todas_categorias():
        return GamesCategorias.objects.all()
    def __str__(self) -> str:
        return self.nome_categoria;
# Create your models here.
class GamesModel(models.Model):

    titulo = models.CharField("titulo",null=False,max_length=100,blank=False)
    data_lancamento = models.DateField("data",null=False,blank=False)
    image_path = models.ImageField("image_path",null=False,blank=False,upload_to="uploads/")
    descricao = models.CharField("descricao",null=False,blank=False,max_length=500)
    categoria = models.ManyToManyField(GamesCategorias,blank=False,null=False)
    preco = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=Decimal('0.00'))
    pre_venda = models.BooleanField("pre venda",null=False,blank=False,default=False)

    @staticmethod
    def ultimos_lancamentos():
        lista_games_recentes = GamesModel.objects.all().order_by('-data_lancamento')
        return lista_games_recentes
    
    def __str__(self) -> str:
        return self.titulo
    
    @staticmethod
    def filtrar_por_categoria(categoria):
        return GamesModel.objects.all().filter(categoria=categoria) 
    def pegar_categorias_game(self):
        categoria = self.categoria.all()
        return categoria   
class InicioBannerImages(models.Model):
    titulo = models.CharField("titulo",null=False,blank=False,max_length=100)
    image_path = models.ImageField("image_path",upload_to="uploads/")
    def __str__(self) -> str:
        return self.titulo
        