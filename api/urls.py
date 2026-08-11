from django.urls import path
from .views import HelloView, Profile

urlpatterns = [
    path('hello/', HelloView.as_view()),
    path('profile/', Profile.as_view())
]


