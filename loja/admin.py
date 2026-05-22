from django.contrib import admin

from loja.models import GamesModel,InicioBannerImages,GamesCategorias
# Register your models here.
@admin.register(GamesModel)
class GamesModelAdmin(admin.ModelAdmin):
    filter_horizontal = ("categoria",)
admin.site.register(InicioBannerImages)
admin.site.register(GamesCategorias)