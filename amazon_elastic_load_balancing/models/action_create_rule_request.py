from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .rule_condition import RuleCondition, RuleConditionDict
from .rule_transform import RuleTransform, RuleTransformDict
from .tag_model import TagModel, TagModelDict


class ActionCreateRuleRequest(SdkBaseModel):
    action: Literal["CreateRule"] = Field(default="CreateRule", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""

    conditions: list[RuleCondition] = Field(alias="Conditions")
    """The conditions."""

    priority: int = Field(alias="Priority")
    """The rule priority. A listener can't have multiple rules with the same priority."""

    actions: list[Action] = Field(alias="Actions")
    """The actions."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to assign to the rule."""

    transforms: Optional[list[RuleTransform]] = Field(default=UNSET, alias="Transforms")
    """The transforms to apply to requests that match this rule. You can add one host header rewrite transform and one
    URL rewrite transform."""


class ActionCreateRuleRequestDict(TypedDict):
    action: Literal["CreateRule"]
    version: Literal["2015-12-01"]
    listener_arn: str
    conditions: list[RuleConditionDict]
    priority: int
    actions: list[ActionDict]
    tags: NotRequired[list[TagModelDict]]
    transforms: NotRequired[list[RuleTransformDict]]
