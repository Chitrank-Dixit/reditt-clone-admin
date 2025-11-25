"""Views for users app."""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from apps.authentication.models import User
from .models import UserFollow, UserProfile
from .serializers import (
    UserDetailSerializer,
    UserProfileSerializer,
    UserFollowSerializer,
    BlockUserSerializer,
)
from .permissions import IsAdminUser, IsOwnerOrAdmin


class UserViewSet(viewsets.ModelViewSet):
    """ViewSet for User operations."""
    
    queryset = User.objects.all()
    serializer_class = UserDetailSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["username", "email", "first_name", "last_name"]
    ordering_fields = ["username", "created_at"]
    ordering = ["-created_at"]
    
    def get_queryset(self):
        """Filter out blocked users for non-admin users."""
        queryset = super().get_queryset()
        if not (self.request.user.is_admin or self.request.user.is_staff):
            queryset = queryset.filter(is_blocked=False)
        return queryset
    
    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def follow(self, request, pk=None):
        """Follow a user."""
        user_to_follow = self.get_object()
        
        if request.user == user_to_follow:
            return Response(
                {"error": "You cannot follow yourself"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        follow, created = UserFollow.objects.get_or_create(
            follower=request.user,
            following=user_to_follow
        )
        
        if created:
            return Response(
                {"message": f"You are now following {user_to_follow.username}"},
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(
                {"message": f"You are already following {user_to_follow.username}"},
                status=status.HTTP_200_OK
            )
    
    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def unfollow(self, request, pk=None):
        """Unfollow a user."""
        user_to_unfollow = self.get_object()
        
        try:
            follow = UserFollow.objects.get(
                follower=request.user,
                following=user_to_unfollow
            )
            follow.delete()
            return Response(
                {"message": f"You have unfollowed {user_to_unfollow.username}"},
                status=status.HTTP_200_OK
            )
        except UserFollow.DoesNotExist:
            return Response(
                {"error": f"You are not following {user_to_unfollow.username}"},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    @action(detail=True, methods=["get"], permission_classes=[IsAuthenticated])
    def followers(self, request, pk=None):
        """Get list of followers."""
        user = self.get_object()
        followers = UserFollow.objects.filter(following=user)
        serializer = UserFollowSerializer(followers, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=["get"], permission_classes=[IsAuthenticated])
    def following(self, request, pk=None):
        """Get list of users being followed."""
        user = self.get_object()
        following = UserFollow.objects.filter(follower=user)
        serializer = UserFollowSerializer(following, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=["post"], permission_classes=[IsAdminUser])
    def block(self, request, pk=None):
        """Block a user (admin only)."""
        user = self.get_object()
        
        if user.is_superuser:
            return Response(
                {"error": "Cannot block a superuser"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user.is_blocked = True
        user.save()
        
        return Response(
            {"message": f"User {user.username} has been blocked"},
            status=status.HTTP_200_OK
        )
    
    @action(detail=True, methods=["post"], permission_classes=[IsAdminUser])
    def unblock(self, request, pk=None):
        """Unblock a user (admin only)."""
        user = self.get_object()
        user.is_blocked = False
        user.save()
        
        return Response(
            {"message": f"User {user.username} has been unblocked"},
            status=status.HTTP_200_OK
        )


class UserProfileViewSet(viewsets.ModelViewSet):
    """ViewSet for UserProfile operations."""
    
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    
    def perform_create(self, serializer):
        """Create profile for current user."""
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=["get"], permission_classes=[IsAuthenticated])
    def me(self, request):
        """Get current user's profile."""
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        serializer = self.get_serializer(profile)
        return Response(serializer.data)
    
    @action(detail=False, methods=["put", "patch"], permission_classes=[IsAuthenticated])
    def update_me(self, request):
        """Update current user's profile."""
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        serializer = self.get_serializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
