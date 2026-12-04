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


class AirbyteMarketingSite:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AirbyteMarketingSiteWithRawResponse(client, server)

    def get_homepage(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HTML homepage (default) or markdown when negotiated

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_homepage(request_options=request_options))

    @property
    def with_raw_response(self) -> AirbyteMarketingSiteWithRawResponse:
        return self._with_raw_response


class AsyncAirbyteMarketingSite:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAirbyteMarketingSiteWithRawResponse(client, server)

    async def get_homepage(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HTML homepage (default) or markdown when negotiated

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_homepage(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAirbyteMarketingSiteWithRawResponse:
        return self._with_raw_response


class AirbyteMarketingSiteWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_homepage(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/"),
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncAirbyteMarketingSiteWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_homepage(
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
            url_template=self._server.default("/"),
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
