from rest_framework.decorators import api_view, permission_classes, renderer_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework.renderers import JSONRenderer
from django.shortcuts import get_object_or_404
from ..models import CategoryModel
from ..serializers import CategorySerializer

@api_view(['GET'])
@permission_classes([AllowAny])
@renderer_classes([JSONRenderer])
def category_list(request):
    search = request.query_params.get('search', None)
    categories = CategoryModel.objects.all().order_by('-created_at')
    if search:
        categories = categories.filter(name__icontains=search)
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
@renderer_classes([JSONRenderer])
def category_create(request):
    serializer = CategorySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([AllowAny])
@renderer_classes([JSONRenderer])
def category_detail(request, pk):
    category = get_object_or_404(CategoryModel, pk=pk)
    serializer = CategorySerializer(category)
    return Response(serializer.data)

@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
@renderer_classes([JSONRenderer])
def category_update(request, pk):
    category = get_object_or_404(CategoryModel, pk=pk)
    serializer = CategorySerializer(category, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
@renderer_classes([JSONRenderer])
def category_delete(request, pk):
    category = get_object_or_404(CategoryModel, pk=pk)
    category.delete()
    return Response({"detail": "Category deleted successfully."}, status=status.HTTP_200_OK)
