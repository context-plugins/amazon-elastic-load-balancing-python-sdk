from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CaCertificatesBundleNotFoundException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class CaCertificatesBundleNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
