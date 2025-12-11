from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import PostViewSet, RegisterView

router = DefaultRouter()
router.register(r'posts', PostViewSet, basename='post')

urlpatterns = [
    path('', include(router.urls)),
    path('auth/register/', RegisterView.as_view(), name='register'),
]