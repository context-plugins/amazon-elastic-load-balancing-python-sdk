from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .host_header_condition_config import HostHeaderConditionConfig, HostHeaderConditionConfigDict
from .http_header_condition_config import HttpHeaderConditionConfig, HttpHeaderConditionConfigDict
from .http_request_method_condition_config import HttpRequestMethodConditionConfig, HttpRequestMethodConditionConfigDict
from .path_pattern_condition_config import PathPatternConditionConfig, PathPatternConditionConfigDict
from .query_string_condition_config import QueryStringConditionConfig, QueryStringConditionConfigDict
from .source_ip_condition_config import SourceIpConditionConfig, SourceIpConditionConfigDict


class RuleCondition(SdkBaseModel):
    field: Optional[str] = Field(default=UNSET, alias="Field")
    """The name of the field. The possible values are: http-header – [ALB] Matches on an HTTP header field.
    http-request-method – [ALB] Matches on the HTTP request method. host-header – [ALB] Matches on the host header.
    path-pattern – [ALB] Matches on the URL path of the request. query-string – [ALB] Matches on a query string
    parameter. source-ip – [ALB, NLB] Matches on the source IP address. For ALB, use SourceIpConfig with Values to
    specify CIDR ranges. For NLB, use SourceIpConfig with IpAddressType to match the IP address type (ipv4 or ipv6)."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The condition value. Specify only when Field is host-header or path-pattern. Alternatively, to specify multiple
    host names or multiple path patterns, use HostHeaderConfig or PathPatternConfig. If Field is host-header and you are
    not using HostHeaderConfig, you can specify a single host name (for example, my.example.com) in Values. A host name
    is case insensitive, can be up to 128 characters in length, and can contain any of the following characters. A-Z,
    a-z, 0-9 - . * (matches 0 or more characters) ? (matches exactly 1 character) If Field is path-pattern and you are
    not using PathPatternConfi"""

    host_header_config: Optional[HostHeaderConditionConfig] = Field(default=UNSET, alias="HostHeaderConfig")
    path_pattern_config: Optional[PathPatternConditionConfig] = Field(default=UNSET, alias="PathPatternConfig")
    http_header_config: Optional[HttpHeaderConditionConfig] = Field(default=UNSET, alias="HttpHeaderConfig")
    query_string_config: Optional[QueryStringConditionConfig] = Field(default=UNSET, alias="QueryStringConfig")
    http_request_method_config: Optional[HttpRequestMethodConditionConfig] = Field(
        default=UNSET, alias="HttpRequestMethodConfig"
    )
    source_ip_config: Optional[SourceIpConditionConfig] = Field(default=UNSET, alias="SourceIpConfig")
    regex_values: Optional[list[str]] = Field(default=UNSET, alias="RegexValues")
    """The regular expressions to match against the condition field. The maximum length of each string is 128
    characters. Specify only when Field is http-header, host-header, or path-pattern."""


class RuleConditionDict(TypedDict):
    field: NotRequired[str]
    values: NotRequired[list[str]]
    host_header_config: NotRequired[HostHeaderConditionConfigDict]
    path_pattern_config: NotRequired[PathPatternConditionConfigDict]
    http_header_config: NotRequired[HttpHeaderConditionConfigDict]
    query_string_config: NotRequired[QueryStringConditionConfigDict]
    http_request_method_config: NotRequired[HttpRequestMethodConditionConfigDict]
    source_ip_config: NotRequired[SourceIpConditionConfigDict]
    regex_values: NotRequired[list[str]]
