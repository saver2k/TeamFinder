from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    path('', views.project_list_view, name='list'),
    path('project/list/', views.project_list_view, name='list_alt'),
    path('projects/<int:pk>/', views.project_detail_view, name='detail'),
    path('projects/create/', views.project_create_view, name='create'),
    path('projects/<int:pk>/edit/', views.project_edit_view, name='edit'),
    path('projects/<int:pk>/close/', views.project_close_view, name='close'),
    path('projects/<int:pk>/join/', views.project_join_view, name='join'),
    path('projects/<int:pk>/favorite/', views.toggle_favorite_view, name='toggle_favorite'),
    path('favorites/', views.favorites_view, name='favorites'),
]
