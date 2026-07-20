from django.shortcuts import render, redirect
from django.db.models import Q
from .models import thought
from .forms import ThoughtForm

# Create your views here.

def index(request):
    return render(request, 'index.html')

# def thought_list(request):
#     thoughts = thought.objects.all().order_by('-created_at')
#     return render(request, 'thought_list.html', {'thoughts': thoughts})

def thought_list(request):
    query = request.GET.get('q', '').strip()

    thoughts = thought.objects.all().order_by('-created_at')

    if query:
        thoughts = thoughts.filter(
            Q(text__icontains=query) |
            Q(user__username__icontains=query)
        )

    context = {
        'thoughts': thoughts,
        'query': query,
    }

    return render(request, 'thought_list.html', context)

def thought_add(request):
    if request.method == 'POST':
        form = ThoughtForm(request.POST, request.FILES)
        if form.is_valid():
            Thought = form.save(commit=False)
            Thought.user = request.user
            Thought.save()
            return redirect('thought_list')
    else:
        form = ThoughtForm()
    return render(request, 'thought_add.html', {'form':form})