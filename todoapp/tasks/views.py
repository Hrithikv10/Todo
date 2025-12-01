from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import View
from .forms import  *

class Home(View):
    def get(self,request):
        form_instance=Taskform()
        t=Task.objects.all()
        context={'form':form_instance,'tasks':t}
        return render(request,'home.html',context)

    def post(self,request):
        form_instance=Taskform(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            messages.success(request, 'Task submitted successfully')
            return redirect('home')
        else:
            messages.error(request, 'Error While Submission!')
        t=Task.objects.all()
        return render(request, 'home.html',{'form':form_instance,'tasks':t})

class Edit(View):
    def get(self,request,i):
        task=Task.objects.get(id=i)
        t=Task.objects.exclude(id=i)
        form_instance=Editform(instance=task)
        context={'form':form_instance,'tasks':t}
        return render(request,'home.html',context)
    def post(self,request,i):
        t=Task.objects.get(id=i)
        form_instance=Editform  (request.POST,instance=t)
        if form_instance.is_valid():
            form_instance.save()
            messages.success(request, 'Task updated successfully')
            return redirect('home')
        else:
            messages.error(request, 'Error while updating!')
            t = Task.objects.exclude(id=i)
            return render(request, 'home.html', {'form': form_instance, 'tasks': t})


class Delete(View):
    def get(self,request,i):
        t=Task.objects.get(id=i)
        t.delete()
        messages.success(request, 'Task delete successfully')
        return redirect('home')

