from django.http import HttpResponse


def home(request):
    """Placeholder view for the subjects app."""
    return HttpResponse("Subjects app")
