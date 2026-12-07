from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .rule_condition import RuleCondition, RuleConditionDict
from .rule_transform import RuleTransform, RuleTransformDict


class ActionModifyRuleRequest(SdkBaseModel):
    action: Literal["ModifyRule"] = Field(default="ModifyRule", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    rule_arn: str = Field(alias="RuleArn")
    """The Amazon Resource Name (ARN) of the rule."""

    conditions: Optional[list[RuleCondition]] = Field(default=UNSET, alias="Conditions")
    """The conditions."""

    actions: Optional[list[Action]] = Field(default=UNSET, alias="Actions")
    """The actions."""

    transforms: Optional[list[RuleTransform]] = Field(default=UNSET, alias="Transforms")
    """The transforms to apply to requests that match this rule. You can add one host header rewrite transform and one
    URL rewrite transform. If you specify Transforms, you can't specify ResetTransforms."""

    reset_transforms: Optional[bool] = Field(default=UNSET, alias="ResetTransforms")
    """Indicates whether to remove all transforms from the rule. If you specify ResetTransforms, you can't specify
    Transforms."""


class ActionModifyRuleRequestDict(TypedDict):
    action: Literal["ModifyRule"]
    version: Literal["2015-12-01"]
    rule_arn: str
    conditions: NotRequired[list[RuleConditionDict]]
    actions: NotRequired[list[ActionDict]]
    transforms: NotRequired[list[RuleTransformDict]]
    reset_transforms: NotRequired[bool]
