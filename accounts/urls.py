from django.urls import path
from . import views

app_name = 'accounts'
urlpatterns = [
    path('', views.mon_compte, name='mon_compte')
]
