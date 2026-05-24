from django.shortcuts import render

def add(request):
    result = None
    if request.method == "POST":
        n1 = int(request.POST.get('num1'))
        n2 = int(request.POST.get('num2'))
        result = n1 + n2
    return render(request, 'sum.html', {'result': result})
