from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Environment, FeatureFlag
from .serializers import EnvironmentSerializer, FeatureFlagSerializer, EvaluationRequestSerializer
from .services import evaluate_flag

class EnvironmentListCreateView(generics.ListCreateAPIView):
    queryset = Environment.objects.all().order_by("name")
    serializer_class = EnvironmentSerializer

class FeatureFlagListCreateView(generics.ListCreateAPIView):
    queryset = FeatureFlag.objects.prefetch_related("environments").all().order_by("key")
    serializer_class = FeatureFlagSerializer

class FeatureFlagDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = FeatureFlag.objects.prefetch_related("environments").all()
    serializer_class = FeatureFlagSerializer

class EvaluateFlagView(APIView):
    def post(self, request):
        serializer = EvaluationRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = evaluate_flag(**serializer.validated_data)
        code = status.HTTP_200_OK if result.get("reason") != "flag_not_found" else status.HTTP_404_NOT_FOUND
        return Response(result, status=code)
