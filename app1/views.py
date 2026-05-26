from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout 
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from .decorators import navbar_access_requried
from .models import Register2, Contact
# --- Simple Page Views --- #
@login_required(login_url='login')
def home_base(request):
    return render(request, 'base.html')

@login_required(login_url='login')
def home(request):
    request.session['last_page']='hm'
    return render(request, 'home.html')

@login_required(login_url='login')
@navbar_access_requried
def about(request):
    request.session['last_page']='Ab'
    return render(request, 'about.html')

@login_required(login_url='login')
@navbar_access_requried
def department(request):
    request.session['last_page']='dp'
    return render(request, 'department.html')

@login_required(login_url='login')
@navbar_access_requried
def doctor(request):
    request.session['last_page']='do'
    return render(request, 'doctor.html')

@login_required(login_url='login')
@navbar_access_requried
def service(request):
    request.session['last_page']='ser'
    return render(request, 'service.html')

# --- Authentication Logic --- #
def is_not_authenticated(user):
    return not user.is_authenticated

@user_passes_test(is_not_authenticated, login_url='hm', redirect_field_name=None)
def create(request):
    if request.method == 'POST':
        fn  = request.POST.get('fn')
        ln  = request.POST.get('ln')
        g   = request.POST.get('g')
        dob = request.POST.get('dob')
        em  = request.POST.get('em')
        ps  = request.POST.get('ps')
        cps = request.POST.get('cps')

        if ps != cps:
            return render(request, 'register.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=fn).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        if User.objects.filter(email=em).exists():
            return render(request, 'register.html', {'error': 'Email already exists'})

        user = User.objects.create_user(
            username=fn,
            email=em,
            password=ps,   
        )
        user.save()

        Register2.objects.create(
            user=user,
            gender=g,
            date_of_birth=dob,
            email=em,
        )
        return redirect('login')

    return render(request, 'register.html')



@user_passes_test(is_not_authenticated, login_url='hm', redirect_field_name=None)
def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('hm')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    request.session.flush()
    return redirect('login')


# --- Data & Interaction Views --- #
@staff_member_required
def Display(request):
    data = Register2.objects.all()
    return render(request, 'display.html', {'k': data})


@login_required(login_url='login')
@navbar_access_requried
def contact(request):
    if request.method == "POST":
        Contact.objects.create(
            user=request.user,
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message'),
        )
        messages.success(request, "Message Sent successfully")
        return redirect('contact') # Avoid form resubmission on refresh
    return render(request, 'contact.html')


@staff_member_required
def admin_dashboard(request):
    data = Contact.objects.all()
    new_msgs = Contact.objects.filter(is_seen=False).count()
    
    if new_msgs > 0:
        messages.info(request, f"{new_msgs} new User Message Received")
    
    Contact.objects.filter(is_seen=False).update(is_seen=True)
    return render(request, 'admin_dashboard.html', {'data': data})


@login_required(login_url='login')
def reply(request, id):
    msg = Contact.objects.get(id=id)

    if request.method == "POST":
        msg.reply = request.POST.get('reply')
        msg.save()
        messages.success(request, "Reply Sent successfully")
        return redirect('admin_dashboard')

    return render(request, 'reply.html', {'msg': msg})


@login_required(login_url='login')
@navbar_access_requried
def myreply(request):
    # request.session.get['last_page']= 'myreply'
    data = Contact.objects.filter(user=request.user)
    return render(request, 'myreply.html', {'data': data})

def set_nav(request,page):
    request.session['navbar_access']=True
    if page=='Ab':
        return redirect('Ab')
    elif page=='dp':
        return redirect('dp')
    elif page=='do':
        return redirect('do')
    elif page=='ser':
        return redirect('ser')
    elif page=='myreply':
        return redirect('myreply')
    elif page == 'cn':
        return redirect('cn')
    
    return redirect('hm')