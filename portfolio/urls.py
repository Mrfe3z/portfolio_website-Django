from django.urls import path
from . import views

app_name = 'portfolio'
urlpatterns = [
    path('index/', views.index, name='indexpage'),
    path('works/', views.works, name='workspage'),
    path('work/', views.work, name='workpage'),
    path('contact/', views.contact, name='contactspage'),
    path('about/', views.about, name='aboutspage'),
    path('thankyou/', views.close, name='thankspage')
]
