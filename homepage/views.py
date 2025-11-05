import datetime

from django.core.mail import send_mail
from django.shortcuts import render, redirect
import random
from django.conf import settings


from django.utils import timezone
from .models import DailyPractice
import json


# #paytm Integrations================================================
# # from django.shortcuts import render, redirect
# # from django.conf import settings
# from django.views.decorators.csrf import csrf_exempt
# from .models import Payment
# from .utils import generate_checksum, verify_checksum
# import random, string





# Razorpay Interation
import razorpay
from .models import Donation
from django.views.decorators.csrf import csrf_exempt


# Create your views here.



from homepage.models import User, G_book, Admin, Admin_manage_event


# def home(request):
#     return render(request, 'home.html')
# def home(request):
#     return render(request, 'the_hindu_new_english_form_input.html')
def home(request):
    today = datetime.datetime.now()
    context = {
        "day_name": today.strftime("%A"),
        "today_date": today.strftime("%d %B %Y"),
        "all_data": DailyPractice.objects.all().order_by('-created_at')
    }
    return render(request, 'indexHome.html', context)

def aboutUs(request):
    return render(request, 'aboutUs.html')
def user_reg(request):
    return render(request, 'user_reg.html')
def reg_data(request):
    if request.method == 'POST':
        print("enter first if")
        username = request.POST.get('username')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        password = request.POST.get('password')
        gender = request.POST.get('gender')

        if User.objects.filter(email = email).exists():
            return render(request, 'user_reg.html', {'msg':'this email is already registered'} )


        if User.objects.filter(contact = contact).exists():
            return render(request, 'user_reg.html', {'msg':'this contact is already registered'} )


        User.objects.create(username = username, email = email, password = password,contact = contact, gender = gender)
        return render(request, 'user_login.html', {'msg': 'user registered successfully'})


def user_login(request):
    # if'username' in session:
    #     username = request.session.get('username')
    #     return render(request, 'userHome.html', {'username': username})
    # else:
        return render(request, 'user_login.html')



def user_logout(request):
    if'username' in request.session:
        del request.session['username']
        return render(request, 'user_login.html', {'username': 'You logout successfully'})
    else:
        del request.session['username']
        return render(request, 'user_login.html', {'username': 'You to login'})




