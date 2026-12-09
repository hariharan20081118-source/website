from django.shortcuts import render

def rock(request):
    return render(request,'home.html')
