from collections.abc import Iterable as _Iterable
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf.internal import containers as _containers

from google_find_my_ha.proto_decoders import common_pb2 as _common_pb2

DESCRIPTOR: _descriptor.FileDescriptor

class LocationReportsUpload(_message.Message):
    __slots__ = ("clientMetadata", "random1", "random2", "reports")
    REPORTS_FIELD_NUMBER: _ClassVar[int]
    CLIENTMETADATA_FIELD_NUMBER: _ClassVar[int]
    RANDOM1_FIELD_NUMBER: _ClassVar[int]
    RANDOM2_FIELD_NUMBER: _ClassVar[int]
    reports: _containers.RepeatedCompositeFieldContainer[Report]
    clientMetadata: ClientMetadata
    random1: int
    random2: int
    def __init__(self, reports: _Iterable[Report | _Mapping] | None = ..., clientMetadata: ClientMetadata | _Mapping | None = ..., random1: int | None = ..., random2: int | None = ...) -> None: ...

class Report(_message.Message):
    __slots__ = ("advertisement", "location", "time")
    ADVERTISEMENT_FIELD_NUMBER: _ClassVar[int]
    TIME_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    advertisement: Advertisement
    time: _common_pb2.Time
    location: _common_pb2.LocationReport
    def __init__(self, advertisement: Advertisement | _Mapping | None = ..., time: _common_pb2.Time | _Mapping | None = ..., location: _common_pb2.LocationReport | _Mapping | None = ...) -> None: ...

class Advertisement(_message.Message):
    __slots__ = ("identifier", "unwantedTrackingModeEnabled")
    IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    UNWANTEDTRACKINGMODEENABLED_FIELD_NUMBER: _ClassVar[int]
    identifier: Identifier
    unwantedTrackingModeEnabled: int
    def __init__(self, identifier: Identifier | _Mapping | None = ..., unwantedTrackingModeEnabled: int | None = ...) -> None: ...

class Identifier(_message.Message):
    __slots__ = ("canonicDeviceId", "truncatedEid")
    TRUNCATEDEID_FIELD_NUMBER: _ClassVar[int]
    CANONICDEVICEID_FIELD_NUMBER: _ClassVar[int]
    truncatedEid: bytes
    canonicDeviceId: bytes
    def __init__(self, truncatedEid: bytes | None = ..., canonicDeviceId: bytes | None = ...) -> None: ...

class ClientMetadata(_message.Message):
    __slots__ = ("version",)
    VERSION_FIELD_NUMBER: _ClassVar[int]
    version: ClientVersionInformation
    def __init__(self, version: ClientVersionInformation | _Mapping | None = ...) -> None: ...

class ClientVersionInformation(_message.Message):
    __slots__ = ("playServicesVersion",)
    PLAYSERVICESVERSION_FIELD_NUMBER: _ClassVar[int]
    playServicesVersion: str
    def __init__(self, playServicesVersion: str | None = ...) -> None: ...
