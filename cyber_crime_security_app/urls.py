from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('my-complaints/', views.my_complaints, name='my_complaints'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
path('update-status/<int:cid>/', views.update_status, name='update_status'),


    path('logout/', views.logout_view, name='logout'),

    path('complaint/', views.complaint, name='complaint'),
    path('track/', views.track_complaint, name='track_complaint'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    
]
