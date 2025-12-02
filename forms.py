from django import forms

from .models import Booking,Register


class DateInput(forms.DateInput):
    input_type='date'

class BookingForm(forms.ModelForm):
    class Meta:
        model=Booking
        fields='__all__'

        widgets={
            'booking_date' :DateInput
        }

        labels={
            'p_name':"Patient Name",
            'p_phone':"Patient Phone",
            'p_email':"patient Email",
            'doc_name':"Doctor Name",
            'booking_date':"Booking Date"
        }

class RegisterForm(forms.ModelForm):
    class Meta:
        model = Register   
        fields = '__all__'
    labels={
        'name':'NAME',
        'phone':'PHONE',
        'email':"EMAIL"
    }