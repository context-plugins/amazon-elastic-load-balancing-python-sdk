from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeRulesRequest(SdkBaseModel):
    action: Literal["DescribeRules"] = Field(default="DescribeRules", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    listener_arn: Optional[str] = Field(default=UNSET, alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""

    rule_arns: Optional[list[str]] = Field(default=UNSET, alias="RuleArns")
    """The Amazon Resource Names (ARN) of the rules."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""


class ActionDescribeRulesRequestDict(TypedDict):
    action: Literal["DescribeRules"]
    version: Literal["2015-12-01"]
    listener_arn: NotRequired[str]
    rule_arns: NotRequired[list[str]]
    marker: NotRequired[str]
    page_size: NotRequired[int]
