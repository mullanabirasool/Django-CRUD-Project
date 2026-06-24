from django.shortcuts import render,redirect
from crudApp.models import Student
from crudApp.addform import StudentForm
# Create your views here.
def retrive(request):
    student = Student.objects.all()
    return render(request,'crudApp/index.html',context={"stud_det":student})

#write
def create (request):
    form1 = StudentForm()
    if request.method=="POST":
        form1 = StudentForm(request.POST)
        if form1.is_valid():
            form1.save()
            return redirect('/crudApp/read/')
    return render(request,"crudApp/create.html",context={"f1":form1})        
#update
def update(request,id):
    student=Student.objects.get(id=id)
    if request.method=="POST":
        form11 = StudentForm(request.POST ,instance=student)
        if form11.is_valid():
            form11.save()
            return redirect('/crudApp/read/')
    return render(request, 'crudApp/update.html', context={'st':student})            
#delete
def delete(request,id):
    stud =Student.objects.get(id=id)
    stud.delete()
    return redirect('/crudApp/read/')
