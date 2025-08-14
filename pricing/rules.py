
from .models import RoleRate, ExchangeRate, TeamTemplate
from typing import Dict, Any

COMPLEXITY_MULT = {
    'Simple': 1.0,
    'Moderate': 1.25,
    'Complex': 1.5,
    'Enterprise': 2.0,
}

TEMPLATE_ROLE_MAP = {
    'project_manager_pct': 'Project Manager',
    'techlead_pct': 'Tech Lead',
    'seniordev_pct': 'Senior Dev',
    'middev_pct': 'Mid Dev',
    'juniordev_pct': 'Junior Dev',
    'qa_pct': 'QA',
    'designer_pct': 'Designer',
    'devops_pct': 'DevOps',
}

def compute(prj_type: str, base_currency: str, complexity: str, template: TeamTemplate, total_feature_hours: float) -> Dict[str, Any]:
    cmult = COMPLEXITY_MULT.get(complexity, 1.25)
    total_hours = total_feature_hours * cmult
    # sum INR cost from role distributions
    rates = {r.role: r.inr_per_hr for r in RoleRate.objects.all()}
    cost_inr = 0.0
    for tpl_field, role in TEMPLATE_ROLE_MAP.items():
        pct = getattr(template, tpl_field, 0.0) or 0.0
        rate = rates.get(role, 500.0)
        cost_inr += total_hours * pct * rate
    # weeks
    team_fte = template.team_fte or 5
    weeks = total_hours / (team_fte * 40.0)
    # currency conversion
    conv = {e.currency: e.rate_to_inr for e in ExchangeRate.objects.all()}
    mult = conv.get(base_currency, 1.0)
    converted = cost_inr * mult
    return {
        'total_hours': round(total_hours, 1),
        'total_cost_inr': round(cost_inr, 0),
        'total_cost_converted': round(converted, 0),
        'est_weeks': round(weeks, 1),
        'cmult': cmult,
        'team_fte': team_fte,
    }
