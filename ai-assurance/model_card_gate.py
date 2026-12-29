"""Block a model release when its model card is missing required evidence."""
REQUIRED=("intended_use","out_of_scope","training_data","evaluation","limitations","owner")
def gate(card,min_accuracy=0.9):
    problems=[f"missing {k}" for k in REQUIRED if not card.get(k)]
    acc=(card.get("evaluation") or {}).get("accuracy")
    if card.get("evaluation") and (acc is None or acc<min_accuracy):
        problems.append("accuracy below threshold")
    return problems
