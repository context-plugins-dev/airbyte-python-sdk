from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

X402DiscoveryProbeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _X402DiscoveryProbeError:
    def map(self, status_code: int, content: bytes) -> X402DiscoveryProbeErrorBody:
        match status_code:
            case 402:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


x402_discovery_probe_error_mapper: Final[ErrorMapper[X402DiscoveryProbeErrorBody]] = _X402DiscoveryProbeError()
