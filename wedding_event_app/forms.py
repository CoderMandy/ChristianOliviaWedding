from django import forms
from .models import Guest

# Form for creating and updating Guest RSVP Entries
class GuestForm(forms.ModelForm):
  class Meta:
    model = Guest
    fields = ["first_name", "last_name", "email", "is_attending", "number_of_guests"]

    # Use custom widgets for styling and Bootstrap classes
    widgets = {
      "first_name" : forms.TextInput(attrs={"class": "form-control weddingInput",
      "placeholder" : "Enter your first name"}),

      "last_name" : forms.TextInput(attrs={
        "class" : "form-control weddingInput",
        "placeholder" : "Enter your last name"
      }),

      "email" : forms.EmailInput(attrs={
        "class" : "form-control weddingInput",
        "placeholder" : "you@example.com"
      }),

      "is_attending" : forms.CheckboxInput(attrs={
        "class" : "form-check-input weddingCheckbox"
      }),

      "number_of_guests": forms.NumberInput(attrs={
        "class" : "form-control weddingInput",
        "min": 0,
        }),
    }

  # Custom Form Validation
  def clean(self):
    # start with Django default cleaning
    cleaned_data = super().clean()

    # Get values the user submitted
    is_attending = cleaned_data.get("is_attending")
    number_of_guests = cleaned_data.get("number_of_guests")

    # If the guest is attending, they must include at least 1 guest
    if is_attending:
      # number_of_guests must be at least 1
      if number_of_guests is None or number_of_guests <1:
        self.add_error(
          "number_of_guests",
          "If you are attending, please include yourself. Minimum 1 guest required."
        )

    # If the guest is not attending, set the number_of_guests is 0
    else:
      # Make sure the number_of_guests is 0
      cleaned_data["number_of_guests"] = 0
    
    return cleaned_data