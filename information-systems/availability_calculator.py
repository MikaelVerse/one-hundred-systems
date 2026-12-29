"""Availability of series and redundant components, and the downtime it allows."""
from math import prod
def series(*a): return prod(a)
def parallel(*a): return 1-prod(1-x for x in a)
def downtime_minutes_per_year(a): return (1-a)*525600
