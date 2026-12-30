from django.urls import path
from . import views

urlpatterns = [
    path('text/', views.classify_text, name='classify_text'),
    path('batch/', views.batch_classify, name='batch_classify'),
    path('history/', views.classification_history, name='classification_history'),
]
