from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.add_listener_certificates_error import (
    AddListenerCertificatesErrorBody,
    add_listener_certificates_error_mapper,
)
from ..errors.describe_listener_certificates_error import (
    DescribeListenerCertificatesErrorBody,
    describe_listener_certificates_error_mapper,
)
from ..errors.remove_listener_certificates_error import (
    RemoveListenerCertificatesErrorBody,
    remove_listener_certificates_error_mapper,
)
from ..models.action_add_listener_certificates_request import (
    ActionAddListenerCertificatesRequest,
    ActionAddListenerCertificatesRequestDict,
)
from ..models.action_describe_listener_certificates_request import (
    ActionDescribeListenerCertificatesRequest,
    ActionDescribeListenerCertificatesRequestDict,
)
from ..models.action_remove_listener_certificates_request import (
    ActionRemoveListenerCertificatesRequest,
    ActionRemoveListenerCertificatesRequestDict,
)
from ..server.server import Server


class ListenerCertificate:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListenerCertificateWithRawResponse(client, server, auth)

    def add_listener_certificates(
        self,
        body: ActionAddListenerCertificatesRequest | ActionAddListenerCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified SSL server certificate to the certificate list for the specified HTTPS or TLS listener. If
        the certificate in already in the certificate list, the call is successful but the certificate is not added
        again. For more information, see SSL certificates in the Application Load Balancers Guide or Server certificates
        in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateNotFoundException; ListenerNotFoundException; TooManyCertificatesException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.add_listener_certificates(body, request_options=request_options))

    def describe_listener_certificates(
        self,
        body: ActionDescribeListenerCertificatesRequest | ActionDescribeListenerCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the default certificate and the certificate list for the specified HTTPS or TLS listener. If the
        default certificate is also in the certificate list, it appears twice in the results (once with IsDefault set to
        true and once with IsDefault set to false). For more information, see SSL certificates in the Application Load
        Balancers Guide or Server certificates in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_listener_certificates(body, request_options=request_options))

    def remove_listener_certificates(
        self,
        body: ActionRemoveListenerCertificatesRequest | ActionRemoveListenerCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified certificate from the certificate list for the specified HTTPS or TLS listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; OperationNotPermittedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_listener_certificates(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListenerCertificateWithRawResponse:
        return self._with_raw_response


class AsyncListenerCertificate:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListenerCertificateWithRawResponse(client, server, auth)

    async def add_listener_certificates(
        self,
        body: ActionAddListenerCertificatesRequest | ActionAddListenerCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified SSL server certificate to the certificate list for the specified HTTPS or TLS listener. If
        the certificate in already in the certificate list, the call is successful but the certificate is not added
        again. For more information, see SSL certificates in the Application Load Balancers Guide or Server certificates
        in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateNotFoundException; ListenerNotFoundException; TooManyCertificatesException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.add_listener_certificates(body, request_options=request_options))

    async def describe_listener_certificates(
        self,
        body: ActionDescribeListenerCertificatesRequest | ActionDescribeListenerCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the default certificate and the certificate list for the specified HTTPS or TLS listener. If the
        default certificate is also in the certificate list, it appears twice in the results (once with IsDefault set to
        true and once with IsDefault set to false). For more information, see SSL certificates in the Application Load
        Balancers Guide or Server certificates in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_listener_certificates(body, request_options=request_options)
        )

    async def remove_listener_certificates(
        self,
        body: ActionRemoveListenerCertificatesRequest | ActionRemoveListenerCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified certificate from the certificate list for the specified HTTPS or TLS listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; OperationNotPermittedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_listener_certificates(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListenerCertificateWithRawResponse:
        return self._with_raw_response


class ListenerCertificateWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_listener_certificates(
        self,
        body: ActionAddListenerCertificatesRequest | ActionAddListenerCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddListenerCertificatesErrorBody]:
        """Adds the specified SSL server certificate to the certificate list for the specified HTTPS or TLS listener. If
        the certificate in already in the certificate list, the call is successful but the certificate is not added
        again. For more information, see SSL certificates in the Application Load Balancers Guide or Server certificates
        in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddListenerCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAddListenerCertificatesRequest | ActionAddListenerCertificatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_listener_certificates_error_mapper,
            request_options=request_options,
        )

    def describe_listener_certificates(
        self,
        body: ActionDescribeListenerCertificatesRequest | ActionDescribeListenerCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeListenerCertificatesErrorBody]:
        """Describes the default certificate and the certificate list for the specified HTTPS or TLS listener. If the
        default certificate is also in the certificate list, it appears twice in the results (once with IsDefault set to
        true and once with IsDefault set to false). For more information, see SSL certificates in the Application Load
        Balancers Guide or Server certificates in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeListenerCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeListenerCertificatesRequest | ActionDescribeListenerCertificatesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_listener_certificates_error_mapper,
            request_options=request_options,
        )

    def remove_listener_certificates(
        self,
        body: ActionRemoveListenerCertificatesRequest | ActionRemoveListenerCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveListenerCertificatesErrorBody]:
        """Removes the specified certificate from the certificate list for the specified HTTPS or TLS listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveListenerCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveListenerCertificatesRequest | ActionRemoveListenerCertificatesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_listener_certificates_error_mapper,
            request_options=request_options,
        )


class AsyncListenerCertificateWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_listener_certificates(
        self,
        body: ActionAddListenerCertificatesRequest | ActionAddListenerCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddListenerCertificatesErrorBody]:
        """Adds the specified SSL server certificate to the certificate list for the specified HTTPS or TLS listener. If
        the certificate in already in the certificate list, the call is successful but the certificate is not added
        again. For more information, see SSL certificates in the Application Load Balancers Guide or Server certificates
        in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddListenerCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAddListenerCertificatesRequest | ActionAddListenerCertificatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_listener_certificates_error_mapper,
            request_options=request_options,
        )

    async def describe_listener_certificates(
        self,
        body: ActionDescribeListenerCertificatesRequest | ActionDescribeListenerCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeListenerCertificatesErrorBody]:
        """Describes the default certificate and the certificate list for the specified HTTPS or TLS listener. If the
        default certificate is also in the certificate list, it appears twice in the results (once with IsDefault set to
        true and once with IsDefault set to false). For more information, see SSL certificates in the Application Load
        Balancers Guide or Server certificates in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeListenerCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeListenerCertificatesRequest | ActionDescribeListenerCertificatesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_listener_certificates_error_mapper,
            request_options=request_options,
        )

    async def remove_listener_certificates(
        self,
        body: ActionRemoveListenerCertificatesRequest | ActionRemoveListenerCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveListenerCertificatesErrorBody]:
        """Removes the specified certificate from the certificate list for the specified HTTPS or TLS listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveListenerCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveListenerCertificatesRequest | ActionRemoveListenerCertificatesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_listener_certificates_error_mapper,
            request_options=request_options,
        )
