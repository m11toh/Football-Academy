from  rest_framework import generics, status
from .models import Player, Category
from .serializers import PlayerSerializer, CategorySerializer
from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.

# GET all players and POST a new player
class PlayerListCreateView(generics.ListCreateAPIView):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer

# GET, PUT, DELETE a specific player by ID
class PlayerRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer


# GET all categories and POST a new category
class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# class ReassignPlayerView(APIView):
#     def post(self, request):
#         old_coach_id = request.data.get('old_coach_id')
#         new_coach_id = request.data.get('new_coach_id')


class MovePlayerView(APIView):
   def post(self, request, pk):
    try:
        player = Player.objects.get(pk=pk)
    except Player.DoesNotExist:
        return Response({'error': 'Player not found'}, status=status.HTTP_404_NOT_FOUND)

    new_category_id = request.data.get('new_category_id')

    if not new_category_id:
        return Response({'error': 'category is required'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        new_category = Category.objects.get(id=new_category_id)

    except Category.DoesNotExist:
        return Response({'error': 'Category not found'}, status=status.HTTP_404_NOT_FOUND)

    #Permisiion check: 

    if not request.user.is_staff:
        return Response(
            {'error': 'You do not have permission to modify this player, contact head coach for more information'},
             status=status.HTTP_403_FORBIDDEN
             )

    #move player to new category
    player.category = new_category
    player.save()

    return Response({
        'message': 'Player moved successfully',
        "new_category": new_category.name,
        'new_coach': player.user.username if player.user else None
        }, status=status.HTTP_200_OK)
