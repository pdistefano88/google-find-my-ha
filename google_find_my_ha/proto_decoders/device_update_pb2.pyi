from collections.abc import Iterable as _Iterable
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar

from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper

from google_find_my_ha.proto_decoders import common_pb2 as _common_pb2

DESCRIPTOR: _descriptor.FileDescriptor


class DeviceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKNOWN_DEVICE_TYPE: _ClassVar[DeviceType]
    ANDROID_DEVICE: _ClassVar[DeviceType]
    SPOT_DEVICE: _ClassVar[DeviceType]
    TEST_DEVICE_TYPE: _ClassVar[DeviceType]
    AUTO_DEVICE: _ClassVar[DeviceType]
    FASTPAIR_DEVICE: _ClassVar[DeviceType]
    SUPERVISED_ANDROID_DEVICE: _ClassVar[DeviceType]


class SpotContributorType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FMDN_DISABLED_DEFAULT: _ClassVar[SpotContributorType]
    FMDN_CONTRIBUTOR_HIGH_TRAFFIC: _ClassVar[SpotContributorType]
    FMDN_CONTRIBUTOR_ALL_LOCATIONS: _ClassVar[SpotContributorType]
    FMDN_HIGH_TRAFFIC: _ClassVar[SpotContributorType]
    FMDN_ALL_LOCATIONS: _ClassVar[SpotContributorType]


