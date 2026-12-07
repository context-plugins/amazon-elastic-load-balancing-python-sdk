from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_string_key_value_pair import QueryStringKeyValuePair, QueryStringKeyValuePairDict


class QueryStringConditionConfig(SdkBaseModel):
    values: Optional[list[QueryStringKeyValuePair]] = Field(default=UNSET, alias="Values")
    r"""The key/value pairs or values to find in the query string. The maximum length of each string is 128 characters.
    The comparison is case insensitive. The following wildcard characters are supported: * (matches 0 or more
    characters) and ? (matches exactly 1 character). To search for a literal '*' or '?' character in a query string, you
    must escape these characters in Values using a '\' character. If you specify multiple key/value pairs or values, the
    condition is satisfied if one of them is found in the query string."""


class QueryStringConditionConfigDict(TypedDict):
    values: NotRequired[list[QueryStringKeyValuePairDict]]
