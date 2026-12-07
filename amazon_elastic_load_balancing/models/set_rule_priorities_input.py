from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule_priority_pair import RulePriorityPair, RulePriorityPairDict


class SetRulePrioritiesInput(SdkBaseModel):
    rule_priorities: list[RulePriorityPair] = Field(alias="RulePriorities")
    """The rule priorities."""


class SetRulePrioritiesInputDict(TypedDict):
    rule_priorities: list[RulePriorityPairDict]
