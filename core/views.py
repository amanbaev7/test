from django.shortcuts import render
from .models import SiteInfo

def index(request):
    site_info = SiteInfo.objects.last()  
    return render(request, 'index.html', {'site_info': site_info})
