from django.urls import path
from .import views

urlpatterns = [
    path('', views.posts, name='posts'),
    path('post_detail/<int:post_id>', views.post_detail, name='post_detail'),
    path('create/', views.create_post, name='create_post'),
]
