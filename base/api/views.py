from rest_framework.decorators import api_view
from rest_framework.response import Response
from base.models import Room
from .serializers import RoomSerializer

@api_view(['GET'])
def getRoutes(request):
    routes = [
        'GET /api',
        'GET /api/rooms',
        'GET /api/rooms/:id'
    ]
    return Response(routes)

@api_view(['GET'])
def getRooms(request):
    rooms = Room.objects.all() #this returns objects which cannot be inserted in response, thats why we use serializres
    serializer = RoomSerializer(rooms, many=True) # many objects
    return Response(serializer.data) 

@api_view(['GET'])
def getRoom(request, pk):
    room = Room.objects.get(id=pk) #this returns objects which cannot be inserted in response, thats why we use serializres
    serializer = RoomSerializer(room)
    return Response(serializer.data)