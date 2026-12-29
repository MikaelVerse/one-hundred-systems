"""Total cost of ownership over several years, with growth and exit cost."""
def tco(option,years):
    run=sum(option["annual"]*(1+option.get("growth",0))**y for y in range(years))
    return option["upfront"]+run+option.get("exit",0)
def cheapest(options,years): return min(options,key=lambda k:tco(options[k],years))
