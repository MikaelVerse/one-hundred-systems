"""Is the project over budget or behind? Earned value in four numbers."""
def status(budget,planned,complete,actual):
    pv,ev=budget*planned,budget*complete
    cpi,spi=ev/actual,ev/pv
    return {"cpi":cpi,"spi":spi,"forecast":budget/cpi}
