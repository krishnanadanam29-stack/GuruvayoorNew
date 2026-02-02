from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import make_password
from .models import *
from django.utils import timezone
import re
from datetime import datetime
from django.utils.timezone import now
from .models import Booking
from .models import Feedback 
from .models import Thozhuka
from django.contrib.auth.decorators import login_required
from .forms import TaskForm
from .models import Task, Employee
from django.template.loader import render_to_string
from django.http import HttpResponse

# Create your views here.


def home(request):
    return render(request, 'home.html')


def devotee_register(request):
    if request.method == "POST":
        data = request.POST
        profile = request.FILES.get('image')
        name = data.get('fullName')
        email = data.get('email')
        phone = data.get('phone')
        password = data.get('password')
        confirm_password = data.get('confirmPassword')

        # Check if passwords match
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('devotee_register')

        # Custom password validation
        if len(password) < 12:
            messages.error(request, "Password must be at least 12 characters long.")
            return redirect('devotee_register')
        if not re.search(r'[A-Z]', password):
            messages.error(request, "Password must contain at least one uppercase letter.")
            return redirect('devotee_register')
        if not re.search(r'\d', password):
            messages.error(request, "Password must contain at least one number.")
            return redirect('devotee_register')

        # Check if email already exists
        if User.objects.filter(email=email).exists() or Employee.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('devotee_register')

        # Create user
        user = User.objects.create(
            profile=profile,
            fullname=name,
            email=email,
            phone=phone,
            password=make_password(password),
        )
        messages.success(request, "User registered successfully.")
        return redirect('login')

    return render(request, 'registration_devotee.html')


def employee_register(request):
    if request.method == "POST":
        data = request.POST
        profile = request.FILES.get('image')
        name = data.get('fullName')
        email = data.get('email')
        phone = data.get('phone')
        password = data.get('password')
        confirm_password = data.get('confirmPassword')

        # Password validation
        password_pattern = r'^(?=.*[A-Z])(?=.*[^a-zA-Z0-9]).{12,}$'
        if not re.match(password_pattern, password):
            messages.error(request, "Password must be at least 12 characters long, contain at least one uppercase letter and one special character.")
            return redirect('employee_register')

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('employee_register')

        # Check for existing email
        if Employee.objects.filter(email=email).exists() or User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('employee_register')

        # Save employee
        user = Employee.objects.create(
            profile=profile,
            fullname=name,
            email=email,
            phone=phone,
            status="pending",
            password=password,  # You might want to hash this
        )
        messages.success(request, "Employee registered successfully.")
        return redirect('login_view')  # Make sure this matches your URL name

    return render(request, 'registration_employee.html')
        

def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Try authenticating against the custom User model
        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful as a Devotee")
            return redirect('home')

        # If not found in User, check Employee
        try:
            employee = Employee.objects.get(email=email, password=password, status="approved")
            # Store employee info in session if needed
            request.session['employee_id'] = employee.id
            request.session['employee_name'] = employee.fullname
            messages.success(request, "Login successful as a Employee")
            return redirect('home')
        except Employee.DoesNotExist:
            messages.error(request, "Invalid credentials")

    return render(request, 'login.html')


def signout(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('home')


def employee_request(request):
    result = Employee.objects.filter(status="pending")
    return render(request, 'request.html', {'result': result})


def approve(request, id):
    result = get_object_or_404(Employee, id=id)
    result.status = "approved"
    result.save()
    messages.success(request, "Successfully Approved.")
    return redirect('employee_request')


def list_devotee(request):
    result = User.objects.all().exclude(is_superuser=True)
    return render(request, 'list_devotee.html', {'result': result})


def list_employee(request):
    result = Employee.objects.filter(status="approved")
    return render(request, 'list_employee.html', {'result': result})


def feedback(request):
    if request.method == "POST":
        feedback_text = request.POST.get('feedback')
        if feedback_text:
            Feedback.objects.create(user=request.user, feedback=feedback_text)

    feedbacks = Feedback.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'feedback.html', {'feedbacks': feedbacks})


def view_feedback(request):
    result = Feedback.objects.all()
    return render(request, 'view_feedback.html', {'result':result})


def reply_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id)

    if request.method == 'POST':
        reply_text = request.POST.get('reply')
        feedback.reply = reply_text
        feedback.save()
        return redirect('view_feedback')  # Update to your actual feedback list view name

    return render(request, 'reply_feedback.html', {'feedback': feedback})    


def vazhipaadu(request):
    result = Vazhipaadu.objects.all()
    return render(request, 'vazhipaadu.html', {'result': result})


