from django.urls import path, include
from weddings import views

app_name = 'weddings'
urlpatterns = [
    path('', views.WeddingListView.as_view(), name='list'),
    path('create/', views.WeddingCreateView.as_view(), name='create'),
    path('<int:pk>/', include([
        path('', views.WeddingDetailsView.as_view(), name='details'),
        path('edit/', views.WeddingEditView.as_view(), name='edit'),
        path('delete/', views.WeddingDeleteView.as_view(), name='delete'),
        path('reviews/create/', views.ReviewCreateView.as_view(), name='review-create'),
    ])),
    path('reviews/<int:pk>/', include([
        path('edit/', views.ReviewEditView.as_view(), name='review-edit'),
        path('delete/', views.ReviewDeleteView.as_view(), name='review-delete'),
    ])),
    path('real-weddings/', include([
        path('', views.RealWeddingListView.as_view(), name='real-wedding-list'),
        path('create/', views.RealWeddingCreateView.as_view(), name='real-wedding-create'),
        path('<int:pk>/', include([
            path('', views.RealWeddingDetailView.as_view(), name='real-wedding-details'),
            path('edit/', views.RealWeddingEditView.as_view(), name='real-wedding-edit'),
            path('delete/', views.RealWeddingDeleteView.as_view(), name='real-wedding-delete'),
            path('gallery/add/', views.GalleryImageCreateView.as_view(), name='gallery-image-create'),
        ])),
    ])),
    path('gallery/<int:pk>/delete/', views.GalleryImageDeleteView.as_view(), name='gallery-image-delete'),
]