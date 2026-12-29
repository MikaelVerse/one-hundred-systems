"""Detect one person holding two roles that must be separated."""
def conflicts(user_roles,toxic):
    return sorted((u,a,b) for u,r in user_roles.items() for a,b in toxic if a in r and b in r)
