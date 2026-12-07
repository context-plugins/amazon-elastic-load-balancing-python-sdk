from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteRuleRequest(SdkBaseModel):
    action: Literal["DeleteRule"] = Field(default="DeleteRule", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    rule_arn: str = Field(alias="RuleArn")
    """The Amazon Resource Name (ARN) of the rule."""


class ActionDeleteRuleRequestDict(TypedDict):
    action: Literal["DeleteRule"]
    version: Literal["2015-12-01"]
    rule_arn: str
