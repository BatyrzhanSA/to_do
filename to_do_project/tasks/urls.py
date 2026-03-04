from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('tasks/new/', views.create_task, name='create_task'),

    path('tasks/<int:task_id>/', views.view_task, name='view_task'),

    path('tasks/<int:task_id>/edit/', views.edit_task, name='edit_task'),
    path('tasks/<int:task_id>/delete/', views.delete_task, name='delete_task'),
    
    path('tasks/<int:task_id>/toggle/', views.toggle_task, name='toggle_task'),
]
