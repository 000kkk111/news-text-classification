from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('list/', views.news_list, name='news_list'),
    path('list/<int:category_id>/', views.news_list, name='news_list_by_category'),
    path('detail/<int:news_id>/', views.news_detail, name='news_detail'),
    path('search/', views.search, name='search'),
]
