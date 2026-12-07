from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rewrite_config import RewriteConfig, RewriteConfigDict


class HostHeaderRewriteConfig(SdkBaseModel):
    rewrites: Optional[list[RewriteConfig]] = Field(default=UNSET, alias="Rewrites")
    """The host header rewrite transform. Each transform consists of a regular expression to match and a replacement
    string."""


class HostHeaderRewriteConfigDict(TypedDict):
    rewrites: NotRequired[list[RewriteConfigDict]]
