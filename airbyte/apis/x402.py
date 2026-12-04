from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_empty_response,
    empty_response,
    unwrap,
)
from ..errors.x402_discovery_probe_error import X402DiscoveryProbeErrorBody, x402_discovery_probe_error_mapper
from ..server.server import Server


class X402:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = X402WithRawResponse(client, server)

    def x402_discovery_probe(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Returns HTTP 402 with PAYMENT-REQUIRED for agent scanners. No charge on the marketing origin.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Payment required (discovery probe) ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.x402_discovery_probe(request_options=request_options))

    @property
    def with_raw_response(self) -> X402WithRawResponse:
        return self._with_raw_response


class AsyncX402:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncX402WithRawResponse(client, server)

    async def x402_discovery_probe(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Returns HTTP 402 with PAYMENT-REQUIRED for agent scanners. No charge on the marketing origin.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Payment required (discovery probe) ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.x402_discovery_probe(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncX402WithRawResponse:
        return self._with_raw_response


class X402WithRawResponse(BaseRawResponse[RawClient, Server]):
    def x402_discovery_probe(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, X402DiscoveryProbeErrorBody]:
        """Returns HTTP 402 with PAYMENT-REQUIRED for agent scanners. No charge on the marketing origin.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/x402"),
            decoder=empty_response,
            error_mapper=x402_discovery_probe_error_mapper,
            request_options=request_options,
        )


class AsyncX402WithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def x402_discovery_probe(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, X402DiscoveryProbeErrorBody]:
        """Returns HTTP 402 with PAYMENT-REQUIRED for agent scanners. No charge on the marketing origin.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/x402"),
            decoder=async_empty_response,
            error_mapper=x402_discovery_probe_error_mapper,
            request_options=request_options,
        )
