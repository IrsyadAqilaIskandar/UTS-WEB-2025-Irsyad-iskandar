from django import forms

class SearchForm(forms.Form):
    TRIP_CHOICES = [('oneway','One Way'), ('round','Round Trip')]
    trip_type = forms.ChoiceField(choices=TRIP_CHOICES, widget=forms.RadioSelect, initial='oneway')
    departure_city = forms.CharField(label='Departure City (IATA)', max_length=10)
    arrival_city = forms.CharField(label='Arrival City (IATA)', max_length=10)
    departure_date = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    return_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type':'date'}))

class PassengerForm(forms.Form):
    passenger_name = forms.CharField(label='Name', max_length=200)
    passport_number = forms.CharField(label='Passport Number', max_length=50)
