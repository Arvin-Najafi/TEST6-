from django.core.mail import send_mail
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.template.loader import render_to_string

@csrf_exempt
def contact_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))

            # ✅ Debug logging to see what we get from React
            print("Received Data:", data)

            # Extract all fields from React form
            name = data.get('name', '')
            email = data.get('email', '')
            inquiry_type = data.get('inquiry_type', 'general')
            content = data.get('content', '')
            dispatch_country = data.get('dispatch_country', '')
            destination_country = data.get('destination_country', '')
            cargo_description = data.get('cargo_description', '')
            cargo_weight = data.get('cargo_weight', '')
            weight_unit = data.get('weight_unit', 'kg')
            cargo_size_l = data.get('cargo_size_l', '')
            cargo_size_w = data.get('cargo_size_w', '')
            cargo_size_h = data.get('cargo_size_h', '')
            hazardous = data.get('hazardous', 'no')
            customs_clearance = data.get('customs_clearance', '')

            # ✅ Basic validation
            if not name or not email or not content:
                return JsonResponse({'success': False, 'message': 'Name, email, and message are required'}, status=400)

            # ✅ Email subject
            subject = f"New Inquiry: {'Quote Request' if inquiry_type == 'quote' else 'General Inquiry'}"

            # ✅ Render email HTML using template
            html_message = render_to_string('contact/emails/contactform.html', {
                'inquiry_type': inquiry_type,
                'name': name,
                'email': email,
                'content': content,
                'dispatch_country': dispatch_country,
                'destination_country': destination_country,
                'cargo_description': cargo_description,
                'cargo_weight': cargo_weight,
                'weight_unit': weight_unit,
                'cargo_size_l': cargo_size_l,
                'cargo_size_w': cargo_size_w,
                'cargo_size_h': cargo_size_h,
                'hazardous': hazardous,
                'customs_clearance': customs_clearance,
            })

            # ✅ Plain text fallback (for email clients without HTML support)
            message = f"""
            New {inquiry_type.capitalize()} Inquiry Received:

            Name: {name}
            Email: {email}
            Message: {content}

            --- Additional Details ---
            Dispatch Country: {dispatch_country}
            Destination Country: {destination_country}
            Cargo Description: {cargo_description}
            Cargo Weight: {cargo_weight} {weight_unit}
            Cargo Size (LxWxH): {cargo_size_l} x {cargo_size_w} x {cargo_size_h}
            Hazardous: {hazardous}
            Customs Clearance: {customs_clearance}
            """

            # ✅ Send email
            send_mail(
                subject,
                message,
                'noreply.adlerport@gmail.com',
                ['Najafi.arvo@gmail.com'],  # Change to your email
                html_message=html_message
            )

            return JsonResponse({'success': True, 'message': 'Your form was submitted successfully!'})

        except json.JSONDecodeError:
            return JsonResponse({'success': False, 'message': 'Invalid JSON'}, status=400)

    return JsonResponse({'success': False, 'message': 'Invalid request method'}, status=405)
