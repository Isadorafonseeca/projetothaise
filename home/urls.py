from django.urls import path
from . import views

app_name = 'home'

urlpatterns = [
    path('', views.home, name='home'),
    path('cadastrar/', views.cadastrar, name='cadastrar'),
    path('cadastrar/confirm/<int:pk>/', views.cadastro_confirm, name='cadastro_confirm'),
    path('consultar/', views.consultar, name='consultar'),
    path('consultar/resultado/', views.consulta_resultado, name='consulta_resultado'),
    path('listar/', views.listar, name='listar'),
    path('livro/<int:pk>/', views.detalhe, name='detalhe'),
    path('livro/<int:pk>/excluir/', views.excluir_confirm, name='excluir_confirm'),
    path('sobre/', views.sobre, name='sobre'),
    path('contato/', views.contato, name='contato'),
]
