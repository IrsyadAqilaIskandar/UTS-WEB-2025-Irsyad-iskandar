from django.shortcuts import redirect
from django.contrib import messages

class LoginRequiredMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        open_paths = ['/login/', '/register/', '/admin/', '/static/']

        if (not request.user.is_authenticated and 
            not any(request.path.startswith(p) for p in open_paths)):
            messages.warning(request, "Anda blom login, Harap login terlebih dahulu.")
            return redirect('/login/')
        
        return self.get_response(request)
