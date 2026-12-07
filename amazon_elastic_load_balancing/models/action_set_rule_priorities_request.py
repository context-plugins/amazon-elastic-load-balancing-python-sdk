from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule_priority_pair import RulePriorityPair, RulePriorityPairDict


class ActionSetRulePrioritiesRequest(SdkBaseModel):
    action: Literal["SetRulePriorities"] = Field(default="SetRulePriorities", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    rule_priorities: list[RulePriorityPair] = Field(alias="RulePriorities")
    """The rule priorities."""


class ActionSetRulePrioritiesRequestDict(TypedDict):
    action: Literal["SetRulePriorities"]
    version: Literal["2015-12-01"]
    rule_priorities: list[RulePriorityPairDict]
