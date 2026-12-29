"""Flag numbers in a generated answer that appear nowhere in its sources."""
import re
def nums(t): return {n.replace(",","") for n in re.findall(r"\d[\d,]*(?:\.\d+)?",t)}
def ungrounded(answer,sources):
    return sorted(nums(answer)-nums(" ".join(sources)))