def login_data(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            user = User.objects.get(username = username)
            if user.password == password:
                request.session['username']= user.username    #session
                return userHome(request)
            else:
                return render(request, 'user_login.html', {'msg': 'Your password doesn\'t match'})
        except Exception as e:
            return render(request, 'user_login.html', {'msg': 'Your username doesn\'t match'})

def userHome(request):
    if 'username' in request.session:
        username = request.session.get('username')
        return render(request, 'userHome.html', {'username': username})
    else:
        return render(request, 'user_login.html', {'msg': 'You need to login'})



def all_user_event(request):
    if 'username' in request.session:
        data = G_book.objects.all()
        param = {'data': data}
        return render(request, 'all_user_event.html', param)

    else:
        return render(request, 'user_login.html', {'msg': 'You need to login'})


def ground_book(request):
    if 'username' in request.session:
        param = {'date': datetime.date.today()}

        return render(request, 'ground_book.html', param)
    else:
        return render(request, 'user_login.html', {'msg': 'You need to login'})



def ground_book_data(request):
    if request.method == 'POST':
        date = request.POST.get('date')
        time = request.POST.get('time')

        try:
            G_book.objects.get(date = date, time = time)
            param = {'status': 'please select other date & time'}
            return render(request, 'ground_book.html', param)
        except Exception as e:
            user = User.objects.get(username = request.session.get('username'))
            book = G_book(name = user.username, uid =user.id, contact = user.contact , date = date, time = time)
            book.save()

            param = {'status': 'Booking ground successfully! '}
            return render(request, 'userHome.html', param)
    else:

        param = {'status': 'something went wrong'}
        return render(request, 'ground_book.html', param)


def forget_user_send_email(request):
    return render(request, 'forget_user_send_email.html')


def forget_user_send_email_data(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if User.objects.filter(email = email).exists():
            subject='Forget password send OTP'
            otp=random.randint(1000,9999)
            msg = "OTP: "
            msg += str(otp)
            email_from = settings.EMAIL_HOST_USER
            to = (email,)
            send_mail(subject, msg, email_from, to)
            param = {'otp': otp, 'email':email}
            return render(request, 'user_enter_otp.html', param)
        else:
            param ={'smg':'This email doesn\'t exist, enter valid email'}
            return render(request, 'forget_user_send_email.html', param)


def user_enter_otp_check(request):
    if request.method == 'POST':
        otp = request.POST.get('otp')
        email = request.POST.get('email')
        my_otp = request.POST.get('my_otp')
        if otp == my_otp:
            param = {'email': email}
            return render(request, 'user_update_password.html', param)
        else:
            return render(request, 'user_enter_otp.html', {'status': 'your otp didn\'t match!  re-enter valid otp'})
    else:
        return render(request, 'forget_user_send_email.html')




def user_update_pass_data(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        newPassword = request.POST.get('password')
        user = User.objects.get(email = email)
        user.password = newPassword
        user.save()
        param = {'status': 'password update successfully!'}
        return render(request, 'user_login.html', param)
    else:
        return render(request, 'user_enter_otp.html', {'status':'set a valid password'})
















def admin_login(request):
    # if 'aname' in session:
    #     aname = request.session.get('aname')
    #     return render(request, 'adminHome.html', {'username': aname})
    # else:
        return render(request, 'admin_login.html')




def admin_login_data(request):
    if request.method == 'POST':
        aname = request.POST.get('aname')
        apassword = request.POST.get('apassword')
        try:
            admin = Admin.objects.get(aname = aname)
            if admin.apassword == apassword:
                request.session['aname']= admin.aname    #session
                return adminHome(request)
            else:
                return render(request, 'admin_login.html', {'status': 'Your password doesn\'t match'})
        except Exception as e:
            return render(request, 'admin_login.html', {'status': 'Your admin name doesn\'t match'})


def adminHome(request):
    if 'aname' in request.session:
        aname = request.session.get('aname')
        return render(request, 'adminHome.html', {'username': aname})
    else:
        return render(request, 'admin_login.html', {'status': 'You need to login'})


def admin_all_ground_data(request):
    if 'aname' in request.session:
        data = G_book.objects.all()
        param = {'data': data}
        return render(request, 'admin_all_ground_data.html', param)

    else:
        return render(request, 'admin_login.html', {'status': 'You need to login'})


def admin_manage_event(request):
    if 'aname' in request.session:
        data = Admin_manage_event.objects.all()
        param = {'data': data}
        return render(request, 'admin_manage_event.html', param)

    else:
        return render(request, 'admin_login.html', {'status': 'You need to login'})



def admin_add_event(request):
    if 'aname' in request.session:
        param = {'date': datetime.date.today()}
        return render(request, 'admin_add_event.html', param)
    else:
        return render(request, 'admin_login.html', {'status': 'You need to login'})



def admin_add_event_data(request):
    if 'aname' in request.session:
        if request.method == 'POST':
            ename = request.POST.get('ename')
            edate = request.POST.get('edate')
            etime = request.POST.get('etime')
            eduration = request.POST.get('eduration')


            try:
                Admin_manage_event.objects.get(edate=edate, etime=etime)
                param = {'status': 'please select other date & time'}
                return render(request, 'admin_add_event.html', param)
            except Exception as e:

                adminAddEvent = Admin_manage_event(ename=ename, edate=edate, etime=etime, eduration=eduration)
                adminAddEvent.save()

                param = {'status': 'Event add successfully! '}
                return admin_manage_event(request)
        else:

            param = {'status': 'something went wrong'}
            return render(request, 'ground_book.html', param)


def admin_event_delete(request):
    if 'aname' in request.session:
        eid = request.GET.get('eid')
        Admin_manage_event.objects.filter(eid=eid).delete()
        param = {'status': 'Event deleted successfully! '}
        return admin_manage_event(request)
    else:

        param = {'status': 'something went wrong'}
        return render(request, 'ground_book.html', param)


def admin_event_edit(request):
    if 'aname' in request.session:
        eid = request.GET.get('eid')
        event = Admin_manage_event.objects.get(eid=eid)
        param = {'data': event}
        return render(request, 'admin_edit_event_form.html', param)
    else:
        return render(request, 'admin_login.html', {'status': 'You need to login'})



def admin_edit_event_data(request):
    if 'aname' in request.session:
        if request.method == 'POST':

            ename = request.POST.get('ename')
            edate = request.POST.get('edate')
            etime = request.POST.get('etime')
            eduration = request.POST.get('eduration')
            try:
                eid = request.POST.get('eid')
                event = Admin_manage_event.objects.get(eid=eid)
                event.ename = ename
                event.edate = edate
                event.etime = etime
                event.eduration = eduration
                event.save()
                return admin_manage_event(request)
            except Admin_manage_event.DoesNotExist:
                status = "Event not found. Please try again!"
                return render(request, 'admin_manage.html', {'status': 'enter valid data'})
                #return redirect('admin_manage_event',status=status)
        else:
            return render(request, 'admin_manage.html', {'status': 'enter valid data'})
            #return redirect('admin_manage_event', {'status':'enter valid data'})
    else:
        return render(request,'admin_login', {'status': 'You need to login'})
        #return redirect('admin_login', {'status': 'You need to login'})







def admin_logout(request):
    if 'aname' in request.session:
        del request.session['aname']
        return render(request, 'admin_login.html', {'status': 'You logout successfully'})
    else:
        del request.session['aname']
        return render(request, 'admin_login.html', {'status': 'You need to login'})





def add_english_articals(request):
    if 'aname' in request.session:
        return  render(request, 'add_english_articals.html')
    else:
        del request.session['aname']
        return render(request, 'admin_login.html', {'status': 'You need to login'})





def the_hindu_new_english_form_input_data(request):
    if 'aname' in request.session:
        if request.method == "POST":
            title = request.POST.get("title")
            english_line = request.POST.get("english_line")
            hindi_line = request.POST.get("hindi_line")
            word_meaning_raw = request.POST.get("word_meanings")

            # Convert string (from textarea) to Python list/dict
            try:
                word_meanings = json.loads(word_meaning_raw)
            except:
                word_meanings = []

            # Save to model
            DailyPractice.objects.create(
                title=title,
                english_line=english_line,
                hindi_line=hindi_line,
                word_meanings=word_meanings,
            )
            return home(request)  # reload page after saving

    else:
        del request.session['aname']
        return render(request, 'admin_login.html', {'status': 'You need to login'})

    # Get all data from DB
    all_data = DailyPractice.objects.all().order_by('-created_at')

    # Day & date
    today = timezone.now()
    day_name = today.strftime("%A")
    today_date = today.strftime("%d %B %Y")



    return render(request, "indexHome.html", {
        "day_name": day_name,
        "today_date": today_date,
        "all_data": all_data
    })







#paytm Integrations


#
# def donate(request):
#     return render(request, "donate_form.html")
#
# def payment(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         email = request.POST.get("email")
#         amount = request.POST.get("amount")
#
#         order_id = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
#         param_dict = {
#             'MID': settings.PAYTM_MID,
#             'ORDER_ID': order_id,
#             'TXN_AMOUNT': str(amount),
#             'CUST_ID': email,
#             'INDUSTRY_TYPE_ID': settings.PAYTM_INDUSTRY_TYPE_ID,
#             'WEBSITE': settings.PAYTM_WEBSITE,
#             'CHANNEL_ID': settings.PAYTM_CHANNEL_ID,
#             'CALLBACK_URL': settings.PAYTM_CALLBACK_URL,
#         }
#
#         checksum = generate_checksum(param_dict, settings.PAYTM_MERCHANT_KEY)
#
#         Payment.objects.create(
#             name=name, email=email, amount=amount,
#             order_id=order_id, checksum=checksum
#         )
#
#         param_dict['CHECKSUMHASH'] = checksum
#         return render(request, 'paytm_redirect.html', {'param_dict': param_dict})
#
#     return redirect('donate')
#
# @csrf_exempt
# def callback(request):
#     if request.method == 'POST':
#         received_data = dict(request.POST)
#         paytm_params = {k: v[0] for k, v in received_data.items()}
#         checksum = paytm_params.pop('CHECKSUMHASH', None)
#
#         verify = verify_checksum(paytm_params, settings.PAYTM_MERCHANT_KEY, checksum)
#         payment = Payment.objects.get(order_id=paytm_params['ORDERID'])
#
#         if verify and paytm_params.get('RESPCODE') == '01':
#             payment.is_paid = True
#             payment.save()
#             msg = "Payment Successful ✅"
#         else:
#             msg = "Payment Failed ❌"
#
#
#         return render(request, 'payment_status.html', {'response': paytm_params, 'msg': msg})








# Razorpay Integrations


def donateUs(request):
    return render(request, 'donate_form.html')



# Create Razorpay client
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

def donate_page(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        amount = int(request.POST.get("amount")) * 100  # Razorpay in paise

        # Create Razorpay Order
        order = client.order.create({
            "amount": amount,
            "currency": "INR",
            "payment_capture": "1"
        })

        # Save to DB
        donation = Donation.objects.create(
            name=name,
            email=email,
            amount=amount/100,
            razorpay_order_id=order["id"],
            status="Created"
        )

        context = {
            "order": order,
            "donation": donation,
            "razorpay_key_id": settings.RAZORPAY_KEY_ID
        }
        return render(request, "donate_checkout.html", context)

    return render(request, "donate_form.html")


@csrf_exempt
def payment_success(request):
    if request.method == "POST":
        data = request.POST
        razorpay_payment_id = data.get('razorpay_payment_id')
        razorpay_order_id = data.get('razorpay_order_id')
        razorpay_signature = data.get('razorpay_signature')

        donation = Donation.objects.get(razorpay_order_id=razorpay_order_id)
        donation.razorpay_payment_id = razorpay_payment_id
        donation.razorpay_signature = razorpay_signature
        donation.status = "Paid"
        donation.save()

        return render(request, "payment_success.html", {"donation": donation})

