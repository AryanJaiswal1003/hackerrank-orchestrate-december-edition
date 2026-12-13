"""Exact exhaustive oracle for small, explicitly gridded synthetic portfolios.

This module is a verification oracle, not a production planner. Every continuous
choice must declare a monetary grid through ``max_steps`` and per-step member
spend. Booking choices are binary bundles. All arithmetic uses Fraction.
"""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import prod
from operator import ge, gt, le, lt

OPERATORS = {"<=": le, "<": lt, ">=": ge, ">": gt}
OBJECTIVES = {"max_outcomes", "min_cpa", "max_net"}


def exact(value):
    """Convert JSON integers/decimals or rational strings without float math."""
    if isinstance(value, bool):
        raise ValueError("Boolean is not a number")
    return Fraction(str(value))


def passes(value, operator, limit):
    try:
        return OPERATORS[operator](exact(value), exact(limit))
    except KeyError as exc:
        raise ValueError(f"Unsupported comparison operator: {operator}") from exc


def active_term(terms, cutoff):
    """Return the unique latest signed and applicable financial term."""
    visible = [term for term in terms
               if term.get("signed") is True
               and term["published"] <= cutoff
               and term["effective"] <= cutoff
               and (not term.get("expires") or cutoff < term["expires"])]
    if not visible:
        return None
    latest = max((term["effective"], term["published"]) for term in visible)
    winners = [term for term in visible if (term["effective"], term["published"]) == latest]
    return winners[0] if len(winners) == 1 else None


def unit_net(term):
    """Return net contribution per outcome, subtracting only excluded incentives."""
    contribution = exact(term["unit_contribution"])
    basis = term["basis"]
    if basis == "net_of_incentive":
        return contribution
    if basis == "before_incentive":
        return contribution - exact(term.get("incentive", 0))
    raise ValueError("Unverified incentive basis")


@dataclass(frozen=True)
class Result:
    quantities: tuple[int, ...]
    spend: Fraction
    unallocated: Fraction
    outcomes: Fraction
    net: Fraction | None
    placements: dict

    @property
    def cpa(self):
        return self.spend / self.outcomes if self.outcomes else None

    def as_dict(self, option_ids):
        return {"quantities": dict(zip(option_ids, self.quantities)),
                "spend": self.spend, "unallocated": self.unallocated,
                "outcomes": self.outcomes, "cpa": self.cpa, "net": self.net,
                "placements": self.placements}


def _member_spend(member):
    return exact(member.get("spend_per_step", member.get("spend")))


