from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Guest
from .forms import GuestForm

# STATIC CONTENT
# Dictionary list storing the content for the "Our Story" page
story_sections = [
  {'image' : 'ourstory-cafe.jpg',
  'label' : 'How It All Began',
  'heading' : 'A Chance Encounter at our Local Café',
  'text_1' : 'It was early April 2020, a quiet Sunday morning at our favourite local café. One of us was reading, the other was sketching by the window — and a simple “Is this seat taken?” changed everything.',
  'text_2' : 'After that first coffee, we wandered to a nearby park — the same park where we would later get engaged. What began as small conversations turned into laughter, shared stories, and a connection we felt instantly and unexpectedly.',
  'alt' : 'Christian and Olivia having coffee together',
  },
  {'image' : 'ourstory-newyear.jpg',
  'label' : 'Growing Together',
  'heading' : 'A New Year, A New Chapter',
  'text_1' : 'We rang in the New Year together in Vancouver — surrounded by lights, fireworks, and the cold winter air that somehow felt warm with each other\'s presence.',
  'text_2' : 'It quickly became one of our favourite memories. That night, we also decided to take the next step together — to adopt a pet and bring a little more fun and joy into our everyday lives.',
  'alt' : 'Christian and Olivia celebrating New Year in Vancouver',
  },
  {'image' : 'ourstory-anniversary.jpg',
  'label' : 'Our Third Anniversary',
  'heading' : 'A Toast to Three Years!',
  'text_1' : 'To celebrate the anniversary of the day we met, we shared a quiet evening together — just us, a bottle of wine, and the sweetest memories from our first year.',
  'text_2' : 'Between the laughter, the long conversations, we realized how much our love had grown over the years.',
  'alt' : 'Christian and Olivia celebrating their anniversary together',
  },
  {'image' : 'ourstory-proposal.jpg',
  'label' : 'The Proposal',
  'heading' : 'Will You Spend Forever With Me?',
  'text_1' : 'We went back to the same park we visited after our very first meeting — the place where everything quietly began for us.',
  'text_2' : 'Beneath the trees and along the pathways that had quietly witnessed our beginning, Christian asked the biggest question. With my heart racing, and through happy tears and trembling hands, I said yes — and our forever began.',
  'alt' : 'Christian proposing to Olivia at the park',
  },
]

# Data for the Wedding Details Page
ceremony_details =  {
  'venue': 'Manitoba Club',
  'date': 'Saturday, November 29, 2025',
  'time': '3:00 PM',
  'location': 'Manitoba Club, 194 Broadway, Winnipeg, MB R3C 0R2',
}

reception_details = {
  'venue': 'Fort Garry Hotel - Grand Ballroom',
  'cocktail_time': '5:30 PM',
  'dinner_time': '6:30 PM',
  'location': 'Fort Garry Hotel, 222 Broadway, Winnipeg, MB R3C 0R3',
}

timeline = [
  {'time': '2:30 PM', 'event': 'Guests begin arriving at the Manitoba Club'},
  {'time': '3:00 PM', 'event': 'Ceremony begins'},
  {'time': '3:40 PM', 'event': 'Ceremony concludes & group photos'},
  {'time': '4:30 PM', 'event': 'Travel to reception venue'},
  {'time': '5:30 PM', 'event': 'Cocktail hour at Fort Garry Hotel'},
  {'time': '6:30 PM', 'event': 'Dinner & speeches'},
  {'time': '8:30 PM', 'event': 'First dance & open dance floor'},
  {'time': '11:30 PM', 'event': 'Farewell & send-off'},
]

# PAGE VIEW FUNCTIONS (STATIC PAGES)
# Create your views here.
def home(request):
  return render(request, 'wedding_event/home.html')

def ourstory(request):
  context = {'story_sections': story_sections}
  return render(request, 'wedding_event/ourstory.html', context)

def details(request):
  context = {'ceremony_details': ceremony_details, 'reception_details': reception_details, 'timeline' : timeline}
  return render(request, 'wedding_event/details.html', context )

def contact(request):
  return render(request, 'wedding_event/contact.html')

# CRUD VIEW FUNCTIONS
# For Guest & RSVP

# READ: Display list of all guest RSVPs, sorted by newest first
def guest_list(request):
  guests = Guest.objects.order_by("-created_at")

  # show username on the page
  context = {
    "guests" : guests,
    "username" : "Guest",
  }
  return render(request, "wedding_event/guest_list.html", context)

# CREATE: Handle new RSVP submission
# GET: displays a blank form while POST: validates and save the new guest
def guest_create(request):
  if request.method == "POST":

    # create a form instance and populate it with POST data
    form = GuestForm(request.POST)

    # check whether it is valid
    if form.is_valid():
      form.save()
      messages.success(request, "Thank you for your RSVP! 💌")
      # redirect to a guest list URL
      return redirect("guest_list")
  # if a GET, create a new blank form
  else:
    form = GuestForm()

  context = {
    "form" : form,
    "form_mode" : "create",
    "username" : "Guest",
  }
  return render(
    request, "wedding_event/guest_form.html", context)

# UPDATE: Edit an existing RSVP entry
# Loads guest by the primary key
# GET: prepopulated form while POST: validate and save changes
def guest_update(request,pk):
  guest = get_object_or_404(Guest, pk=pk)

  if request.method == "POST":
    form = GuestForm(request.POST, instance=guest)
    if form.is_valid():
      form.save()
      messages.success(request, "Guest updated successfully!")
      return redirect("guest_list")
  else:
    form = GuestForm(instance=guest)
  
  # Return the form for both GET and invalid POST
  context = {
    "form" : form,
    "form_mode" : "update",
    "guest" : guest,
    "username" : guest.first_name,
  }
  return render(
      request, "wedding_event/guest_form.html", context)

# DELETE: Confirm and delete an existing RSVP entry
# GET - show delete confirmation page while POST - delete and redirect back to the guest list
def guest_delete(request, pk):
  guest = get_object_or_404(Guest, pk=pk)

  if request.method == "POST":
    guest.delete()
    messages.success(request, "Guest has been deleted.")
    return redirect("guest_list")
  
  context = {
    "guest" : guest,
    "username" : guest.first_name,
  }
  
  return render(request, "wedding_event/guest_confirm_delete.html", context)