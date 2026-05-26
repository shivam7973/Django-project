from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='Home'),
    path('home/', views.home, name='hm'),
    path('logout/', views.user_logout, name='logout'),
    path('about/', views.about, name='Ab'),
    path('contact/', views.contact, name='cn'),
    path('department/', views.department, name='dp'),
    path('doctor/', views.doctor, name='do'),
    path('service/', views.service, name='ser'),

    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    path('register/', views.create, name='reg'),
    path('display/', views.Display, name='display'),
    path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),
    path('reply/<int:id>/',views.reply,name='reply'),
    path('myreply/',views.myreply,name='myreply'),
    path('nav/<str:page>/',views.set_nav,name='set_nav')
]





    
   
    

   
