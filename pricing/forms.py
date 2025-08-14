
from django import forms
from .models import TechStack, TeamTemplate, Feature

class EstimateForm(forms.Form):
    project_type = forms.ChoiceField(choices=[('Mobile App','Mobile App'),('Website','Website'),('ERP','ERP'),('CRM','CRM'),('Custom','Custom')])
    platform = forms.CharField()
    techstack = forms.ModelChoiceField(queryset=TechStack.objects.all(), required=False)
    base_currency = forms.ChoiceField(choices=[('INR','INR'),('USD','USD'),('EUR','EUR')], initial='INR')
    complexity = forms.ChoiceField(choices=[('Simple','Simple'),('Moderate','Moderate'),('Complex','Complex'),('Enterprise','Enterprise')], initial='Moderate')
    team_template = forms.ModelChoiceField(queryset=TeamTemplate.objects.all())
    features = forms.ModelMultipleChoiceField(queryset=Feature.objects.all(), required=False, widget=forms.CheckboxSelectMultiple)
