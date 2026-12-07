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
from ..errors.add_trust_store_revocations_error import (
    AddTrustStoreRevocationsErrorBody,
    add_trust_store_revocations_error_mapper,
)
from ..errors.describe_trust_store_revocations_error import (
    DescribeTrustStoreRevocationsErrorBody,
    describe_trust_store_revocations_error_mapper,
)
from ..errors.remove_trust_store_revocations_error import (
    RemoveTrustStoreRevocationsErrorBody,
    remove_trust_store_revocations_error_mapper,
)
from ..models.action_add_trust_store_revocations_request import (
    ActionAddTrustStoreRevocationsRequest,
    ActionAddTrustStoreRevocationsRequestDict,
)
from ..models.action_describe_trust_store_revocations_request import (
    ActionDescribeTrustStoreRevocationsRequest,
    ActionDescribeTrustStoreRevocationsRequestDict,
)
from ..models.action_remove_trust_store_revocations_request import (
    ActionRemoveTrustStoreRevocationsRequest,
    ActionRemoveTrustStoreRevocationsRequestDict,
)
from ..server.server import Server


class TrustStoreRevocationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrustStoreRevocationApiWithRawResponse(client, server, auth)

    def add_trust_store_revocations(
        self,
        body: ActionAddTrustStoreRevocationsRequest | ActionAddTrustStoreRevocationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified revocation file to the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRevocationContentException; RevocationContentNotFoundException;
                TooManyTrustStoreRevocationEntriesException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_trust_store_revocations(body, request_options=request_options))

    def describe_trust_store_revocations(
        self,
        body: ActionDescribeTrustStoreRevocationsRequest | ActionDescribeTrustStoreRevocationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the revocation files in use by the specified trust store or revocation files.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: RevocationIdNotFoundException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_trust_store_revocations(body, request_options=request_options))

    def remove_trust_store_revocations(
        self,
        body: ActionRemoveTrustStoreRevocationsRequest | ActionRemoveTrustStoreRevocationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified revocation file from the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: RevocationIdNotFoundException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_trust_store_revocations(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TrustStoreRevocationApiWithRawResponse:
        return self._with_raw_response


class AsyncTrustStoreRevocationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrustStoreRevocationApiWithRawResponse(client, server, auth)

    async def add_trust_store_revocations(
        self,
        body: ActionAddTrustStoreRevocationsRequest | ActionAddTrustStoreRevocationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified revocation file to the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRevocationContentException; RevocationContentNotFoundException;
                TooManyTrustStoreRevocationEntriesException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_trust_store_revocations(body, request_options=request_options))

    async def describe_trust_store_revocations(
        self,
        body: ActionDescribeTrustStoreRevocationsRequest | ActionDescribeTrustStoreRevocationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the revocation files in use by the specified trust store or revocation files.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: RevocationIdNotFoundException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_trust_store_revocations(body, request_options=request_options)
        )

    async def remove_trust_store_revocations(
        self,
        body: ActionRemoveTrustStoreRevocationsRequest | ActionRemoveTrustStoreRevocationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified revocation file from the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: RevocationIdNotFoundException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_trust_store_revocations(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTrustStoreRevocationApiWithRawResponse:
        return self._with_raw_response


class TrustStoreRevocationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_trust_store_revocations(
        self,
        body: ActionAddTrustStoreRevocationsRequest | ActionAddTrustStoreRevocationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTrustStoreRevocationsErrorBody]:
        """Adds the specified revocation file to the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddTrustStoreRevocations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAddTrustStoreRevocationsRequest | ActionAddTrustStoreRevocationsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_trust_store_revocations_error_mapper,
            request_options=request_options,
        )

    def describe_trust_store_revocations(
        self,
        body: ActionDescribeTrustStoreRevocationsRequest | ActionDescribeTrustStoreRevocationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTrustStoreRevocationsErrorBody]:
        """Describes the revocation files in use by the specified trust store or revocation files.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrustStoreRevocations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrustStoreRevocationsRequest | ActionDescribeTrustStoreRevocationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_trust_store_revocations_error_mapper,
            request_options=request_options,
        )

    def remove_trust_store_revocations(
        self,
        body: ActionRemoveTrustStoreRevocationsRequest | ActionRemoveTrustStoreRevocationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTrustStoreRevocationsErrorBody]:
        """Removes the specified revocation file from the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveTrustStoreRevocations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveTrustStoreRevocationsRequest | ActionRemoveTrustStoreRevocationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_trust_store_revocations_error_mapper,
            request_options=request_options,
        )


class AsyncTrustStoreRevocationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_trust_store_revocations(
        self,
        body: ActionAddTrustStoreRevocationsRequest | ActionAddTrustStoreRevocationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTrustStoreRevocationsErrorBody]:
        """Adds the specified revocation file to the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddTrustStoreRevocations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAddTrustStoreRevocationsRequest | ActionAddTrustStoreRevocationsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_trust_store_revocations_error_mapper,
            request_options=request_options,
        )

    async def describe_trust_store_revocations(
        self,
        body: ActionDescribeTrustStoreRevocationsRequest | ActionDescribeTrustStoreRevocationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTrustStoreRevocationsErrorBody]:
        """Describes the revocation files in use by the specified trust store or revocation files.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrustStoreRevocations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrustStoreRevocationsRequest | ActionDescribeTrustStoreRevocationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_trust_store_revocations_error_mapper,
            request_options=request_options,
        )

    async def remove_trust_store_revocations(
        self,
        body: ActionRemoveTrustStoreRevocationsRequest | ActionRemoveTrustStoreRevocationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTrustStoreRevocationsErrorBody]:
        """Removes the specified revocation file from the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveTrustStoreRevocations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveTrustStoreRevocationsRequest | ActionRemoveTrustStoreRevocationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_trust_store_revocations_error_mapper,
            request_options=request_options,
        )
