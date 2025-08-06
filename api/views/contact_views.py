from django.shortcuts import render
from rest_framework.decorators import api_view, renderer_classes, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.renderers import JSONRenderer
from rest_framework import status
from ..models import *
from ..serializers import *
from django.shortcuts import get_object_or_404
from django.db.models import Q
# Create your views here.

@api_view(['GET'])
@renderer_classes([JSONRenderer])
@permission_classes([AllowAny])
def contact_list(request):
    search_query = request.query_params.get('search', None)
    contacts = Contact.objects.all().order_by("-id")

    if search_query:
        contacts = Contact.filter(Q(name__icontains=search_query))

    serializer = ContactSerializers(contacts, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@renderer_classes([JSONRenderer])
@permission_classes([AllowAny])
def contact_create(request):
    serializer = ContactSerializers(data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@renderer_classes([JSONRenderer])
@permission_classes([IsAuthenticated])
def contact_delete(request, pk):
    category = get_object_or_404(Contact, pk=pk)
    category.delete()
    return Response({"detail": "Category deleted successfully."}, status=status.HTTP_200_OK)