class DeviceComponent(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DEVICE_COMPONENT_UNSPECIFIED: _ClassVar[DeviceComponent]
    DEVICE_COMPONENT_RIGHT: _ClassVar[DeviceComponent]
    DEVICE_COMPONENT_LEFT: _ClassVar[DeviceComponent]
    DEVICE_COMPONENT_CASE: _ClassVar[DeviceComponent]


class IdentifierInformationType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    IDENTIFIER_UNKNOWN: _ClassVar[IdentifierInformationType]
    IDENTIFIER_ANDROID: _ClassVar[IdentifierInformationType]
    IDENTIFIER_SPOT: _ClassVar[IdentifierInformationType]


class SpotDeviceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DEVICE_TYPE_UNKNOWN: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_BEACON: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_HEADPHONES: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_KEYS: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_WATCH: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_WALLET: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_BAG: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_LAPTOP: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_CAR: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_REMOTE_CONTROL: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_BADGE: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_BIKE: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_CAMERA: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_CAT: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_CHARGER: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_CLOTHING: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_DOG: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_NOTEBOOK: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_PASSPORT: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_PHONE: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_SPEAKER: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_TABLET: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_TOY: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_UMBRELLA: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_STYLUS: _ClassVar[SpotDeviceType]
    DEVICE_TYPE_EARBUDS: _ClassVar[SpotDeviceType]


UNKNOWN_DEVICE_TYPE: DeviceType
ANDROID_DEVICE: DeviceType
SPOT_DEVICE: DeviceType
TEST_DEVICE_TYPE: DeviceType
AUTO_DEVICE: DeviceType
FASTPAIR_DEVICE: DeviceType
SUPERVISED_ANDROID_DEVICE: DeviceType
FMDN_DISABLED_DEFAULT: SpotContributorType
FMDN_CONTRIBUTOR_HIGH_TRAFFIC: SpotContributorType
FMDN_CONTRIBUTOR_ALL_LOCATIONS: SpotContributorType
FMDN_HIGH_TRAFFIC: SpotContributorType
FMDN_ALL_LOCATIONS: SpotContributorType
DEVICE_COMPONENT_UNSPECIFIED: DeviceComponent
DEVICE_COMPONENT_RIGHT: DeviceComponent
DEVICE_COMPONENT_LEFT: DeviceComponent
DEVICE_COMPONENT_CASE: DeviceComponent
IDENTIFIER_UNKNOWN: IdentifierInformationType
IDENTIFIER_ANDROID: IdentifierInformationType
IDENTIFIER_SPOT: IdentifierInformationType
DEVICE_TYPE_UNKNOWN: SpotDeviceType
DEVICE_TYPE_BEACON: SpotDeviceType
DEVICE_TYPE_HEADPHONES: SpotDeviceType
DEVICE_TYPE_KEYS: SpotDeviceType
DEVICE_TYPE_WATCH: SpotDeviceType
DEVICE_TYPE_WALLET: SpotDeviceType
DEVICE_TYPE_BAG: SpotDeviceType
DEVICE_TYPE_LAPTOP: SpotDeviceType
DEVICE_TYPE_CAR: SpotDeviceType
DEVICE_TYPE_REMOTE_CONTROL: SpotDeviceType
DEVICE_TYPE_BADGE: SpotDeviceType
DEVICE_TYPE_BIKE: SpotDeviceType
DEVICE_TYPE_CAMERA: SpotDeviceType
DEVICE_TYPE_CAT: SpotDeviceType
DEVICE_TYPE_CHARGER: SpotDeviceType
DEVICE_TYPE_CLOTHING: SpotDeviceType
DEVICE_TYPE_DOG: SpotDeviceType
DEVICE_TYPE_NOTEBOOK: SpotDeviceType
DEVICE_TYPE_PASSPORT: SpotDeviceType
DEVICE_TYPE_PHONE: SpotDeviceType
DEVICE_TYPE_SPEAKER: SpotDeviceType
DEVICE_TYPE_TABLET: SpotDeviceType
DEVICE_TYPE_TOY: SpotDeviceType
DEVICE_TYPE_UMBRELLA: SpotDeviceType
DEVICE_TYPE_STYLUS: SpotDeviceType
DEVICE_TYPE_EARBUDS: SpotDeviceType


class GetEidInfoForE2eeDevicesResponse(_message.Message):
    __slots__ = ("encryptedOwnerKeyAndMetadata",)
    ENCRYPTEDOWNERKEYANDMETADATA_FIELD_NUMBER: _ClassVar[int]
    encryptedOwnerKeyAndMetadata: EncryptedOwnerKeyAndMetadata

    def __init__(self, encryptedOwnerKeyAndMetadata: EncryptedOwnerKeyAndMetadata | _Mapping | None = ...) -> None: ...


class EncryptedOwnerKeyAndMetadata(_message.Message):
    __slots__ = ("encryptedOwnerKey", "ownerKeyVersion", "securityDomain")
    ENCRYPTEDOWNERKEY_FIELD_NUMBER: _ClassVar[int]
    OWNERKEYVERSION_FIELD_NUMBER: _ClassVar[int]
    SECURITYDOMAIN_FIELD_NUMBER: _ClassVar[int]
    encryptedOwnerKey: bytes
    ownerKeyVersion: int
    securityDomain: str

    def __init__(self, encryptedOwnerKey: bytes | None = ..., ownerKeyVersion: int | None = ...,
                 securityDomain: str | None = ...) -> None: ...


class DevicesList(_message.Message):
    __slots__ = ("deviceMetadata",)
    DEVICEMETADATA_FIELD_NUMBER: _ClassVar[int]
    deviceMetadata: _containers.RepeatedCompositeFieldContainer[DeviceMetadata]

    def __init__(self, deviceMetadata: _Iterable[DeviceMetadata | _Mapping] | None = ...) -> None: ...


class DevicesListRequest(_message.Message):
    __slots__ = ("deviceListRequestPayload",)
    DEVICELISTREQUESTPAYLOAD_FIELD_NUMBER: _ClassVar[int]
    deviceListRequestPayload: DevicesListRequestPayload

    def __init__(self,
                 deviceListRequestPayload: DevicesListRequestPayload | _Mapping | None = ...) -> None: ...


class DevicesListRequestPayload(_message.Message):
    __slots__ = ("id", "type")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    type: DeviceType
    id: str

    def __init__(self, type: DeviceType | str | None = ..., id: str | None = ...) -> None: ...


class ExecuteActionRequest(_message.Message):
    __slots__ = ("action", "requestMetadata", "scope")
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    REQUESTMETADATA_FIELD_NUMBER: _ClassVar[int]
    scope: ExecuteActionScope
    action: ExecuteActionType
    requestMetadata: ExecuteActionRequestMetadata

    def __init__(self, scope: ExecuteActionScope | _Mapping | None = ...,
                 action: ExecuteActionType | _Mapping | None = ...,
                 requestMetadata: ExecuteActionRequestMetadata | _Mapping | None = ...) -> None: ...


class ExecuteActionRequestMetadata(_message.Message):
    __slots__ = ("fmdClientUuid", "gcmRegistrationId", "requestUuid", "type", "unknown")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    REQUESTUUID_FIELD_NUMBER: _ClassVar[int]
    FMDCLIENTUUID_FIELD_NUMBER: _ClassVar[int]
    GCMREGISTRATIONID_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_FIELD_NUMBER: _ClassVar[int]
    type: DeviceType
    requestUuid: str
    fmdClientUuid: str
    gcmRegistrationId: GcmCloudMessagingIdProtobuf
    unknown: bool

    def __init__(self, type: DeviceType | str | None = ..., requestUuid: str | None = ...,
                 fmdClientUuid: str | None = ...,
                 gcmRegistrationId: GcmCloudMessagingIdProtobuf | _Mapping | None = ...,
                 unknown: bool = ...) -> None: ...


class GcmCloudMessagingIdProtobuf(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str

    def __init__(self, id: str | None = ...) -> None: ...


class ExecuteActionType(_message.Message):
    __slots__ = ("locateTracker", "startSound", "stopSound")
    LOCATETRACKER_FIELD_NUMBER: _ClassVar[int]
    STARTSOUND_FIELD_NUMBER: _ClassVar[int]
    STOPSOUND_FIELD_NUMBER: _ClassVar[int]
    locateTracker: ExecuteActionLocateTrackerType
    startSound: ExecuteActionSoundType
    stopSound: ExecuteActionSoundType

    def __init__(self, locateTracker: ExecuteActionLocateTrackerType | _Mapping | None = ...,
                 startSound: ExecuteActionSoundType | _Mapping | None = ...,
                 stopSound: ExecuteActionSoundType | _Mapping | None = ...) -> None: ...


class ExecuteActionLocateTrackerType(_message.Message):
    __slots__ = ("contributorType", "lastHighTrafficEnablingTime")
    LASTHIGHTRAFFICENABLINGTIME_FIELD_NUMBER: _ClassVar[int]
    CONTRIBUTORTYPE_FIELD_NUMBER: _ClassVar[int]
    lastHighTrafficEnablingTime: _common_pb2.Time
    contributorType: SpotContributorType

    def __init__(self, lastHighTrafficEnablingTime: _common_pb2.Time | _Mapping | None = ...,
                 contributorType: SpotContributorType | str | None = ...) -> None: ...


class ExecuteActionSoundType(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: DeviceComponent

    def __init__(self, component: DeviceComponent | str | None = ...) -> None: ...


class ExecuteActionScope(_message.Message):
    __slots__ = ("device", "type")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    type: DeviceType
    device: ExecuteActionDeviceIdentifier

    def __init__(self, type: DeviceType | str | None = ...,
                 device: ExecuteActionDeviceIdentifier | _Mapping | None = ...) -> None: ...


class ExecuteActionDeviceIdentifier(_message.Message):
    __slots__ = ("canonicId",)
    CANONICID_FIELD_NUMBER: _ClassVar[int]
    canonicId: CanonicId

    def __init__(self, canonicId: CanonicId | _Mapping | None = ...) -> None: ...


class DeviceUpdate(_message.Message):
    __slots__ = ("deviceMetadata", "fcmMetadata", "requestMetadata")
    FCMMETADATA_FIELD_NUMBER: _ClassVar[int]
    DEVICEMETADATA_FIELD_NUMBER: _ClassVar[int]
    REQUESTMETADATA_FIELD_NUMBER: _ClassVar[int]
    fcmMetadata: ExecuteActionRequestMetadata
    deviceMetadata: DeviceMetadata
    requestMetadata: RequestMetadata

    def __init__(self, fcmMetadata: ExecuteActionRequestMetadata | _Mapping | None = ...,
                 deviceMetadata: DeviceMetadata | _Mapping | None = ...,
                 requestMetadata: RequestMetadata | _Mapping | None = ...) -> None: ...


class DeviceMetadata(_message.Message):
    __slots__ = ("identifierInformation", "imageInformation", "information", "userDefinedDeviceName")
    IDENTIFIERINFORMATION_FIELD_NUMBER: _ClassVar[int]
    INFORMATION_FIELD_NUMBER: _ClassVar[int]
    USERDEFINEDDEVICENAME_FIELD_NUMBER: _ClassVar[int]
    IMAGEINFORMATION_FIELD_NUMBER: _ClassVar[int]
    identifierInformation: IdentitfierInformation
    information: DeviceInformation
    userDefinedDeviceName: str
    imageInformation: ImageInformation

    def __init__(self, identifierInformation: IdentitfierInformation | _Mapping | None = ...,
                 information: DeviceInformation | _Mapping | None = ...,
                 userDefinedDeviceName: str | None = ...,
                 imageInformation: ImageInformation | _Mapping | None = ...) -> None: ...


class ImageInformation(_message.Message):
    __slots__ = ("imageUrl",)
    IMAGEURL_FIELD_NUMBER: _ClassVar[int]
    imageUrl: str

    def __init__(self, imageUrl: str | None = ...) -> None: ...


class IdentitfierInformation(_message.Message):
    __slots__ = ("canonicIds", "phoneInformation", "type")
    PHONEINFORMATION_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    CANONICIDS_FIELD_NUMBER: _ClassVar[int]
    phoneInformation: PhoneInformation
    type: IdentifierInformationType
    canonicIds: CanonicIds

    def __init__(self, phoneInformation: PhoneInformation | _Mapping | None = ...,
                 type: IdentifierInformationType | str | None = ...,
                 canonicIds: CanonicIds | _Mapping | None = ...) -> None: ...


class PhoneInformation(_message.Message):
    __slots__ = ("canonicIds",)
    CANONICIDS_FIELD_NUMBER: _ClassVar[int]
    canonicIds: CanonicIds

    def __init__(self, canonicIds: CanonicIds | _Mapping | None = ...) -> None: ...


class CanonicIds(_message.Message):
    __slots__ = ("canonicId",)
    CANONICID_FIELD_NUMBER: _ClassVar[int]
    canonicId: _containers.RepeatedCompositeFieldContainer[CanonicId]

    def __init__(self, canonicId: _Iterable[CanonicId | _Mapping] | None = ...) -> None: ...


class CanonicId(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str

    def __init__(self, id: str | None = ...) -> None: ...


class DeviceInformation(_message.Message):
    __slots__ = ("accessInformation", "deviceRegistration", "locationInformation")
    DEVICEREGISTRATION_FIELD_NUMBER: _ClassVar[int]
    LOCATIONINFORMATION_FIELD_NUMBER: _ClassVar[int]
    ACCESSINFORMATION_FIELD_NUMBER: _ClassVar[int]
    deviceRegistration: DeviceRegistration
    locationInformation: LocationInformation
    accessInformation: _containers.RepeatedCompositeFieldContainer[AccessInformation]

    def __init__(self, deviceRegistration: DeviceRegistration | _Mapping | None = ...,
                 locationInformation: LocationInformation | _Mapping | None = ...,
                 accessInformation: _Iterable[AccessInformation | _Mapping] | None = ...) -> None: ...


class DeviceTypeInformation(_message.Message):
    __slots__ = ("deviceType",)
    DEVICETYPE_FIELD_NUMBER: _ClassVar[int]
    deviceType: SpotDeviceType

    def __init__(self, deviceType: SpotDeviceType | str | None = ...) -> None: ...


class DeviceRegistration(_message.Message):
    __slots__ = (
        "deviceTypeInformation",
        "encryptedUserSecrets",
        "fastPairModelId",
        "manufacturer",
        "model",
        "pairDate",
    )
    DEVICETYPEINFORMATION_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTEDUSERSECRETS_FIELD_NUMBER: _ClassVar[int]
    MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
    FASTPAIRMODELID_FIELD_NUMBER: _ClassVar[int]
    PAIRDATE_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    deviceTypeInformation: DeviceTypeInformation
    encryptedUserSecrets: EncryptedUserSecrets
    manufacturer: str
    fastPairModelId: str
    pairDate: int
    model: str

    def __init__(self, deviceTypeInformation: DeviceTypeInformation | _Mapping | None = ...,
                 encryptedUserSecrets: EncryptedUserSecrets | _Mapping | None = ...,
                 manufacturer: str | None = ..., fastPairModelId: str | None = ...,
                 pairDate: int | None = ..., model: str | None = ...) -> None: ...


class EncryptedUserSecrets(_message.Message):
    __slots__ = (
        "creationDate",
        "encryptedAccountKey",
        "encryptedIdentityKey",
        "encryptedSha256AccountKeyPublicAddress",
        "ownerKeyVersion",
    )
    ENCRYPTEDIDENTITYKEY_FIELD_NUMBER: _ClassVar[int]
    OWNERKEYVERSION_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTEDACCOUNTKEY_FIELD_NUMBER: _ClassVar[int]
    CREATIONDATE_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTEDSHA256ACCOUNTKEYPUBLICADDRESS_FIELD_NUMBER: _ClassVar[int]
    encryptedIdentityKey: bytes
    ownerKeyVersion: int
    encryptedAccountKey: bytes
    creationDate: _common_pb2.Time
    encryptedSha256AccountKeyPublicAddress: bytes

    def __init__(self, encryptedIdentityKey: bytes | None = ..., ownerKeyVersion: int | None = ...,
                 encryptedAccountKey: bytes | None = ...,
                 creationDate: _common_pb2.Time | _Mapping | None = ...,
                 encryptedSha256AccountKeyPublicAddress: bytes | None = ...) -> None: ...


class LocationInformation(_message.Message):
    __slots__ = ("reports",)
    REPORTS_FIELD_NUMBER: _ClassVar[int]
    reports: LocationsAndTimestampsWrapper

    def __init__(self, reports: LocationsAndTimestampsWrapper | _Mapping | None = ...) -> None: ...


class LocationsAndTimestampsWrapper(_message.Message):
    __slots__ = ("recentLocationAndNetworkLocations",)
    RECENTLOCATIONANDNETWORKLOCATIONS_FIELD_NUMBER: _ClassVar[int]
    recentLocationAndNetworkLocations: RecentLocationAndNetworkLocations

    def __init__(self, recentLocationAndNetworkLocations: RecentLocationAndNetworkLocations | _Mapping | None = ...) -> None: ...


class RecentLocationAndNetworkLocations(_message.Message):
    __slots__ = (
        "minLocationsNeededForAggregation",
        "networkLocationTimestamps",
        "networkLocations",
        "recentLocation",
        "recentLocationTimestamp",
    )
    RECENTLOCATION_FIELD_NUMBER: _ClassVar[int]
    RECENTLOCATIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    NETWORKLOCATIONS_FIELD_NUMBER: _ClassVar[int]
    NETWORKLOCATIONTIMESTAMPS_FIELD_NUMBER: _ClassVar[int]
    MINLOCATIONSNEEDEDFORAGGREGATION_FIELD_NUMBER: _ClassVar[int]
    recentLocation: _common_pb2.LocationReport
    recentLocationTimestamp: _common_pb2.Time
    networkLocations: _containers.RepeatedCompositeFieldContainer[_common_pb2.LocationReport]
    networkLocationTimestamps: _containers.RepeatedCompositeFieldContainer[_common_pb2.Time]
    minLocationsNeededForAggregation: int

    def __init__(self, recentLocation: _common_pb2.LocationReport | _Mapping | None = ...,
                 recentLocationTimestamp: _common_pb2.Time | _Mapping | None = ...,
                 networkLocations: _Iterable[_common_pb2.LocationReport | _Mapping] | None = ...,
                 networkLocationTimestamps: _Iterable[_common_pb2.Time | _Mapping] | None = ...,
                 minLocationsNeededForAggregation: int | None = ...) -> None: ...


class AccessInformation(_message.Message):
    __slots__ = ("email", "hasAccess", "isOwner", "thisAccount")
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    HASACCESS_FIELD_NUMBER: _ClassVar[int]
    ISOWNER_FIELD_NUMBER: _ClassVar[int]
    THISACCOUNT_FIELD_NUMBER: _ClassVar[int]
    email: str
    hasAccess: bool
    isOwner: bool
    thisAccount: bool

    def __init__(self, email: str | None = ..., hasAccess: bool = ..., isOwner: bool = ...,
                 thisAccount: bool = ...) -> None: ...


class RequestMetadata(_message.Message):
    __slots__ = ("responseTime",)
    RESPONSETIME_FIELD_NUMBER: _ClassVar[int]
    responseTime: _common_pb2.Time

    def __init__(self, responseTime: _common_pb2.Time | _Mapping | None = ...) -> None: ...


class EncryptionUnlockRequestExtras(_message.Message):
    __slots__ = ("operation", "securityDomain", "sessionId")
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SECURITYDOMAIN_FIELD_NUMBER: _ClassVar[int]
    SESSIONID_FIELD_NUMBER: _ClassVar[int]
    operation: int
    securityDomain: SecurityDomain
    sessionId: str

    def __init__(self, operation: int | None = ...,
                 securityDomain: SecurityDomain | _Mapping | None = ...,
                 sessionId: str | None = ...) -> None: ...


class SecurityDomain(_message.Message):
    __slots__ = ("name", "unknown")
    NAME_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_FIELD_NUMBER: _ClassVar[int]
    name: str
    unknown: int

    def __init__(self, name: str | None = ..., unknown: int | None = ...) -> None: ...


class Location(_message.Message):
    __slots__ = ("altitude", "latitude", "longitude")
    LATITUDE_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_FIELD_NUMBER: _ClassVar[int]
    latitude: int
    longitude: int
    altitude: int

    def __init__(self, latitude: int | None = ..., longitude: int | None = ...,
                 altitude: int | None = ...) -> None: ...


class RegisterBleDeviceRequest(_message.Message):
    __slots__ = (
        "capabilities",
        "description",
        "e2eePublicKeyRegistration",
        "fastPairModelId",
        "manufacturerName",
        "modelName",
        "recoveryKey",
        "ringKey",
        "unwantedTrackingKey",
    )
    FASTPAIRMODELID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    E2EEPUBLICKEYREGISTRATION_FIELD_NUMBER: _ClassVar[int]
    MANUFACTURERNAME_FIELD_NUMBER: _ClassVar[int]
    RINGKEY_FIELD_NUMBER: _ClassVar[int]
    RECOVERYKEY_FIELD_NUMBER: _ClassVar[int]
    UNWANTEDTRACKINGKEY_FIELD_NUMBER: _ClassVar[int]
    MODELNAME_FIELD_NUMBER: _ClassVar[int]
    fastPairModelId: str
    description: DeviceDescription
    capabilities: DeviceCapabilities
    e2eePublicKeyRegistration: E2EEPublicKeyRegistration
    manufacturerName: str
    ringKey: bytes
    recoveryKey: bytes
    unwantedTrackingKey: bytes
    modelName: str

    def __init__(self, fastPairModelId: str | None = ...,
                 description: DeviceDescription | _Mapping | None = ...,
                 capabilities: DeviceCapabilities | _Mapping | None = ...,
                 e2eePublicKeyRegistration: E2EEPublicKeyRegistration | _Mapping | None = ...,
                 manufacturerName: str | None = ..., ringKey: bytes | None = ...,
                 recoveryKey: bytes | None = ..., unwantedTrackingKey: bytes | None = ...,
                 modelName: str | None = ...) -> None: ...


class E2EEPublicKeyRegistration(_message.Message):
    __slots__ = ("encryptedUserSecrets", "pairingDate", "publicKeyIdList", "rotationExponent")
    ROTATIONEXPONENT_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTEDUSERSECRETS_FIELD_NUMBER: _ClassVar[int]
    PUBLICKEYIDLIST_FIELD_NUMBER: _ClassVar[int]
    PAIRINGDATE_FIELD_NUMBER: _ClassVar[int]
    rotationExponent: int
    encryptedUserSecrets: EncryptedUserSecrets
    publicKeyIdList: PublicKeyIdList
    pairingDate: int

    def __init__(self, rotationExponent: int | None = ...,
                 encryptedUserSecrets: EncryptedUserSecrets | _Mapping | None = ...,
                 publicKeyIdList: PublicKeyIdList | _Mapping | None = ...,
                 pairingDate: int | None = ...) -> None: ...


class PublicKeyIdList(_message.Message):
    __slots__ = ("publicKeyIdInfo",)

    class PublicKeyIdInfo(_message.Message):
        __slots__ = ("publicKeyId", "timestamp", "trackableComponent")
        TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
        PUBLICKEYID_FIELD_NUMBER: _ClassVar[int]
        TRACKABLECOMPONENT_FIELD_NUMBER: _ClassVar[int]
        timestamp: _common_pb2.Time
        publicKeyId: TruncatedEID
        trackableComponent: int

        def __init__(self, timestamp: _common_pb2.Time | _Mapping | None = ...,
                     publicKeyId: TruncatedEID | _Mapping | None = ...,
                     trackableComponent: int | None = ...) -> None: ...

    PUBLICKEYIDINFO_FIELD_NUMBER: _ClassVar[int]
    publicKeyIdInfo: _containers.RepeatedCompositeFieldContainer[PublicKeyIdList.PublicKeyIdInfo]

    def __init__(self, publicKeyIdInfo: _Iterable[PublicKeyIdList.PublicKeyIdInfo | _Mapping] | None = ...) -> None: ...


class TruncatedEID(_message.Message):
    __slots__ = ("truncatedEid",)
    TRUNCATEDEID_FIELD_NUMBER: _ClassVar[int]
    truncatedEid: bytes

    def __init__(self, truncatedEid: bytes | None = ...) -> None: ...


class UploadPrecomputedPublicKeyIdsRequest(_message.Message):
    __slots__ = ("deviceEids",)

    class DevicePublicKeyIds(_message.Message):
        __slots__ = ("canonicId", "clientList", "pairDate")
        CANONICID_FIELD_NUMBER: _ClassVar[int]
        CLIENTLIST_FIELD_NUMBER: _ClassVar[int]
        PAIRDATE_FIELD_NUMBER: _ClassVar[int]
        canonicId: CanonicId
        clientList: PublicKeyIdList
        pairDate: int

        def __init__(self, canonicId: CanonicId | _Mapping | None = ...,
                     clientList: PublicKeyIdList | _Mapping | None = ...,
                     pairDate: int | None = ...) -> None: ...

    DEVICEEIDS_FIELD_NUMBER: _ClassVar[int]
    deviceEids: _containers.RepeatedCompositeFieldContainer[UploadPrecomputedPublicKeyIdsRequest.DevicePublicKeyIds]

    def __init__(self, deviceEids: _Iterable[UploadPrecomputedPublicKeyIdsRequest.DevicePublicKeyIds | _Mapping] | None = ...) -> None: ...


class DeviceCapabilities(_message.Message):
    __slots__ = ("capableComponents", "isAdvertising", "trackableComponents")
    ISADVERTISING_FIELD_NUMBER: _ClassVar[int]
    CAPABLECOMPONENTS_FIELD_NUMBER: _ClassVar[int]
    TRACKABLECOMPONENTS_FIELD_NUMBER: _ClassVar[int]
    isAdvertising: bool
    capableComponents: int
    trackableComponents: int

    def __init__(self, isAdvertising: bool = ..., capableComponents: int | None = ...,
                 trackableComponents: int | None = ...) -> None: ...


class DeviceDescription(_message.Message):
    __slots__ = ("deviceComponentsInformation", "deviceType", "userDefinedName")
    USERDEFINEDNAME_FIELD_NUMBER: _ClassVar[int]
    DEVICETYPE_FIELD_NUMBER: _ClassVar[int]
    DEVICECOMPONENTSINFORMATION_FIELD_NUMBER: _ClassVar[int]
    userDefinedName: str
    deviceType: SpotDeviceType
    deviceComponentsInformation: _containers.RepeatedCompositeFieldContainer[DeviceComponentInformation]

    def __init__(self, userDefinedName: str | None = ..., deviceType: SpotDeviceType | str | None = ...,
                 deviceComponentsInformation: _Iterable[DeviceComponentInformation | _Mapping] | None = ...) -> None: ...


class DeviceComponentInformation(_message.Message):
    __slots__ = ("imageUrl",)
    IMAGEURL_FIELD_NUMBER: _ClassVar[int]
    imageUrl: str

    def __init__(self, imageUrl: str | None = ...) -> None: ...
