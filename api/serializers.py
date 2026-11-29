from rest_framework import serializers

from services.models import Service
from weddings.models import Wedding
from inquiries.models import WeddingInquiry


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'name', 'category', 'description']


class WeddingSerializer(serializers.ModelSerializer):
    services = ServiceSerializer(many=True, read_only=True)

    class Meta:
        model = Wedding
        fields = ['id', 'name', 'price', 'description', 'image_url', 'image', 'services']


class WeddingInquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = WeddingInquiry
        fields = [
            'id', 'wedding', 'bride_name', 'groom_name',
            'wedding_date', 'location', 'guest_count',
            'message', 'status', 'created_at',
        ]
