"""URL routes for Posts app."""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, PostVoteViewSet

router = DefaultRouter()
router.register(r"posts", PostViewSet, basename="post")
router.register(r"post-votes", PostVoteViewSet, basename="post-vote")

urlpatterns = [
    path("", include(router.urls)),
]
