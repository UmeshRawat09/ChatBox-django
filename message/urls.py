from django.urls import path
from . import views


urlpatterns = [
    path('<int:userid>/', views.message, name='message')
]
