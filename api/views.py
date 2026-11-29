from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated

from api.serializers import WeddingSerializer, ServiceSerializer, WeddingInquirySerializer
from weddings.models import Wedding
from services.models import Service
from inquiries.models import WeddingInquiry


class WeddingListAPIView(ListAPIView):
    queryset = Wedding.objects.all().prefetch_related('services')
    serializer_class = WeddingSerializer
    permission_classes = [AllowAny]


class WeddingRetrieveAPIView(RetrieveAPIView):
    queryset = Wedding.objects.all().prefetch_related('services')
    serializer_class = WeddingSerializer
    permission_classes = [AllowAny]


class ServiceListAPIView(ListAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [AllowAny]


class WeddingInquiryListAPIView(ListAPIView):
    serializer_class = WeddingInquirySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return WeddingInquiry.objects.filter(
            user=self.request.user
        ).order_by('-created_at')