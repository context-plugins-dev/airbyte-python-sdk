from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_empty_response,
    empty_response,
    raw_error_response,
    unwrap,
)
from ..server.server import Server


class WellKnown:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = WellKnownWithRawResponse(client, server)

    def get_api_catalog(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            application/linkset+json

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_api_catalog(request_options=request_options))

    @property
    def with_raw_response(self) -> WellKnownWithRawResponse:
        return self._with_raw_response


class AsyncWellKnown:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncWellKnownWithRawResponse(client, server)

    async def get_api_catalog(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            application/linkset+json

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_api_catalog(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWellKnownWithRawResponse:
        return self._with_raw_response


class WellKnownWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_api_catalog(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/.well-known/api-catalog"),
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncWellKnownWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_api_catalog(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/.well-known/api-catalog"),
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
