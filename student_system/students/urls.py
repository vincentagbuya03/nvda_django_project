from django.urls import path
from students import views

urlpatterns = [
    path('', views.students_list, name='students_list'),
    path('home/', views.home, name='home'),
    path('login/', views.login, name='login'),
    path('<int:id>/', views.students, name='students'),
    path('create/', views.student_create, name='student_create'),
    path('<int:id>/edit/', views.student_update, name='student_update'),
    path('<int:id>/delete/', views.student_delete, name='student_delete'),
]
