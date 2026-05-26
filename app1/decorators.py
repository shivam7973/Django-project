from django.shortcuts import redirect
from functools import wraps
from django.http import HttpResponse
def navbar_access_requried(view_func):
    @wraps(view_func)
    def wrapper(request,*args,**kwargs):
        if not request.session.get('navbar_access'):
            last_page=request.session.get('last_page','hm')
            return redirect(last_page)
        request.session.pop('navbar_access',None)
        return view_func(request,*args,**kwargs)
    return wrapper