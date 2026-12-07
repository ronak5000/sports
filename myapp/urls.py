from django.urls import path
from.import views

urlpatterns = [
    path("",views.index,name="index"),
    path("score/",views.score,name="score"),
    path("news/",views.news,name="news"),
    path("standing/",views.standing,name="standing"),
    path("teams/",views.teams,name="teams"),
    path("auth/",views.auth,name="auth"),
]
