from django import forms

COUNTRY_CHOICES = [
    ('US', 'United States'),
    ('DE', 'Germany'),
    ('CN', 'China'),
    ('IN', 'India'),
    # Add more as needed
]

WEIGHT_UNIT_CHOICES = [
    ('kg', 'Kilograms'),
    ('lbs', 'Pounds'),
]

INQUIRY_CHOICES = [
    ('general', 'General Inquiry'),
    ('quote', 'Get a Quote'),
]

class ContactForm(forms.Form):
    inquiry_type = forms.ChoiceField(
        choices=INQUIRY_CHOICES,
        widget=forms.RadioSelect,
        initial='general'
    )

    name = forms.CharField(max_length=255)
    email = forms.EmailField()
    content = forms.CharField(widget=forms.Textarea)

    # Quote-only fields
    dispatch_country = forms.ChoiceField(choices=COUNTRY_CHOICES, required=False)
    destination_country = forms.ChoiceField(choices=COUNTRY_CHOICES, required=False)
    cargo_description = forms.CharField(widget=forms.Textarea, required=False)
    cargo_weight = forms.FloatField(required=False)
    weight_unit = forms.ChoiceField(choices=WEIGHT_UNIT_CHOICES, required=False)
    cargo_size_l = forms.FloatField(label="Length (cm)", required=False)
    cargo_size_w = forms.FloatField(label="Width (cm)", required=False)
    cargo_size_h = forms.FloatField(label="Height (cm)", required=False)
    hazardous = forms.ChoiceField(choices=[('yes', 'Yes'), ('no', 'No')], widget=forms.RadioSelect, required=False)
    customs_clearance = forms.CharField(widget=forms.Textarea, required=False)
