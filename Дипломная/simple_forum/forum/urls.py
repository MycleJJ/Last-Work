from django.urls import path
from . import views

urlpatterns = [
    # Главная страница
    path('', views.home, name='home'),
    
    # Категории
    path('category/<int:category_id>/', views.category_topics, name='category_topics'),
    
    # Темы
    path('topic/new/', views.create_topic, name='create_topic'),
    path('', views.home, name='home'),
    path('category/<int:category_id>/', views.category_topics, name='category_topics'),
    path('topic/<int:topic_id>/', views.topic_detail, name='topic_detail'),
    path('topic/<int:topic_id>/reply/', views.create_post, name='create_post'),
    path('post/<int:post_id>/edit/', views.edit_post, name='edit_post'),
    path('post/<int:post_id>/delete/', views.delete_post, name='delete_post'),
    path('topic/<int:topic_id>/edit/', views.edit_topic, name='edit_topic'),
    path('topic/<int:topic_id>/delete/', views.delete_topic, name='delete_topic'),
    # Сообщения
    path('topic/<int:topic_id>/reply/', views.create_post, name='create_post'),
    path('post/<int:pk>/edit/', views.edit_post, name='edit_post'),
    path('post/<int:pk>/delete/', views.delete_post, name='delete_post'),
    
    # Категории (управление)
    path('categories/', views.category_list, name='category_list'),
    path('category/new/', views.create_category, name='create_category'),
    path('category/<int:category_id>/delete/', views.delete_category, name='delete_category'),
    # регистрация
    path('accounts/logout/', views.custom_logout, name='logout'),
]