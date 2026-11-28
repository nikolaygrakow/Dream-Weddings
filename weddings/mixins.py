from services.models import Service
from services.choices import ServiceCategoryChoices


class CategorizedServicesMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.selected_services = [str(pk) for pk in self['services'].value() or []]
        self.grouped_services = {}

        for value, _ in ServiceCategoryChoices.choices:
            self.grouped_services[value] = Service.objects.filter(category=value)
