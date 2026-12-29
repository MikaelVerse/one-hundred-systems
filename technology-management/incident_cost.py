"""What an outage really cost: lost revenue, labour and contractual credits."""
def cost(minutes,revenue_per_hour,responders,rate,monthly_fee,sla=0.999):
    lost=minutes/60*revenue_per_hour; labour=minutes/60*responders*rate
    availability=1-minutes/43200
    credit=monthly_fee*(0.25 if availability<0.99 else 0.10 if availability<sla else 0)
    return round(lost+labour+credit,2)
