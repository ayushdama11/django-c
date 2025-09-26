from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    # path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    # path('userform/', views.userform, name='userform'),
    path('css/', views.css, name='css'),
    path('json/', views.data),
    path('datalist/', views.datalist),
    path('site/<str:user>/', views.site_user, name='site_user'),
    path('search/<value>/', views.search),
    path('about/', views.about, name='about')
]
