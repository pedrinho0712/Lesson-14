from django.urls import path
from . import views

# This names the app for URL references
app_name = "todoapp"

urlpatterns = [

    # Home page
    path('', views.index, name='index'),

    # Add task page
    path('add/', views.add, name='add'),
]