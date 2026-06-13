from django.shortcuts import render
from .forms import StudentForm
from .models import studentdetails

def student_form(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()

    else:
        form = StudentForm()

    students = studentdetails.objects.all()

    return render(request, 'index.html', {
        'form': form,
        'students': students
    })

def student_view(request):
    students = studentdetails.objects.all()

    return render(request, 'view.html', {
        'students': students
    })