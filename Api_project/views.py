from django.http import JsonResponse
from .models import Items
from .serializers import ItemSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


@api_view(['GET', 'POST'])
def item_list(request):
    if request.method == 'GET':

        items = Items.objects.all()
        serializer = ItemSerializer(items, many=True)
        return JsonResponse({'Items': serializer.data} ,safe=False)
    if request.method == 'POST':
        serializerc = ItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)