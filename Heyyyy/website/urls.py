from django.urls import path
from . import views
from .views import chat_view

# Create your views here.

urlpatterns = [

    path('',views.home,name=''),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("chat<str:username>/", chat_view, name="chat"),
    path("delete-message/<int:message_id>/", views.delete_message, name="delete_message"),
]


