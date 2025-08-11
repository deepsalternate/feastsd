\
from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    """Render the home page."""
    return render(request, 'home.html')  # Ensure you have a home.html template in your templates directory
    # return HttpResponse("Welcome to the FeastSD Home Page!")  # Simple response for now