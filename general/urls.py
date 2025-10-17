from django.urls import path
from . import views

urlpatterns = [
    path('get-current-period/', views.GetCurrentPeriod.as_view(), name='get_current_period'),
]