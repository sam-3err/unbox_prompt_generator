from django.shortcuts import render,redirect
from .models import user,Prompt,userprompt
import random
from datetime import date
from django.http import HttpResponse

# Create your views here.
def register (request):
    if request.method=="POST":
        name=request.POST['name']
        email=request.POST['email']
        user_obj, created=user.objects.get_or_create(email=email,defaults={'name':name})
        return redirect(f'/unbox/{user_obj.id}')
    return render (request,"register.html")


def unbox(request,user_id):
    user_obj=user.objects.get(id=user_id)
    today=date.today()
    start_at=user_obj.register_at
    week = min(3, ((today - start_at).days // 7) + 1)
    prompt_entry=userprompt.objects.filter(user=user_obj,week_number=week).first()

    if prompt_entry:
        prompt_text=prompt_entry.prompt.text
        used=True
    else:
        used=False
        prompt_text=None
    return render(request, 'unbox.html', { 
        'user':user_obj,
        'used':used,
        'prompt':prompt_text,
        'week':week
    })

def generate_prompt(request,user_id):
    user_obj=user.objects.get(id=user_id)
    today=date.today()
    start_at=user_obj.register_at
    week = min(3, ((today - start_at).days // 7) + 1)
    if userprompt.objects.filter(user=user_obj,week_number=week).exists():
       prompt=userprompt.objects.get(user=user_obj,week_number=week).prompt.text
       return HttpResponse(prompt)
    used_prompt=userprompt.objects.filter(user=user_obj).values_list('prompt_id',flat=True)
    available=Prompt.objects.exclude(id__in=used_prompt)
    if not available.exists():
        return HttpResponse("No available prompts.")

    prompt=random.choice(list(available))
    userprompt.objects.create(user=user_obj ,prompt=prompt, week_number=week)

    return HttpResponse(prompt.text)