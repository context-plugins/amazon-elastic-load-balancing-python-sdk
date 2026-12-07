from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateTrustStoreRequest(SdkBaseModel):
    action: Literal["CreateTrustStore"] = Field(default="CreateTrustStore", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    name: str = Field(alias="Name")
    """The name of the trust store. This name must be unique per region and can't be changed after creation."""

    ca_certificates_bundle_s3_bucket: str = Field(alias="CaCertificatesBundleS3Bucket")
    """The Amazon S3 bucket for the ca certificates bundle."""

    ca_certificates_bundle_s3_key: str = Field(alias="CaCertificatesBundleS3Key")
    """The Amazon S3 path for the ca certificates bundle."""

    ca_certificates_bundle_s3_object_version: Optional[str] = Field(
        default=UNSET, alias="CaCertificatesBundleS3ObjectVersion"
    )
    """The Amazon S3 object version for the ca certificates bundle. If undefined the current version is used."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to assign to the trust store."""


class ActionCreateTrustStoreRequestDict(TypedDict):
    action: Literal["CreateTrustStore"]
    version: Literal["2015-12-01"]
    name: str
    ca_certificates_bundle_s3_bucket: str
    ca_certificates_bundle_s3_key: str
    ca_certificates_bundle_s3_object_version: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
