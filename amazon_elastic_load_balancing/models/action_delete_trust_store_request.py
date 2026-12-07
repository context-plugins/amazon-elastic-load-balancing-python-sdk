from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteTrustStoreRequest(SdkBaseModel):
    action: Literal["DeleteTrustStore"] = Field(default="DeleteTrustStore", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""


class ActionDeleteTrustStoreRequestDict(TypedDict):
    action: Literal["DeleteTrustStore"]
    version: Literal["2015-12-01"]
    trust_store_arn: str
