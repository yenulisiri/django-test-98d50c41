from django.urls import path
from . import views

urlpatterns = [
    path('calculations/', views.CalculationAPIView.as_view(), name='calculation-list'),
    path('calculations/<int:pk>/', views.CalculationAPIView.as_view(), name='calculation-detail'),
    path('reset/', views.ResetCalculationAPIView.as_view(), name='reset-calculation')
]