from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule import Rule, RuleDict


class DescribeRulesOutput(SdkBaseModel):
    rules: Optional[list[Rule]] = Field(default=UNSET, alias="Rules")
    """Information about the rules."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If there are additional results, this is the marker for the next set of results. Otherwise, this is null."""


class DescribeRulesOutputDict(TypedDict):
    rules: NotRequired[list[RuleDict]]
    next_marker: NotRequired[str]
