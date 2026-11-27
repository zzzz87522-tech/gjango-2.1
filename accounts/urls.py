from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('cabinet/', views.cabinet, name='cabinet'),
    path('requests/new/', views.request_create, name='request_create'),
    path('requests/<int:pk>/delete/', views.request_delete, name='request_delete'),
]
