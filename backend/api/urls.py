from django.urls import path
from . import views

urlpatterns = [
    path('predict-timing/', views.predict_timing, name='predict-timing'),
]
