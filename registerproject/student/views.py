from django.shortcuts import render

def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        roll = request.POST.get('roll')
        email = request.POST.get('email')
        course = request.POST.get('course')

        return render(request, 'details.html', {
            'name': name,
            'roll': roll,
            'email': email,
            'course': course
        })

    return render(request, 'register.html')

