from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .rule_condition import RuleCondition, RuleConditionDict
from .rule_transform import RuleTransform, RuleTransformDict


class Rule(SdkBaseModel):
    rule_arn: Optional[str] = Field(default=UNSET, alias="RuleArn")
    """The Amazon Resource Name (ARN) of the rule."""

    priority: Optional[str] = Field(default=UNSET, alias="Priority")
    """The priority."""

    conditions: Optional[list[RuleCondition]] = Field(default=UNSET, alias="Conditions")
    """The conditions. Each rule can include zero or one of the following conditions: http-request-method, host-header,
    path-pattern, and source-ip, and zero or more of the following conditions: http-header and query-string."""

    actions: Optional[list[Action]] = Field(default=UNSET, alias="Actions")
    """The actions. Each rule must include exactly one of the following types of actions: forward, redirect, or
    fixed-response, and it must be the last action to be performed."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Indicates whether this is the default rule."""

    transforms: Optional[list[RuleTransform]] = Field(default=UNSET, alias="Transforms")
    """The transforms for the rule."""


class RuleDict(TypedDict):
    rule_arn: NotRequired[str]
    priority: NotRequired[str]
    conditions: NotRequired[list[RuleConditionDict]]
    actions: NotRequired[list[ActionDict]]
    is_default: NotRequired[bool]
    transforms: NotRequired[list[RuleTransformDict]]
