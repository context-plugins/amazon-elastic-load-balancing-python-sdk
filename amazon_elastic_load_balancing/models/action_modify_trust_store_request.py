from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyTrustStoreRequest(SdkBaseModel):
    action: Literal["ModifyTrustStore"] = Field(default="ModifyTrustStore", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    ca_certificates_bundle_s3_bucket: str = Field(alias="CaCertificatesBundleS3Bucket")
    """The Amazon S3 bucket for the ca certificates bundle."""

    ca_certificates_bundle_s3_key: str = Field(alias="CaCertificatesBundleS3Key")
    """The Amazon S3 path for the ca certificates bundle."""

    ca_certificates_bundle_s3_object_version: Optional[str] = Field(
        default=UNSET, alias="CaCertificatesBundleS3ObjectVersion"
    )
    """The Amazon S3 object version for the ca certificates bundle. If undefined the current version is used."""


class ActionModifyTrustStoreRequestDict(TypedDict):
    action: Literal["ModifyTrustStore"]
    version: Literal["2015-12-01"]
    trust_store_arn: str
    ca_certificates_bundle_s3_bucket: str
    ca_certificates_bundle_s3_key: str
    ca_certificates_bundle_s3_object_version: NotRequired[str]
