from django.urls import path
from .views import pingView

urlpatterns = [
    path('ping/', pingView.as_view(), name='ping'),
]