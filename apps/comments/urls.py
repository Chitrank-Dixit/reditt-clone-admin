"""URL routes for Comments app."""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CommentViewSet, CommentVoteViewSet

router = DefaultRouter()
router.register(r"comments", CommentViewSet, basename="comment")
router.register(r"comment-votes", CommentVoteViewSet, basename="comment-vote")

urlpatterns = [
    path("", include(router.urls)),
]
