from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeLoadBalancerAttributesInput(SdkBaseModel):
    load_balancer_arn: str = Field(alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""


class DescribeLoadBalancerAttributesInputDict(TypedDict):
    load_balancer_arn: str
