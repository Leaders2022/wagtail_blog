from django.shortcuts import redirect


def home_view(request):
    context = {}
    return redirect('blog/')
    # return render(request, 'home.html', context)
