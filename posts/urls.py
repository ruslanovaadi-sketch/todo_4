from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),

    path('completed/', views.completed_tasks, name='completed_tasks'),

    path('pending/', views.pending_tasks, name='pending_tasks'),

    path('complete/<int:task_id>/', views.complete_task, name='complete_task'),

    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),

    path('update/<int:task_id>/', views.update_task, name='update_task'),
]