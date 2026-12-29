"""Lifetime value, acquisition cost and payback for a subscription product."""
def metrics(arpu,margin,churn,cac):
    ltv=arpu*margin/churn
    return {"ltv":ltv,"ltv_to_cac":ltv/cac,"payback_months":cac/(arpu*margin)}
