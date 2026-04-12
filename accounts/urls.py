from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView


app_name = 'accounts'
urlpatterns = [
    path('', views.mon_compte, name='mon_compte'),
    path('signup/', views.signup, name='signup'),
    path('accounts/logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path('edit/', views.edit_profile, name='edit_profile'),
]
