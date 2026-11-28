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
    path('superadmin/', views.admin_panel, name='admin_panel'),
    path('superadmin/requests/<int:pk>/status/<str:action>/', views.request_status, name='request_status'),
    path('superadmin/categories/', views.admin_categories, name='admin_categories'),
    path('superadmin/categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
    path('categories/<int:pk>/edit/', views.admin_edit_category, name='edit_category'),

]
