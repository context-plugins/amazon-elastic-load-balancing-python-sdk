from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRuleInput(SdkBaseModel):
    rule_arn: str = Field(alias="RuleArn")
    """The Amazon Resource Name (ARN) of the rule."""


class DeleteRuleInputDict(TypedDict):
    rule_arn: str
