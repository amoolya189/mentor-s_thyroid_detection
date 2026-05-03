from django.http import HttpResponse

def home(request):
    return HttpResponse("Thyroid Detection Project Running ✅")