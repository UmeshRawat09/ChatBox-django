from django.urls import path
from . import views
from .views import Login,SignUp,Search


urlpatterns = [
    path('login/', Login.as_view(), name='login'),
    path('signup/', SignUp.as_view(), name='signup'),
    path('logout/', views.logout, name="logout"),
    path('search', Search.as_view(), name='search'),
]

