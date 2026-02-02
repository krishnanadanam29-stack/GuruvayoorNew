from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', views.home, name='home'),

    path('register/devotee/', views.devotee_register, name='devotee_register'),
    path('register/employee/', views.employee_register, name='employee_register'),
    path('login/', views.login_view, name='login'),
    path('login/', views.login_view, name='login_view'),
    path('logout/', views.signout, name='logout'),

    path('employee_request/', views.employee_request, name='employee_request'),
    path('approve/<int:id>/', views.approve, name='approve'),

    path('list_devotee/', views.list_devotee, name='list_devotee'),
    path('list_employee/', views.list_employee, name='list_employee'),

    path('feedback/', views.feedback, name='feedback'),
    path('view_feedback/', views.view_feedback, name='view_feedback'),
    path('feedback/reply/<int:feedback_id>/', views.reply_feedback, name='reply_feedback'),

    path('vazhipaadu/', views.vazhipaadu, name='vazhipaadu'),
    path('add_vazhipaadu/', views.add_vazhipaadu, name='add_vazhipaadu'),

    path('star/', views.star, name='star'),
    path('add_star/', views.add_star, name='add_star'),

    path('employee_profile/', views.employee_profile, name='employee_profile'),
    path('edit_employee_profile/<int:id>/', views.edit_employee_profile, name='edit_employee_profile'),

    path('devotee_profile/', views.devotee_profile, name='devotee_profile'),
    path('edit_devotee_profile/<int:id>/', views.edit_devotee_profile, name='edit_devotee_profile'),

    path('book_vazhipaadu/', views.book_vazhipaadu, name='book_vazhipaadu'),
    path('payment/', views.payment_page, name='payment_page'),
    path('my_bookings/', views.my_bookings, name='my_bookings'),
    path('view_vazhipaadu_bookings/', views.view_vazhipaadu_bookings, name='view_vazhipaadu_bookings'),
    path('order_complete/', views.order_complete, name='order_complete'),

    path('book_thozhuka/', views.book_thozhuka, name='book_thozhuka'),
    path('order_complete2/', views.order_complete2, name='order_complete2'),
    path('view_thozhuka_bookings/', views.view_thozhuka_bookings, name='view_thozhuka_bookings'),

    path('kalabham_charthal/', views.kalabham_charthal, name='kalabham_charthal'),
    path('add_kalabham/', views.add_kalabham, name='add_kalabham'),
    path('view_kalabham/', views.view_kalabham, name='view_kalabham'),

    path('tasks/assign/', views.assign_task, name='assign_task'),
    path('tasks/edit/<int:task_id>/', views.edit_task, name='edit_task'),
    path('tasks/complete/<int:task_id>/', views.complete_task, name='complete_task'),
    path('tasks/', views.view_tasks, name='view_tasks'),
    path('my_tasks/', views.my_tasks, name='my_tasks'),

    path('employee/dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('complete-task/<int:task_id>/', views.complete_task, name='complete_task'),





]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)