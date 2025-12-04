from django.shortcuts import render, redirect
from django.conf import settings
from .forms import SearchForm, PassengerForm
from .models import Booking

try:
    from amadeus import Client, ResponseError
except Exception:
    Client = None

def _get_amadeus_client():
    if Client is None:
        return None
    if not settings.AMAD_CLIENT_ID or not settings.AMAD_CLIENT_SECRET:
        return None
    return Client(client_id=settings.AMAD_CLIENT_ID, client_secret=settings.AMAD_CLIENT_SECRET)

def search_flight(request):
    form = SearchForm(request.GET or None)
    return render(request, 'flights/search.html', {'form': form})

def flight_results(request):
    form = SearchForm(request.GET or None)
    offers = []
    error = None
    if form.is_valid():
        amadeus = _get_amadeus_client()
        origin = form.cleaned_data['departure_city']
        dest = form.cleaned_data['arrival_city']
        dep_date = form.cleaned_data['departure_date'].isoformat()
        params = {
            'originLocationCode': origin,
            'destinationLocationCode': dest,
            'departureDate': dep_date,
            'adults': 1,
        }
        if form.cleaned_data.get('return_date'):
            params['returnDate'] = form.cleaned_data['return_date'].isoformat()

        if amadeus is None:
            error = 'Amadeus client not configured - showing simulated results.'
            offers = [
                {'id':'SIM1', 'carrier':'SIM', 'price':'Rp.1.200.000', 'details':'Simulated flight 1'},
                {'id':'SIM2', 'carrier':'SIM', 'price':'Rp.1.450.000', 'details':'Simulated flight 2'},
            ]
        else:
            try:
                response = amadeus.shopping.flight_offers_search.get(**params)
                data = getattr(response, 'data', []) or []
                for item in data[:10]:
                    price = item.get('price', {}).get('total', '')
                    carrier = ''
                    try:
                        carrier = item.get('validatingAirlineCodes', [''])[0]
                    except Exception:
                        carrier = ''
                    offers.append({'id': item.get('id',''), 'carrier': carrier, 'price': price, 'details': item})
            except ResponseError as e:
                error = f'Amadeus API error: {str(e)}'
    return render(request, 'flights/results.html', {'form': form, 'offers': offers, 'error': error})

def flight_booking(request, offer_id):
    if request.method == 'POST':
        form = PassengerForm(request.POST)
        if form.is_valid():
            booking = Booking.objects.create(
                offer_id=offer_id,
                carrier='(unknown)',
                price='(unknown)',
                passenger_name=form.cleaned_data['passenger_name'],
                passport_number=form.cleaned_data['passport_number'],
            )
            return render(request, 'flights/booking.html', {'success': True, 'booking': booking})
    else:
        form = PassengerForm()
    return render(request, 'flights/booking.html', {'form': form, 'offer_id': offer_id})
