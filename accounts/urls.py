from django.urls import path
from .views import RegisterView, LoginView
from accounts.views.media import ProfileImageView
from accounts.views.media import ProfileImageView, UserFileUploadView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path("profile/image/",ProfileImageView.as_view(),name="profile-image"),
    path("files/",UserFileUploadView.as_view(),name="user-file-upload"),
]