"""Standing Ledger (``vef-ledger/0.1``): standing complexity stays on the books; only net
gain that holds itself is recognised. Accounting simulation only; no money movement.

The integer rules in ``core.py`` are machine-checked in ``proofs/StandingLedger.lean``.
"""

from .engine import simulate_ledger
from .measures import distinct_complexity, flow_diagnostics, replacement_periods_from_bound
from .schema import LEDGER_NOTICE, LedgerSpecError, normalize_ledger

__all__ = ["LEDGER_NOTICE", "LedgerSpecError", "distinct_complexity", "flow_diagnostics",
           "normalize_ledger", "replacement_periods_from_bound", "simulate_ledger"]
