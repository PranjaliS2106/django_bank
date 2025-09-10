from django import forms

class inputform(forms.Form):
    p=forms.IntegerField(min_value=1000,max_value=100000, label="Enter Principle")
    t=forms