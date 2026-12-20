from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated

from .serializers import UserSerializer, ProfileSerializer, SocialAccountSerializer


@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return JsonResponse(serializer.data, status=201)
    return JsonResponse(serializer.errors, status=400)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    email = request.data.get('email')
    if not email:
        return JsonResponse({'email': 'This field is required.'}, status=400)
    return JsonResponse({'email': email, 'message': 'Login request received.'}, status=200)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
    return JsonResponse({'message': 'Successfully logged out.'}, status=200)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def update_profile(request):
    serializer = ProfileSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return JsonResponse(serializer.data, status=200)
    return JsonResponse(serializer.errors, status=400)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def social_login(request):
    serializer = SocialAccountSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return JsonResponse(serializer.data, status=200)
    return JsonResponse(serializer.errors, status=400)
