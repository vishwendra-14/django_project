from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Guard
from .serializers import GuardSerializer


@api_view(['GET'])
def guard_list(request):
    guards = Guard.objects.all()
    serializer = GuardSerializer(guards, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def guard_detail(request, pk):
    guard = Guard.objects.get(id=pk)
    serializer = GuardSerializer(guard)
    return Response(serializer.data)
