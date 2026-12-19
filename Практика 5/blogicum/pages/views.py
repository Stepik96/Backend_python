from django.shortcuts import render


def about(request):
    return render(request, 'pages/about.html')


def rules(request):
    return render(request, 'pages/rules.html')

def urfu(request):
    return render(request, 'pages/urfu.html')
