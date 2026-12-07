from django import forms

class CartQuantityForm(forms.Form):
    quantity = forms.IntegerField(
        min_value=1, label='Количество'
    )
