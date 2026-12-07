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
from ..errors.create_trust_store_error import CreateTrustStoreErrorBody, create_trust_store_error_mapper
from ..errors.delete_trust_store_error import DeleteTrustStoreErrorBody, delete_trust_store_error_mapper
from ..errors.describe_trust_stores_error import DescribeTrustStoresErrorBody, describe_trust_stores_error_mapper
from ..errors.modify_trust_store_error import ModifyTrustStoreErrorBody, modify_trust_store_error_mapper
from ..models.action_create_trust_store_request import ActionCreateTrustStoreRequest, ActionCreateTrustStoreRequestDict
from ..models.action_delete_trust_store_request import ActionDeleteTrustStoreRequest, ActionDeleteTrustStoreRequestDict
from ..models.action_describe_trust_stores_request import (
    ActionDescribeTrustStoresRequest,
    ActionDescribeTrustStoresRequestDict,
)
from ..models.action_modify_trust_store_request import ActionModifyTrustStoreRequest, ActionModifyTrustStoreRequestDict
from ..server.server import Server


class TrustStoreApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrustStoreApiWithRawResponse(client, server, auth)

    def create_trust_store(
        self,
        body: ActionCreateTrustStoreRequest | ActionCreateTrustStoreRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a trust store. For more information, see Mutual TLS for Application Load Balancers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CaCertificatesBundleNotFoundException; DuplicateTagKeysException;
                DuplicateTrustStoreNameException; InvalidCaCertificatesBundleException; TooManyTagsException;
                TooManyTrustStoresException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_trust_store(body, request_options=request_options))

    def delete_trust_store(
        self,
        body: ActionDeleteTrustStoreRequest | ActionDeleteTrustStoreRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TrustStoreInUseException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_trust_store(body, request_options=request_options))

    def describe_trust_stores(
        self,
        body: ActionDescribeTrustStoresRequest | ActionDescribeTrustStoresRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes all trust stores for the specified account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_trust_stores(body, request_options=request_options))

    def modify_trust_store(
        self,
        body: ActionModifyTrustStoreRequest | ActionModifyTrustStoreRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Update the ca certificate bundle for the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CaCertificatesBundleNotFoundException; InvalidCaCertificatesBundleException;
                TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_trust_store(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TrustStoreApiWithRawResponse:
        return self._with_raw_response


class AsyncTrustStoreApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrustStoreApiWithRawResponse(client, server, auth)

    async def create_trust_store(
        self,
        body: ActionCreateTrustStoreRequest | ActionCreateTrustStoreRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a trust store. For more information, see Mutual TLS for Application Load Balancers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CaCertificatesBundleNotFoundException; DuplicateTagKeysException;
                DuplicateTrustStoreNameException; InvalidCaCertificatesBundleException; TooManyTagsException;
                TooManyTrustStoresException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_trust_store(body, request_options=request_options))

    async def delete_trust_store(
        self,
        body: ActionDeleteTrustStoreRequest | ActionDeleteTrustStoreRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TrustStoreInUseException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_trust_store(body, request_options=request_options))

    async def describe_trust_stores(
        self,
        body: ActionDescribeTrustStoresRequest | ActionDescribeTrustStoresRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes all trust stores for the specified account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_trust_stores(body, request_options=request_options))

    async def modify_trust_store(
        self,
        body: ActionModifyTrustStoreRequest | ActionModifyTrustStoreRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Update the ca certificate bundle for the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CaCertificatesBundleNotFoundException; InvalidCaCertificatesBundleException;
                TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_trust_store(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTrustStoreApiWithRawResponse:
        return self._with_raw_response


class TrustStoreApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_trust_store(
        self,
        body: ActionCreateTrustStoreRequest | ActionCreateTrustStoreRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTrustStoreErrorBody]:
        """Creates a trust store. For more information, see Mutual TLS for Application Load Balancers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTrustStore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateTrustStoreRequest | ActionCreateTrustStoreRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_trust_store_error_mapper,
            request_options=request_options,
        )

    def delete_trust_store(
        self,
        body: ActionDeleteTrustStoreRequest | ActionDeleteTrustStoreRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTrustStoreErrorBody]:
        """Deletes a trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTrustStore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteTrustStoreRequest | ActionDeleteTrustStoreRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_trust_store_error_mapper,
            request_options=request_options,
        )

    def describe_trust_stores(
        self,
        body: ActionDescribeTrustStoresRequest | ActionDescribeTrustStoresRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTrustStoresErrorBody]:
        """Describes all trust stores for the specified account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrustStores"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrustStoresRequest | ActionDescribeTrustStoresRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_trust_stores_error_mapper,
            request_options=request_options,
        )

    def modify_trust_store(
        self,
        body: ActionModifyTrustStoreRequest | ActionModifyTrustStoreRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyTrustStoreErrorBody]:
        """Update the ca certificate bundle for the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTrustStore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyTrustStoreRequest | ActionModifyTrustStoreRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_trust_store_error_mapper,
            request_options=request_options,
        )


class AsyncTrustStoreApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_trust_store(
        self,
        body: ActionCreateTrustStoreRequest | ActionCreateTrustStoreRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTrustStoreErrorBody]:
        """Creates a trust store. For more information, see Mutual TLS for Application Load Balancers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTrustStore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateTrustStoreRequest | ActionCreateTrustStoreRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_trust_store_error_mapper,
            request_options=request_options,
        )

    async def delete_trust_store(
        self,
        body: ActionDeleteTrustStoreRequest | ActionDeleteTrustStoreRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTrustStoreErrorBody]:
        """Deletes a trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTrustStore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteTrustStoreRequest | ActionDeleteTrustStoreRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_trust_store_error_mapper,
            request_options=request_options,
        )

    async def describe_trust_stores(
        self,
        body: ActionDescribeTrustStoresRequest | ActionDescribeTrustStoresRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTrustStoresErrorBody]:
        """Describes all trust stores for the specified account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrustStores"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrustStoresRequest | ActionDescribeTrustStoresRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_trust_stores_error_mapper,
            request_options=request_options,
        )

    async def modify_trust_store(
        self,
        body: ActionModifyTrustStoreRequest | ActionModifyTrustStoreRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyTrustStoreErrorBody]:
        """Update the ca certificate bundle for the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTrustStore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyTrustStoreRequest | ActionModifyTrustStoreRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_trust_store_error_mapper,
            request_options=request_options,
        )