def add_vazhipaadu(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get('price')

        result = Vazhipaadu.objects.create(name=name, price=price)
        result.save()
        return redirect('vazhipaadu')
    return render (request, 'add_vazhipaadu.html')


def star(request):
    result = Star.objects.all()
    return render(request, 'star.html', {'result': result})


def add_star(request):
    if request.method == "POST":
        name = request.POST.get('name')

        result = Star.objects.create(name=name)
        result.save()
        return redirect('star')
    return render (request, 'add_star.html')



def employee_profile(request):
    user = request.session.get('employee_id')
    profile = Employee.objects.get(id=user)
    return render(request, 'employee_profile.html', {'profile':profile})


def edit_employee_profile(request, id):
    profile = get_object_or_404(Employee, id=id)
    if request.method == "POST":
        name = request.POST.get('fullName')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        image = request.FILES.get('image')

        profile.fullname = name
        profile.email = email
        profile.phone = phone
        if image:
            profile.profile = image  # assign only if a new image is uploaded
        profile.save()
        return redirect('employee_profile')

    return render(request, 'edit_employee_profile.html', {'profile': profile})


def employee_dashboard(request):
    user = request.session.get('employee_id')
    employee = Employee.objects.get(id=user)
    try:
        tasks = Task.objects.filter(assigned_to=employee)
    except Employee.DoesNotExist:
        employee = None
        tasks = []

    return render(request, 'employee_dashboard.html', {
        'employee': employee,
        'tasks': tasks
    })   


def devotee_profile(request):
    user = request.user
    return render(request, 'devotee_profile.html', {'profile':user})


def edit_devotee_profile(request, id):
    profile = get_object_or_404(User, id=id)
    if request.method == "POST":
        name = request.POST.get('fullName')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        image = request.FILES.get('image')

        profile.fullname = name
        profile.email = email
        profile.phone = phone
        if image:
            profile.profile = image  
        profile.save()
        return redirect('devotee_profile')

    return render(request, 'edit_devotee_profile.html', {'profile': profile})

def book_vazhipaadu(request):
    vazhipaadus = Vazhipaadu.objects.all()
    stars = Star.objects.all()

    if request.method == "POST":
        vazhipaadu = request.POST.get('vazhipaadu')
        star = request.POST.get('star')
        date = request.POST.get('date')
        quantity = request.POST.get('quantity')

        # Basic quantity validation
        try:
            quantity = int(quantity)
            if quantity <= 0:
                raise ValueError
        except (ValueError, TypeError):
            messages.error(request, "Please enter a valid quantity.")
            return redirect('book_vazhipaadu')

        request.session['vazhipaadu_id'] = vazhipaadu
        request.session['star_id'] = star
        request.session['date'] = date
        request.session['quantity'] = quantity

        return redirect('payment_page')
        
    return render(request, 'book_vazhipaadu.html', {'vazhipaadus': vazhipaadus, 'stars': stars})



def is_valid_upi(upi_id):
    # Very basic UPI ID format validation: "username@bank"
    return bool(re.match(r'^[\w\.\-]+@[\w\.\-]+$', upi_id))


def payment_page(request):
    vazhipaadu_id = request.session.get('vazhipaadu_id')
    star_id = request.session.get('star_id')
    date = request.session.get('date')
    quantity = int(request.session.get('quantity', 1))

    vazhipaadu = Vazhipaadu.objects.get(id=vazhipaadu_id)
    star = Star.objects.get(id=star_id)

    total_price = vazhipaadu.price * quantity

    if request.method == "POST":
        payment_method = request.POST.get('payment_method')

        if payment_method == 'card':
            card_number = request.POST.get('card_number')
            card_holder = request.POST.get('card_holder')
            expiry = request.POST.get('expiry')
            cvv = request.POST.get('cvv')

            payment = CreditCardPayment.objects.create(
                user=request.user,
                card_holder_name=card_holder,
                card_number_last4=card_number[:4],
                cvv=cvv,
                status="Success"
            )

        elif payment_method == 'gpay':
            gpay_upi = request.POST.get('gpay_upi')

            if not gpay_upi or not is_valid_upi(gpay_upi):
                messages.error(request, "Invalid GPay UPI ID. Please enter a valid UPI like name@bank.")
                return redirect('payment_page')

            payment = CreditCardPayment.objects.create(
                user=request.user,
                card_holder_name=f"GPay UPI: {gpay_upi}",
                card_number_last4='GPAY',
                cvv='---',
                status="Success"
            )

        else:
            messages.error(request, "Invalid payment method selected.")
            return redirect('payment_page')

        # Create booking with quantity and total price
        booking = Booking.objects.create(
            user=request.user,
            Vazhipaadu=vazhipaadu,
            Star=star,
            date=date,
            quantity=quantity,
            total_price=total_price,
            payment=payment
        )

        messages.success(request, "Successfully Booked.")
        request.session['booking_id'] = booking.id
        return redirect('order_complete')

    context = {
        'vazhipaadu': vazhipaadu,
        'star': star,
        'date': date,
        'quantity': quantity,
        'total_price': total_price,
    }
    return render(request, 'payment.html', context)


def order_complete(request):
    booking_id = request.session.get('booking_id')
    
    if not booking_id:
        messages.error(request, "No booking found.")
        return redirect('home')

    booking = Booking.objects.get(id=booking_id)

    context = {
        'booking': booking
    }
    return render(request, 'order_complete.html', context)


def my_bookings(request):
    vazhipaadu_bookings = Booking.objects.filter(user=request.user).select_related('Vazhipaadu', 'Star')
    queue_bookings = Thozhuka.objects.filter(user=request.user)

    return render(request, 'my_bookings.html', {
        'bookings': vazhipaadu_bookings,
        'queue_bookings': queue_bookings
    })



# employees and admin see devotee vazhipaadu.
def view_vazhipaadu_bookings(request):
    bookings = Booking.objects.all()
    return render(request, 'vazhipaadu_bookings.html', {'bookings': bookings})


def book_thozhuka(request):
    TIME_SLOTS = [
        ("06:00 AM - 9:00 AM", "06:00 AM - 9:00 AM"),
        
        ("05:00 PM - 07:00 PM", "05:00 PM - 07:00 PM"),
    ]

    if request.method == "POST":
        date_str = request.POST.get('date')
        time_slot = request.POST.get('time_slot')

        try:
            date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('book_thozhuka')

        # Check limit for the day
        total_bookings = Thozhuka.objects.filter(date=date, time_slot=time_slot).count()
        if total_bookings >= 3:
            messages.error(request, "Booking Closed! All slots are full for the selected day.")
            return redirect('book_thozhuka')

        # Check limit for time slot
        slot_count = Thozhuka.objects.filter(date=date, user=request.user).count()
        if slot_count >= 2:
            messages.error(request, "Selected time slot is full. Please choose another.")
            return redirect('book_thozhuka')

        thozhuka = Thozhuka.objects.create(user=request.user, date=date, time_slot=time_slot)
        messages.success(request, "Successfully booked your slot.")
        request.session['thozhuka_id'] = thozhuka.id
        request.session.modified = True
        
        return redirect('order_complete2')

    context = {
        "time_slots": TIME_SLOTS
    }
    return render(request, "book_thozhuka.html", context)


def order_complete2(request):
    thozhuka_id = request.session.get('thozhuka_id')
    
    if not thozhuka_id:
        messages.error(request, "No booking found.")
        return redirect('home')

    booking = Thozhuka.objects.get(id=thozhuka_id)

    context = {
        'booking': booking
    }
    return render(request, 'order_complete2.html', context)

def view_thozhuka_bookings(request):
    booking = Thozhuka.objects.all()
    return render(request, 'thozhuka_bookings.html', {'bookings': booking})


def kalabham_charthal(request):
    result = Kalabham.objects.all()
    return render(request, 'kalabham.html', {"result": result})


def add_kalabham(request):
    if request.method == "POST":
        name = request.POST.get('name')
        image = request.FILES.get('image')

        result = Kalabham.objects.create(name=name, image=image)
        result.save()
        return redirect('kalabham_charthal')
    return render(request, "add_kalabham.html")


def view_kalabham(request):
    today = timezone.now().date()
    result = Kalabham.objects.filter(date=today)
    print(result)
    return render(request, 'view_kalabham.html', {"result": result})


@login_required
def assign_task(request):
    # Only staff users can access this view
    if not request.user.is_staff:
        return redirect('home')

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_tasks')
    else:
        form = TaskForm()

    return render(request, 'assign_task.html', {'form': form})

@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if not request.user.is_staff:
        return redirect('home')
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('view_tasks')
    else:
        form = TaskForm(instance=task)
    return render(request, 'edit_task.html', {'form': form})

def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    
    task.status = 'Completed'
    task.save()
    return redirect('employee_dashboard')

def view_tasks(request):
    if not request.user.is_staff:
        return redirect('home')
    tasks = Task.objects.all()
    return render(request, 'view_tasks.html', {'tasks': tasks})

def my_tasks(request):
    try:
        employee = request.user.employee
    except AttributeError:
        messages.error(request, "Only employees can access this page.")
        return redirect('home')  # Redirect non-employees

    if request.method == "POST":
        task_id = request.POST.get("task_id")
        try:
            task = Task.objects.get(id=task_id, assigned_to=employee)
            task.status = "Completed"
            task.save()
            messages.success(request, f"Task '{task.title}' marked as completed.")
        except Task.DoesNotExist:
            messages.error(request, "Task not found or not assigned to you.")

    tasks = Task.objects.filter(assigned_to=employee).order_by('due_date')
    return render(request, 'my_tasks.html', {'tasks': tasks})