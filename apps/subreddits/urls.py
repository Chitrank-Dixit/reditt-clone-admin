"""URL routes for Subreddits app."""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SubredditViewSet, SubredditMemberViewSet

router = DefaultRouter()
router.register(r"subreddits", SubredditViewSet, basename="subreddit")
router.register(r"subreddit-members", SubredditMemberViewSet, basename="subreddit-member")

urlpatterns = [
    path("", include(router.urls)),
]
