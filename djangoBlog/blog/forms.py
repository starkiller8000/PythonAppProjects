from django import forms

class CommentForm(forms.Form):
    author = forms.CharField(
        max_length=60,
        widget=forms.TextInput( # tells Django to load this field as an HTML text input element in the templates
            attrs={"class": "form-control", "placeholder": "Your Name"}
        ),
    )
    body = forms.CharField(
        widget=forms.Textarea( #  the field is rendered as an HTML text area element
            attrs={"class": "form-control", "placeholder": "Leave a comment"}
        )
    )

