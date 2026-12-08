from .models import SOL
from .pipeline import Draft, StagePlan, Step
from .viewpoint import Tilt

DETAILS = (' Before anything else, compare the reference photo with the current model for small visible details that the model '
           'leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose '
           'and colours as they are.')

# One draft, then rewrite and patch steps, each judged by the gate. The rest of the plan is fitted to the money left
# before every step.
_T3 = StagePlan(
    drafts=(Draft(start='plain', model=SOL, effort='high'),),
    steps=(
        Step(rewrites=((SOL, 'xhigh'),), focus=('materials', 'shape'), fallback=(SOL, 'high'), info=('gate',)),
        Step(rewrites=((SOL, 'xhigh'),), focus=('materials', 'shape'), fallback=(SOL, 'high'), info=('gate',)),
        Step(rewrites=((SOL, 'max'),), fallback=(SOL, 'xhigh'), info=('gate',)),
        Step(rewrites=((SOL, 'max'),), fallback=(SOL, 'xhigh'), info=('gate',)),
        Step(rewrites=((SOL, 'max'),), fallback=(SOL, 'xhigh'), info=('gate',)),
        Step(rewrites=((SOL, 'max'),), fallback=(SOL, 'xhigh'), info=('gate',), nudge=DETAILS),
        Step(rewrites=((SOL, 'max'),), fallback=(SOL, 'xhigh'), info=('gate',), nudge=DETAILS),
        Step(rewrites=((SOL, 'xhigh'),), fallback=(SOL, 'high'), patch=True, info=('gate',), nudge=DETAILS),
        Step(rewrites=((SOL, 'xhigh'),), fallback=(SOL, 'high'), patch=True, info=('gate',), nudge=DETAILS),
        Step(rewrites=((SOL, 'xhigh'),), fallback=(SOL, 'high'), patch=True, info=('gate',), gate_views=1, nudge=DETAILS,
             optional=True),
        Step(rewrites=((SOL, 'xhigh'),), fallback=(SOL, 'high'), patch=True, info=('gate',), gate_views=1, nudge=DETAILS,
             optional=True),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
    tilt=Tilt(),
)

PLANS = {"t3": _T3}
ACTIVE = "t3"
ACTIVE_PLAN = PLANS[ACTIVE]
