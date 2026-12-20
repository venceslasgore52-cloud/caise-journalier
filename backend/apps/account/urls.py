from django.urls import path

from .views import (
    login_user,
    logout_user,
    register_user,
    social_login,
    update_profile,
)


urlpatterns = [
    path('register/', register_user, name='register_user'),
    path('login/', login_user, name='login_user'),
    path('logout/', logout_user, name='logout_user'),
    path('update-profile/', update_profile, name='update_profile'),
    path('social-login/', social_login, name='social_login'),
]
