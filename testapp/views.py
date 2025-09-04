from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Calculation
from .serializers import CalculationSerializer
from rest_framework import status
from rest_framework.permissions import IsAuthenticated,AllowAny

class CalculationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        calculations = Calculation.objects.filter(user=request.user).order_by('-timestamp')
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CalculationSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            calculation = Calculation.objects.get(pk=pk, user=request.user)
            calculation.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Calculation.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)


class ResetCalculationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        Calculation.objects.filter(user=request.user).delete()
        return Response({'message': 'Calculation history reset successfully.'}, status=status.HTTP_204_NO_CONTENT)