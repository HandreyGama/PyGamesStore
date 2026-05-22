from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from loja.views import index, game,buscar

urlpatterns = [
    path('',index,name="index"),
    path('game/id/<int:game_id>',game,name="game"),
    path('buscar/',buscar,name="buscar")
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)