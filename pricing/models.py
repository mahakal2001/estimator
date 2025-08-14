
from django.db import models

class TechStack(models.Model):
    CATEGORY_CHOICES = [
        ('Mobile', 'Mobile'),
        ('Web', 'Web'),
        ('ERP', 'ERP'),
        ('CRM', 'CRM'),
        ('Custom', 'Custom'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    name = models.CharField(max_length=60)

    def __str__(self):
        return f"{self.category} - {self.name}"

class Feature(models.Model):
    name = models.CharField(max_length=100, unique=True)
    fe_hours = models.FloatField(default=0)
    be_hours = models.FloatField(default=0)
    infra_hours = models.FloatField(default=0)
    default_complexity = models.FloatField(default=1.0)  # 0.8-1.5

    def __str__(self):
        return self.name

class Module(models.Model):
    name = models.CharField(max_length=100, unique=True)
    features = models.ManyToManyField(Feature, blank=True)

    def __str__(self):
        return self.name

class RoleRate(models.Model):
    role = models.CharField(max_length=50, unique=True)
    inr_per_hr = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.role} @ {self.inr_per_hr} INR/hr"

class TeamTemplate(models.Model):
    name = models.CharField(max_length=50, unique=True)
    team_fte = models.IntegerField(default=5)
    project_manager_pct = models.FloatField(default=0.1)
    techlead_pct = models.FloatField(default=0.1)
    seniordev_pct = models.FloatField(default=0.2)
    middev_pct = models.FloatField(default=0.25)
    juniordev_pct = models.FloatField(default=0.15)
    qa_pct = models.FloatField(default=0.1)
    designer_pct = models.FloatField(default=0.05)
    devops_pct = models.FloatField(default=0.05)

    def __str__(self):
        return self.name

class ExchangeRate(models.Model):
    currency = models.CharField(max_length=10, unique=True)  # INR, USD, EUR
    rate_to_inr = models.FloatField(default=1.0)  # multiply INR by this to get currency

    def __str__(self):
        return f"1 INR = {self.rate_to_inr} {self.currency}"

class Estimate(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    project_type = models.CharField(max_length=50, default='Custom')
    platform = models.CharField(max_length=60, default='Web')
    techstack = models.ForeignKey(TechStack, on_delete=models.SET_NULL, null=True, blank=True)
    base_currency = models.CharField(max_length=10, default='INR')
    complexity = models.CharField(max_length=20, default='Moderate')
    team_template = models.ForeignKey(TeamTemplate, on_delete=models.SET_NULL, null=True, blank=True)
    selected_features = models.ManyToManyField(Feature, blank=True)
    total_hours = models.FloatField(default=0)
    total_cost_inr = models.FloatField(default=0)
    total_cost_converted = models.FloatField(default=0)
    est_weeks = models.FloatField(default=0)

    def __str__(self):
        return f"Estimate {self.id} ({self.project_type})"
