
from django.urls import path
from . import views

urlpatterns = [

    path('', views.index, name='index'),

    path('add/', views.add_fine, name='add_fine'),

    path('edit/<int:id>/', views.edit_fine, name='edit_fine'),

    path('delete/<int:id>/', views.delete_fine, name='delete_fine'),

]
