from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper

DESCRIPTOR: _descriptor.FileDescriptor

class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SEMANTIC: _ClassVar[Status]
    LAST_KNOWN: _ClassVar[Status]
    CROWDSOURCED: _ClassVar[Status]
    AGGREGATED: _ClassVar[Status]
SEMANTIC: Status
LAST_KNOWN: Status
CROWDSOURCED: Status
AGGREGATED: Status

class Time(_message.Message):
    __slots__ = ("nanos", "seconds")
    SECONDS_FIELD_NUMBER: _ClassVar[int]
    NANOS_FIELD_NUMBER: _ClassVar[int]
    seconds: int
    nanos: int
    def __init__(self, seconds: int | None = ..., nanos: int | None = ...) -> None: ...

class LocationReport(_message.Message):
    __slots__ = ("geoLocation", "semanticLocation", "status")
    SEMANTICLOCATION_FIELD_NUMBER: _ClassVar[int]
    GEOLOCATION_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    semanticLocation: SemanticLocation
    geoLocation: GeoLocation
    status: Status
    def __init__(self, semanticLocation: SemanticLocation | _Mapping | None = ..., geoLocation: GeoLocation | _Mapping | None = ..., status: Status | str | None = ...) -> None: ...

class SemanticLocation(_message.Message):
    __slots__ = ("locationName",)
    LOCATIONNAME_FIELD_NUMBER: _ClassVar[int]
    locationName: str
    def __init__(self, locationName: str | None = ...) -> None: ...

class GeoLocation(_message.Message):
    __slots__ = ("accuracy", "deviceTimeOffset", "encryptedReport")
    ENCRYPTEDREPORT_FIELD_NUMBER: _ClassVar[int]
    DEVICETIMEOFFSET_FIELD_NUMBER: _ClassVar[int]
    ACCURACY_FIELD_NUMBER: _ClassVar[int]
    encryptedReport: EncryptedReport
    deviceTimeOffset: int
    accuracy: float
    def __init__(self, encryptedReport: EncryptedReport | _Mapping | None = ..., deviceTimeOffset: int | None = ..., accuracy: float | None = ...) -> None: ...

class EncryptedReport(_message.Message):
    __slots__ = ("encryptedLocation", "isOwnReport", "publicKeyRandom")
    PUBLICKEYRANDOM_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTEDLOCATION_FIELD_NUMBER: _ClassVar[int]
    ISOWNREPORT_FIELD_NUMBER: _ClassVar[int]
    publicKeyRandom: bytes
    encryptedLocation: bytes
    isOwnReport: bool
    def __init__(self, publicKeyRandom: bytes | None = ..., encryptedLocation: bytes | None = ..., isOwnReport: bool = ...) -> None: ...

class GetEidInfoForE2eeDevicesRequest(_message.Message):
    __slots__ = ("hasOwnerKeyVersion", "ownerKeyVersion")
    OWNERKEYVERSION_FIELD_NUMBER: _ClassVar[int]
    HASOWNERKEYVERSION_FIELD_NUMBER: _ClassVar[int]
    ownerKeyVersion: int
    hasOwnerKeyVersion: bool
    def __init__(self, ownerKeyVersion: int | None = ..., hasOwnerKeyVersion: bool = ...) -> None: ...
