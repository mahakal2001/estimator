
from django.shortcuts import render
from django.http import JsonResponse, HttpResponseBadRequest
from .models import Feature, TechStack, TeamTemplate, Estimate
from .forms import EstimateForm
from .rules import compute

def home(request):
    return render(request, 'home.html', {})

def estimate_view(request):
    if request.method == 'POST':
        form = EstimateForm(request.POST)
        if form.is_valid():
            features = form.cleaned_data['features']
            total_feature_hours = 0.0
            for f in features:
                total_feature_hours += (f.fe_hours + f.be_hours + f.infra_hours) * (f.default_complexity or 1.0)
            template = form.cleaned_data['team_template']
            res = compute(
                form.cleaned_data['project_type'],
                form.cleaned_data['base_currency'],
                form.cleaned_data['complexity'],
                template,
                total_feature_hours
            )
            context = {**res, **form.cleaned_data}
            return render(request, 'estimate_result.html', context)
    else:
        form = EstimateForm()
    return render(request, 'estimate_form.html', {'form': form})

def api_estimate(request):
    if request.method != 'POST':
        return HttpResponseBadRequest('POST only')
    try:
        import json
        payload = json.loads(request.body.decode('utf-8'))
        features_ids = payload.get('feature_ids', [])
        features = Feature.objects.filter(id__in=features_ids)
        total_feature_hours = 0.0
        for f in features:
            total_feature_hours += (f.fe_hours + f.be_hours + f.infra_hours) * (f.default_complexity or 1.0)
        template = TeamTemplate.objects.get(name=payload.get('team_template','Medium'))
        res = compute(
            payload.get('project_type','Custom'),
            payload.get('base_currency','INR'),
            payload.get('complexity','Moderate'),
            template,
            total_feature_hours
        )
        return JsonResponse(res)
    except Exception as e:
        return HttpResponseBadRequest(str(e))