def _domains(problem, max_states):
    if problem.get("objective") not in OBJECTIVES:
        raise ValueError("Unknown objective")
    options = problem.get("options", [])
    if len({option["id"] for option in options}) != len(options):
        raise ValueError("Repeated option ID")
    budget = exact(problem["budget"])
    if budget < 0:
        raise ValueError("Negative budget")
    bounds = []
    for option in options:
        kind = option.get("kind")
        members = option.get("members") or []
        if kind not in {"rollout", "booking"} or not members:
            raise ValueError("Unknown or empty option")
        step_cost = sum((_member_spend(member) for member in members), Fraction(0))
        if step_cost <= 0 or any(_member_spend(member) <= 0 for member in members):
            raise ValueError("Option spend must be positive")
        if any(exact(member["outcomes_per_step"] if "outcomes_per_step" in member
                     else member["outcomes"]) < 0 for member in members):
            raise ValueError("Outcomes cannot be negative")
        if kind == "booking":
            if any((exact(member.get("outcomes_per_step", member.get("outcomes"))).denominator != 1)
                   for member in members):
                raise ValueError("Booking outcome counts must be integers")
            bounds.append(1)
        else:
            steps = option.get("max_steps")
            if not isinstance(steps, int) or steps < 0:
                raise ValueError("Rollout requires nonnegative integer max_steps")
            bounds.append(min(steps, int(budget // step_cost)))
    if prod(bound + 1 for bound in bounds) > max_states:
        raise ValueError("Enumeration exceeds max_states")
    return [range(bound + 1) for bound in bounds]


def feasible_results(problem, *, max_states=200_000):
    """Yield every feasible plan, including abstention and shared constraints."""
    options = problem.get("options", [])
    budget = exact(problem["budget"])
    groups = problem.get("exclusive_groups", [])
    known_option_ids = {option["id"] for option in options}
    if any(not set(group) <= known_option_ids for group in groups):
        raise ValueError("Exclusivity group refers to unknown option")

    for quantities in product(*_domains(problem, max_states)):
        if any(sum(quantities[[o["id"] for o in options].index(option_id)]
                   for option_id in group) > 1 for group in groups):
            continue
        resources, market_spend, scope_spend = Counter(), Counter(), Counter()
        placements, protected = Counter(), {}
        unknown_protected = set()
        outcomes = Fraction(0)
        net = Fraction(0)
        net_known = True
        eligible = True

        for option, quantity in zip(options, quantities):
            if not quantity:
                continue
            for name, amount in option.get("resources", {}).items():
                resources[name] += exact(amount) * quantity
            for member in option["members"]:
                if member.get("eligible") is not True:
                    eligible = False
                market = member["market"]
                scope = member.get("scope", market)
                spend_each = _member_spend(member)
                outcome_each = exact(member.get("outcomes_per_step", member.get("outcomes")))
                spend = spend_each * quantity
                outcome = outcome_each * quantity
                market_spend[market] += spend
                scope_spend[scope] += spend
                placements[(member["ad"], scope)] += spend
                outcomes += outcome
                if "protected" in member:
                    numerator, denominator = map(exact, member["protected"])
                    if not (0 <= numerator <= denominator):
                        raise ValueError("Invalid protected counts")
                    old_n, old_d = protected.get(market, (Fraction(0), Fraction(0)))
                    protected[market] = old_n + numerator * quantity, old_d + denominator * quantity
                else:
                    unknown_protected.add(market)
                term = active_term(member.get("terms", []), problem.get("as_of", "9999-12-31"))
                if term is None:
                    net_known = False
                else:
                    net += outcome * unit_net(term) - spend

        spend = sum(market_spend.values(), Fraction(0))
        if not eligible or spend > budget:
            continue
        if any(resources[name] > exact(cap) for name, cap in problem.get("resources", {}).items()):
            continue
        for cap in problem.get("spend_caps", []):
            markets = cap.get("markets", [])
            scopes = cap.get("scopes", [])
            # A cap naming both dimensions applies to the union of matching rows.
            amount = sum((_member_spend(member) * quantity
                          for option, quantity in zip(options, quantities) if quantity
                          for member in option["members"]
                          if member["market"] in markets or member.get("scope", member["market"]) in scopes),
                         Fraction(0))
            if amount > exact(cap["cap"]):
                eligible = False
                break
        if not eligible:
            continue
        for market, rule in problem.get("protected_limits", {}).items():
            numerator, denominator = protected.get(market, (Fraction(0), Fraction(0)))
            if market_spend[market] and (market in unknown_protected or not denominator
                                         or not passes(100 * numerator / denominator,
                                                       rule["operator"], rule["percent"])):
                eligible = False
                break
        if not eligible or (problem["objective"] == "max_net" and not net_known):
            continue
        yield Result(tuple(quantities), spend, budget - spend, outcomes,
                     net if net_known else None, dict(placements))


def _score(result, objective):
    if objective == "max_outcomes":
        return result.outcomes, -result.spend
    if objective == "min_cpa":
        return ((1, -result.cpa, result.outcomes, -result.spend) if result.cpa is not None
                else (0, Fraction(0), Fraction(0), -result.spend))
    if objective == "max_net":
        return result.net, -result.spend
    raise ValueError("Unknown objective")


def solve(problem, *, max_states=200_000):
    """Return an exact optimum. Stable ties follow option enumeration order."""
    plans = list(feasible_results(problem, max_states=max_states))
    if not plans:
        raise ValueError("No feasible plan")
    return max(plans, key=lambda row: _score(row, problem["objective"]))


def check_allocation(problem, allocations, *, max_states=200_000):
    """Compare aggregate (ad, scope)->spend with the exact best feasible score."""
    best_score, matching_score = None, None
    for row in feasible_results(problem, max_states=max_states):
        score = _score(row, problem["objective"])
        if best_score is None or score > best_score:
            best_score = score
        normalized = {(ad, scope): amount for (ad, scope), amount in row.placements.items() if amount}
        if normalized == allocations and (matching_score is None or score > matching_score):
            matching_score = score
    if matching_score is None:
        return "allocation_infeasible"
    if matching_score != best_score:
        return "unjustified_abstention" if not allocations else "allocation_suboptimal"
    return None
