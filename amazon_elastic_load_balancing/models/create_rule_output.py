from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule import Rule, RuleDict


class CreateRuleOutput(SdkBaseModel):
    rules: Optional[list[Rule]] = Field(default=UNSET, alias="Rules")
    """Information about the rule."""


class CreateRuleOutputDict(TypedDict):
    rules: NotRequired[list[RuleDict]]
