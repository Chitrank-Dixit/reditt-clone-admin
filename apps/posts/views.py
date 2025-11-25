"""Views for Posts app."""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Post, PostVote
from .serializers import PostSerializer, PostVoteSerializer
from apps.authentication.permissions import IsAdminOrReadOnly, IsOwnerOrAdmin


class PostViewSet(viewsets.ModelViewSet):
    """ViewSet for Post CRUD operations."""
    
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["title", "content", "author__username", "subreddit__name"]
    ordering_fields = ["created_at", "title"]
    ordering = ["-created_at"]
    
    def perform_create(self, serializer):
        """Set author to request user on creation."""
        serializer.save(author=self.request.user)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def vote(self, request, pk=None):
        """Vote on a post (upvote/downvote)."""
        post = self.get_object()
        value = request.data.get("value")
        if value not in [1, -1]:
            return Response({"error": "Invalid vote value"}, status=status.HTTP_400_BAD_REQUEST)
        vote, created = PostVote.objects.update_or_create(
            user=request.user, post=post, defaults={"value": value}
        )
        serializer = PostVoteSerializer(vote)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAdminOrReadOnly])
    def hide(self, request, pk=None):
        """Hide a post (admin only)."""
        post = self.get_object()
        post.is_hidden = True
        post.save()
        return Response({"message": f"Post '{post.title}' hidden"}, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAdminOrReadOnly])
    def unhide(self, request, pk=None):
        """Unhide a post (admin only)."""
        post = self.get_object()
        post.is_hidden = False
        post.save()
        return Response({"message": f"Post '{post.title}' unhidden"}, status=status.HTTP_200_OK)


class PostVoteViewSet(viewsets.ReadOnlyModelViewSet):
    """Read‑only viewset for listing post votes."""
    
    queryset = PostVote.objects.all()
    serializer_class = PostVoteSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["user__username", "post__title", "value"]
