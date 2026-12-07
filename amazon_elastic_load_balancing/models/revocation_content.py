from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.revocation_type import RevocationTypeOrStr


class RevocationContent(SdkBaseModel):
    s3_bucket: Optional[str] = Field(default=UNSET, alias="S3Bucket")
    """The Amazon S3 bucket for the revocation file."""

    s3_key: Optional[str] = Field(default=UNSET, alias="S3Key")
    """The Amazon S3 path for the revocation file."""

    s3_object_version: Optional[str] = Field(default=UNSET, alias="S3ObjectVersion")
    """The Amazon S3 object version of the revocation file."""

    revocation_type: Optional[RevocationTypeOrStr] = Field(default=UNSET, alias="RevocationType")
    """The type of revocation file."""


class RevocationContentDict(TypedDict):
    s3_bucket: NotRequired[str]
    s3_key: NotRequired[str]
    s3_object_version: NotRequired[str]
    revocation_type: NotRequired[RevocationTypeOrStr]
