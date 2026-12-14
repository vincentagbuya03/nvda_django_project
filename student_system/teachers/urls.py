from django.urls import path
from teachers import views

urlpatterns = [
    path('', views.teachers_list, name='teachers_list'),
    path('create/', views.teacher_create, name='teacher_create'),
    path('<int:id>/edit/', views.teacher_update, name='teacher_update'),
    path('<int:id>/delete/', views.teacher_delete, name='teacher_delete'),
]
