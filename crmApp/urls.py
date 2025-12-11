from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    #path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.user_register, name='register'),
    path('add_record/', views.add_record, name='add_record'),
    path('record/<int:id>/', views.user_record, name='record'),
    path('record/delete/<int:id>/', views.delete_record, name='delete_record'),
    path('record/update/<int:id>/', views.update_record, name='update_record'),

]