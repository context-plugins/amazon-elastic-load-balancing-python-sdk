from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RulePriorityPair(SdkBaseModel):
    rule_arn: Optional[str] = Field(default=UNSET, alias="RuleArn")
    """The Amazon Resource Name (ARN) of the rule."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """The rule priority."""


class RulePriorityPairDict(TypedDict):
    rule_arn: NotRequired[str]
    priority: NotRequired[int]
