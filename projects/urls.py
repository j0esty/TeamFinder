from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    path('list/', views.project_list, name='project_list'),
    path('create-project/', views.create_project, name='create_project'),
    path('favorites/', views.favorite_projects_page, name='favorites'), # Страница избранного
    path('<int:pk>/', views.project_detail, name='project_detail'),
    path('<int:project_id>/toggle-favorite/', views.toggle_favorite_status, name='toggle_favorite'), # Обработчик лайков
]