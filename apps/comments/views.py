"""Views for Comments app."""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Comment, CommentVote
from .serializers import CommentSerializer, CommentVoteSerializer
from apps.authentication.permissions import IsAdminOrReadOnly, IsOwnerOrAdmin


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet for Comment CRUD operations, including nested comments."""
    
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["content", "author__username", "post__title"]
    ordering_fields = ["created_at", "author__username"]
    ordering = ["-created_at"]
    
    def perform_create(self, serializer):
        """Set author to request user on creation."""
        serializer.save(author=self.request.user)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def vote(self, request, pk=None):
        """Vote on a comment (upvote/downvote)."""
        comment = self.get_object()
        value = request.data.get("value")
        if value not in [1, -1]:
            return Response({"error": "Invalid vote value"}, status=status.HTTP_400_BAD_REQUEST)
        vote, created = CommentVote.objects.update_or_create(
            user=request.user, comment=comment, defaults={"value": value}
        )
        serializer = CommentVoteSerializer(vote)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAdminOrReadOnly])
    def hide(self, request, pk=None):
        """Hide a comment (admin only)."""
        comment = self.get_object()
        comment.is_hidden = True
        comment.save()
        return Response({"message": f"Comment hidden"}, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAdminOrReadOnly])
    def unhide(self, request, pk=None):
        """Unhide a comment (admin only)."""
        comment = self.get_object()
        comment.is_hidden = False
        comment.save()
        return Response({"message": f"Comment unhidden"}, status=status.HTTP_200_OK)


class CommentVoteViewSet(viewsets.ReadOnlyModelViewSet):
    """Read‑only viewset for listing comment votes."""
    
    queryset = CommentVote.objects.all()
    serializer_class = CommentVoteSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["user__username", "comment__id", "value"]
