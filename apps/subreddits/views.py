"""Views for Subreddits app."""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Subreddit, SubredditMember
from .serializers import SubredditSerializer, SubredditMemberSerializer
from apps.authentication.permissions import IsAdminOrReadOnly


class SubredditViewSet(viewsets.ModelViewSet):
    """ViewSet for Subreddit CRUD operations."""
    
    queryset = Subreddit.objects.all()
    serializer_class = SubredditSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["name", "description", "creator__username"]
    ordering_fields = ["name", "created_at"]
    ordering = ["-created_at"]
    
    def perform_create(self, serializer):
        """Set creator to the request user on creation."""
        serializer.save(creator=self.request.user)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def join(self, request, pk=None):
        """Join a subreddit (become a member)."""
        subreddit = self.get_object()
        membership, created = SubredditMember.objects.get_or_create(
            user=request.user, subreddit=subreddit
        )
        if created:
            return Response({"message": f"Joined {subreddit.name}"}, status=status.HTTP_201_CREATED)
        return Response({"message": f"Already a member of {subreddit.name}"}, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def leave(self, request, pk=None):
        """Leave a subreddit."""
        subreddit = self.get_object()
        try:
            membership = SubredditMember.objects.get(user=request.user, subreddit=subreddit)
            membership.delete()
            return Response({"message": f"Left {subreddit.name}"}, status=status.HTTP_200_OK)
        except SubredditMember.DoesNotExist:
            return Response({"error": "Not a member of this subreddit"}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAdminOrReadOnly])
    def hide(self, request, pk=None):
        """Hide a subreddit (admin only)."""
        subreddit = self.get_object()
        subreddit.is_hidden = True
        subreddit.save()
        return Response({"message": f"Subreddit {subreddit.name} hidden"}, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAdminOrReadOnly])
    def unhide(self, request, pk=None):
        """Unhide a subreddit (admin only)."""
        subreddit = self.get_object()
        subreddit.is_hidden = False
        subreddit.save()
        return Response({"message": f"Subreddit {subreddit.name} unhidden"}, status=status.HTTP_200_OK)


class SubredditMemberViewSet(viewsets.ReadOnlyModelViewSet):
    """Read‑only viewset for listing subreddit members."""
    
    queryset = SubredditMember.objects.all()
    serializer_class = SubredditMemberSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["user__username", "subreddit__name"]
