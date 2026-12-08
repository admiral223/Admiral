"""Model names used by every call. Switch GENERATION to "6.1" if GPT-6.2 is not in the round's official pricing.json at
reveal time: the validator prices calls from that file, and a model missing there cannot be replayed."""
GENERATION = "6.2"

SOL = {"6.2": "gpt-6.2-sol", "6.1": "gpt-6.1-sol"}[GENERATION]
ASTRA = {"6.2": "gpt-6.2-astra", "6.1": "gpt-6-astra"}[GENERATION]
# GPT-6.1 Sol stays priced in every later table (the validator only lets a published table add models), so a plan
# may mix it with SOL. Same price as gpt-6.2-sol.
SOL_61 = "gpt-6.1-sol"
SOLS = tuple(dict.fromkeys((SOL, SOL_61)))
