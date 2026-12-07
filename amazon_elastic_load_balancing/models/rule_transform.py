from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_rule_transform import TypeRuleTransformOrStr
from .host_header_rewrite_config import HostHeaderRewriteConfig, HostHeaderRewriteConfigDict
from .url_rewrite_config import UrlRewriteConfig, UrlRewriteConfigDict


class RuleTransform(SdkBaseModel):
    type_: TypeRuleTransformOrStr = Field(alias="Type")
    """The type of transform. host-header-rewrite - Rewrite the host header. url-rewrite - Rewrite the request URL."""

    host_header_rewrite_config: Optional[HostHeaderRewriteConfig] = Field(
        default=UNSET, alias="HostHeaderRewriteConfig"
    )
    url_rewrite_config: Optional[UrlRewriteConfig] = Field(default=UNSET, alias="UrlRewriteConfig")


class RuleTransformDict(TypedDict):
    type_: TypeRuleTransformOrStr
    host_header_rewrite_config: NotRequired[HostHeaderRewriteConfigDict]
    url_rewrite_config: NotRequired[UrlRewriteConfigDict]
