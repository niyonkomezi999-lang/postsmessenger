from django.contrib import admin
from django.urls import path
from . import views 

urlpatterns = [
     #path('', views.article_list, name='article_list'),
    path('', views.accueil, name='accueil'), # La page par défaut
    path('inscription/', views.inscription, name='inscription'),
    path('se_connecter/', views.se_connecter, name='se_connecter'),
    path('creer_posts/', views.creer_posts, name='creer_posts'),
    path('liste_utilisateurs/', views.liste_utilisateurs, name='liste_utilisateurs'),
    path('desabone_abone/<int:user_id>/', views.desabone_abone, name='desabone_abone'),
    path('publications/<int:user_id>/', views.voir_publication, name='voir_publication'),
    path('tous_publications/', views.tous_publications, name='tous_publications'),
]