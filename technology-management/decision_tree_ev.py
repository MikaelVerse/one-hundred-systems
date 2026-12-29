"""Expected value of a decision with uncertain outcomes."""
def value(node):
    if "payoff" in node: return node["payoff"]
    if "chance" in node:
        if abs(sum(p for p,_ in node["chance"])-1)>1e-9: raise ValueError("probabilities")
        return sum(p*value(n) for p,n in node["chance"])
    return max(value(n) for n in node["choose"].values())
