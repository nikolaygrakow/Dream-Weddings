from django import forms

from services.models import Service
from weddings.mixins import CategorizedServicesMixin
from weddings.models import Wedding, Review, RealWedding, GalleryImage


class WeddingBaseForm(forms.ModelForm):
    class Meta:
        model = Wedding
        fields = '__all__'
        help_texts = {
            'image_url': 'Paste an image URL or upload an image below.',
            'image': 'Upload an image or provide an image URL above.',
        }
        error_messages = {
            'name': {
                'required': 'Please enter a wedding name.',
            },
            'description': {
                'required': 'Please provide a wedding description.',
            },
        }

class WeddingImageValidationForm(WeddingBaseForm):
    def clean(self):
        cleaned_data = super().clean()
        image_url = cleaned_data.get('image_url')
        image = cleaned_data.get('image')

        if not image_url and not image:
            raise forms.ValidationError('Please provide an image URL or upload an image!')

        return cleaned_data

class WeddingServicesForm(CategorizedServicesMixin, WeddingImageValidationForm):

    services = forms.ModelMultipleChoiceField(
        queryset=Service.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

class WeddingCreateForm(WeddingServicesForm):
    pass

class WeddingEditForm(WeddingServicesForm):
    pass

class WeddingDeleteForm(WeddingBaseForm):
    class Meta(WeddingBaseForm.Meta):
        fields = None
        exclude = ['services', 'image_url', 'image']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.disabled = True


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.Select(
                choices=[(i, i) for i in range(1, 6)]
            ),
        }
        error_messages = {
            'comment': {
                'required': 'Please write your review.',
            },
            'rating': {
                'required': 'Please select a rating from 1 to 5 stars.',
            },
        }


class RealWeddingForm(CategorizedServicesMixin, forms.ModelForm):
    services = forms.ModelMultipleChoiceField(
        queryset=Service.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    class Meta:
        model = RealWedding
        fields = ['bride_name', 'groom_name', 'description', 'wedding_date', 'location', 'services']
        widgets = {
            'wedding_date': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'}),
        }


class RealWeddingDeleteForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.disabled = True

    class Meta:
        model = RealWedding
        fields = ['bride_name', 'groom_name', 'description', 'wedding_date', 'location']


class GalleryImageForm(forms.ModelForm):
    class Meta:
        model = GalleryImage
        fields = ['image']