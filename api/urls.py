from django.urls import path

from api.views import WeddingListAPIView, WeddingRetrieveAPIView, ServiceListAPIView, WeddingInquiryListAPIView

app_name = 'api'
urlpatterns = [
    path('weddings/', WeddingListAPIView.as_view(), name='wedding-list'),
    path('weddings/<int:pk>/', WeddingRetrieveAPIView.as_view(), name='wedding-details'),
    path('services/', ServiceListAPIView.as_view(), name='service-list'),
    path('inquiries/', WeddingInquiryListAPIView.as_view(), name='wedding-inquiry-list'),
]