from django.urls import path
from . import views
app_name = 'profiles'
urlpatterns = [
    path('', views.home, name='homepage'),
    path('contact/', views.contact, name='contactpage'),
    path('service/', views.service, name='servicepage'),
    path('service/detail/<int:id>/', views.detail, name='detailspage')

]
