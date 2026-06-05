from django.urls import path
from . import views

app_name = "grades"

urlpatterns = [

    path('', views.index, name='index'),

    path(
        'add-player/',
        views.add_player,
        name='add_player'
    ),

    path(
        'add-session/',
        views.add_session,
        name='add_session'
    ),

    path(
        'api/sessions/',
        views.sessions_api,
        name='sessions_api'
    ),
    
    path(
     'register/',
       views.register_view,
       name='register'
    ),

    path(
      'login/',
      views.login_view,
      name='login'
    ),

    path(
      'logout/',
      views.logout_view,
      name='logout'
    ),
    
    path(
    'players/<int:player_id>/',
    views.player_detail,
    name='player_detail'
    ),

    path(
    'api/chart-data/',
    views.chart_data,
    name='chart_data'
    ),

]