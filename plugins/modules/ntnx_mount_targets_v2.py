#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_mount_targets_v2
short_description: Create, Update, Delete mount targets (shares) on a Nutanix file server
version_added: "2.7.0"
description:
    - Create, update, and delete a mount target (share) on a Nutanix file server using Prism Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create a Mount Target) -
      Required Roles: CSI System, File Server Share Admin, Files Admin, Prism Admin, Super Admin
    - >-
      B(Update a Mount Target) -
      Required Roles: CSI System, File Server Share Admin, Files Admin, Prism Admin, Super Admin
    - >-
      B(Delete a Mount Target) -
      Required Roles: CSI System, Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will create the mount target.
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will update the mount target.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will delete the mount target.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The external ID of the mount target.
            - Required for update and delete operations.
        type: str
    file_server_ext_id:
        description:
            - The external ID of the file server that owns this mount target.
        type: str
        required: true
    name:
        description:
            - Mount target name.
            - Required for create operation.
        type: str
    description:
        description:
            - Mount target description.
        type: str
    snapshot_policy_ext_id:
        description:
            - Snapshot policy external ID.
        type: str
    max_size_gb:
        description:
            - Maximum size of mount target in GiB.
        type: int
    type:
        description:
            - Supported mount target types.
        type: str
        choices:
            - HOMES
            - GENERAL
            - DISTRIBUTED
            - STANDARD
    path:
        description:
            - Path of the nested mount target.
        type: str
    connected_mount_target_path:
        description:
            - The Connected Shares feature allows you to connect an empty folder, called a junction folder, in one share to another share.
            - This allows you to share content from any part of a share's directory.
            - When creating a connected share, this is the path of the junction folder.
        type: str
    is_compression_enabled:
        description:
            - Flag to enable compression.
        type: bool
    blocked_file_extensions:
        description:
            - List of blocked file extensions.
        type: list
        elements: str
    protocol:
        description:
            - Protocol type of the mount target.
        type: str
        choices:
            - SMB
            - NFS
            - NONE
            - INCOMPATIBLE
    secondary_protocol:
        description:
            - List of secondary protocol types for the mount target.
        type: list
        elements: str
        choices:
            - SMB
            - NFS
            - NONE
            - INCOMPATIBLE
    is_previous_version_enabled:
        description:
            - Flag to enable windows previous version.
        type: bool
    smb_properties:
        description:
            - SMB properties of mount target.
        type: dict
        suboptions:
            is_access_based_enumeration_enabled:
                description:
                    - Flag to enable access based enumeration.
                type: bool
            is_smb3_encryption_enabled:
                description:
                    - Flag to enable SMB3 encryption.
                type: bool
            is_ca_enabled:
                description:
                    - Flag to enable continuous availability feature for SMB mount targets.
                type: bool
            share_acl:
                description:
                    - Access control list (ACL) for SMB share.
                type: list
                elements: dict
                suboptions:
                    user_or_group_name:
                        description:
                            - User or group name for share permission.
                        type: str
                        required: true
                    permission_type:
                        description:
                            - Permission type for SMB share access control entry (ACE).
                        type: str
                        required: true
                        choices:
                            - ALLOW
                            - DENY
                    access_type:
                        description:
                            - Access type of the mount target.
                        type: str
                        required: true
                        choices:
                            - READ
                            - CHANGE
                            - FULL_CONTROL
    nfs_properties:
        description:
            - NFS properties of mount target.
        type: dict
        suboptions:
            authentication_type:
                description:
                    - Authentication type of the mount target.
                type: str
                choices:
                    - KERBEROS5
                    - NONE
                    - SYSTEM
                    - KERBEROS5P
                    - KERBEROS5I
            anonymous_identifier:
                description:
                    - Anonymous identifier of the mount target.
                type: dict
                suboptions:
                    uid:
                        description:
                            - User identifier. Default value of the user identifier is -2.
                        type: int
                    gid:
                        description:
                            - Group identifier. Default value of the group identifier is -2.
                        type: int
            squash_type:
                description:
                    - Squash type of the mount target.
                type: str
                choices:
                    - ROOT_SQUASH
                    - ALL_SQUASH
                    - NONE
            access_type:
                description:
                    - Default access type of the mount target.
                type: str
                choices:
                    - READ_WRITE
                    - READ_ONLY
                    - NO_ACCESS
            client_exceptions:
                description:
                    - Access exception client list of the mount target.
                type: list
                elements: dict
                suboptions:
                    access_type:
                        description:
                            - Access type of the mount target.
                        type: str
                        choices:
                            - READ_WRITE
                            - READ_ONLY
                            - NO_ACCESS
                    squash_type:
                        description:
                            - Squash type of the mount target.
                        type: str
                        choices:
                            - ROOT_SQUASH
                            - ALL_SQUASH
                            - NONE
                    clients:
                        description:
                            - Comma-separated client list.
                        type: str
            is_v4_acl_enabled:
                description:
                    - This flag represents if the mount target is using V4 ACLs. If set to true, the mount target is using V4 ACLs.
                    - For nested mount targets, this value is always inherited from the parent mount target and cannot be set independently.
                    - Connected mount targets do not inherit this value and can have an independent V4 ACL configuration.
                type: bool
            tls_type:
                description:
                    - TLS type for the NFS mount target.
                type: str
                choices:
                    - NONE
                    - TLS
                    - MTLS
    multi_protocol_properties:
        description:
            - Properties for multiprotocol supported mount target.
        type: dict
        suboptions:
            is_case_sensitive_namespace_enabled:
                description:
                    - Flag to enable case sensitive namespace.
                type: bool
            is_symlink_creation_enabled:
                description:
                    - Flag to enable symlink creation.
                type: bool
            is_simultaneous_access_enabled:
                description:
                    - Flag to enable simultaneous access to same files across protocols.
                type: bool
    blocked_clients:
        description:
            - Blocked clients due to read-only, no access or read-write access.
        type: dict
        suboptions:
            ro_access_filters:
                description:
                    - List of clients with read only access.
                type: list
                elements: dict
                suboptions: &client_blocking_filter_suboptions
                    vendor_name:
                        description:
                            - Vendor name of the partner server. For partner type ANTIVIRUS, vendor name denotes the icapServiceName.
                        type: str
                    ip_list:
                        description:
                            - IP address list.
                        type: list
                        elements: dict
                        suboptions:
                            ipv4:
                                description:
                                    - The IPv4 address of the host.
                                type: dict
                                suboptions:
                                    value:
                                        description:
                                            - The IPv4 address of the host.
                                        type: str
                                        required: true
                                    prefix_length:
                                        description:
                                            - The prefix length of the network to which this host IPv4 address belongs.
                                        type: int
                            ipv6:
                                description:
                                    - The IPv6 address of the host.
                                type: dict
                                suboptions:
                                    value:
                                        description:
                                            - The IPv6 address of the host.
                                        type: str
                                        required: true
                                    prefix_length:
                                        description:
                                            - The prefix length of the network to which this host IPv6 address belongs.
                                        type: int
                    sid_list:
                        description:
                            - List of SIDs (Security Identifier).
                        type: list
                        elements: str
                    uid_list:
                        description:
                            - List of UIDs (User Identifier).
                        type: list
                        elements: int
                    gid_list:
                        description:
                            - List of GIDs (Group Identifier).
                        type: list
                        elements: int
                    is_all_ips_blocked:
                        description:
                            - Block all IP addresses.
                        type: bool
            no_access_filters:
                description:
                    - List of clients with no access.
                type: list
                elements: dict
                suboptions: *client_blocking_filter_suboptions
            rw_access_filters:
                description:
                    - List of clients with read-write access. This filter is only applicable for mount target.
                type: list
                elements: dict
                suboptions: *client_blocking_filter_suboptions
    is_long_name_enabled:
        description:
            - Enable long name support.
        type: bool
    worm_spec:
        description:
            - WORM share details.
        type: dict
        suboptions:
            worm_type:
                description:
                    - WORM type for share.
                type: str
                choices:
                    - SHARE_LEVEL
                    - DISABLED
            cooloff_interval_seconds:
                description:
                    - Cooloff interval in seconds for WORM share.
                type: int
            retention_period_seconds:
                description:
                    - Retention period in seconds for WORM share.
                type: int
    workload_type:
        description:
            - Workload type of mount target.
        type: str
        choices:
            - UNDEFINED
            - RANDOM
            - DEFAULT
            - SEQUENTIAL
    is_snapshot_paused:
        description:
            - Pause snapshot operations on share.
        type: bool
    is_tiering_enabled:
        description:
            - This flag represents if the tiering is enabled on the mount target.
        type: bool
    is_read_only:
        description:
            - This flag represents if the mount target is in read only mode.
        type: bool
    current_offline_bytes:
        description:
            - Number of bytes tiered on share but less reliable than onPremTieredBytes.
            - This is enabled for both files based and datalens based tiering.
        type: int
    is_marked_for_deletion:
        description:
            - This flag represents if the mount target is marked for deletion.
            - If set to true, no further actions allowed on this mount target.
        type: bool
extends_documentation_fragment:
    - nutanix.ncp.ntnx_credentials
    - nutanix.ncp.ntnx_operations_v2
    - nutanix.ncp.ntnx_logger
    - nutanix.ncp.ntnx_proxy_v2
author:
    - Abhinav Bansal (@abhinavbansal29)
    - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Create a mount target (share) on a file server
  nutanix.ncp.ntnx_mount_targets_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "e1b2c3d4-0000-1111-2222-333344445555"
    name: "ansible-share"
    description: "Mount target created by Ansible"
    type: "GENERAL"
    protocol: "NFS"
    max_size_gb: 100
    nfs_properties:
      squash_type: "ROOT_SQUASH"
      access_type: "READ_WRITE"
  register: result

- name: Update a mount target
  nutanix.ncp.ntnx_mount_targets_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "e1b2c3d4-0000-1111-2222-333344445555"
    ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
    name: "ansible-share"
    description: "Mount target updated by Ansible"
    max_size_gb: 200
  register: result

- name: Delete a mount target
  nutanix.ncp.ntnx_mount_targets_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    file_server_ext_id: "e1b2c3d4-0000-1111-2222-333344445555"
    ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting mount target.
        - If C(wait) is true and the operation is Create or Update, it will contain the mount target details.
        - If C(wait) is false or the operation is Delete, it will contain the task details.
    returned: always
    type: dict
    sample:
        {
            "name": "ansible-share",
            "description": "Mount target created by Ansible",
            "ext_id": "9c1e537d-6777-4c22-5d41-ddd0c3337aa9",
            "file_server_ext_id": "e1b2c3d4-0000-1111-2222-333344445555",
            "type": "GENERAL",
            "protocol": "NFS",
            "max_size_gb": 100,
            "state": "ONLINE",
            "is_compression_enabled": true,
            "nfs_properties": {
                "access_type": "READ_WRITE",
                "squash_type": "ROOT_SQUASH"
            }
        }
task_ext_id:
    description:
        - The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
ext_id:
    description:
        - The external ID of the mount target.
    returned: always
    type: str
    sample: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: true
skipped:
    description: This indicates whether the task was skipped
    returned: when module is idempotent
    type: bool
    sample: false
error:
    description: This indicates the error message if any error occurred
    returned: When an error occurs
    type: str
failed:
    description: This indicates whether the task failed
    returned: always
    type: bool
    sample: false
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error, module is idempotent or check mode (in delete operation)
    type: str
    sample: "Api Exception raised while creating mount target"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_etag,
    get_mount_targets_api_instance,
)
from ..module_utils.v4.files.helpers import get_mount_target  # noqa: E402
from ..module_utils.v4.prism.tasks import (  # noqa: E402
    get_entity_ext_id_from_task,
    wait_for_completion,
)
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
    strip_read_only_fields,
    validate_required_params,
)

SDK_IMP_ERROR = None
try:
    import ntnx_files_py_client as files_sdk  # noqa: E402
except ImportError:
    from ..module_utils.v4.sdk_mock import mock_sdk as files_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")

# Server-populated / read-only attributes of the mount target entity that must
# not be sent back on an update request or compared during idempotency.
READ_ONLY_ATTRIBUTES = (
    "file_server_ext_id",
    "parent_mount_target_ext_id",
    "clone_parent_mount_target_ext_id",
    "status_type",
    "connected_mount_target_ext_id",
    "read_only_reasons",
    "no_access_reasons",
)


def get_module_spec():

    ipv4_address_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int"),
    )

    ipv6_address_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int"),
    )

    ip_address_spec = dict(
        ipv4=dict(type="dict", options=ipv4_address_spec, obj=files_sdk.IPv4Address),
        ipv6=dict(type="dict", options=ipv6_address_spec, obj=files_sdk.IPv6Address),
    )

    client_blocking_filter_spec = dict(
        vendor_name=dict(type="str"),
        ip_list=dict(
            type="list",
            elements="dict",
            options=ip_address_spec,
            obj=files_sdk.IPAddress,
        ),
        sid_list=dict(type="list", elements="str"),
        uid_list=dict(type="list", elements="int"),
        gid_list=dict(type="list", elements="int"),
        is_all_ips_blocked=dict(type="bool"),
    )

    blocked_clients_spec = dict(
        ro_access_filters=dict(
            type="list",
            elements="dict",
            options=client_blocking_filter_spec,
            obj=files_sdk.ClientBlockingFilter,
        ),
        no_access_filters=dict(
            type="list",
            elements="dict",
            options=client_blocking_filter_spec,
            obj=files_sdk.ClientBlockingFilter,
        ),
        rw_access_filters=dict(
            type="list",
            elements="dict",
            options=client_blocking_filter_spec,
            obj=files_sdk.ClientBlockingFilter,
        ),
    )

    share_acl_spec = dict(
        user_or_group_name=dict(type="str", required=True),
        permission_type=dict(
            type="str",
            required=True,
            choices=["ALLOW", "DENY"],
            obj=files_sdk.PermissionType,
        ),
        access_type=dict(
            type="str",
            required=True,
            choices=["READ", "CHANGE", "FULL_CONTROL"],
            obj=files_sdk.SMBAccessType,
        ),
    )

    smb_properties_spec = dict(
        is_access_based_enumeration_enabled=dict(type="bool"),
        is_smb3_encryption_enabled=dict(type="bool"),
        is_ca_enabled=dict(type="bool"),
        share_acl=dict(
            type="list",
            elements="dict",
            options=share_acl_spec,
            obj=files_sdk.SMBShareACE,
        ),
    )

    anonymous_identifier_spec = dict(
        uid=dict(type="int"),
        gid=dict(type="int"),
    )

    client_exception_spec = dict(
        access_type=dict(
            type="str",
            choices=["READ_WRITE", "READ_ONLY", "NO_ACCESS"],
            obj=files_sdk.AccessType,
        ),
        squash_type=dict(
            type="str",
            choices=["ROOT_SQUASH", "ALL_SQUASH", "NONE"],
            obj=files_sdk.SquashType,
        ),
        clients=dict(type="str"),
    )

    nfs_properties_spec = dict(
        authentication_type=dict(
            type="str",
            choices=["KERBEROS5", "NONE", "SYSTEM", "KERBEROS5P", "KERBEROS5I"],
            obj=files_sdk.FilesAuthenticationType,
        ),
        anonymous_identifier=dict(
            type="dict",
            options=anonymous_identifier_spec,
            obj=files_sdk.AnonymousIdentifier,
        ),
        squash_type=dict(
            type="str",
            choices=["ROOT_SQUASH", "ALL_SQUASH", "NONE"],
            obj=files_sdk.SquashType,
        ),
        access_type=dict(
            type="str",
            choices=["READ_WRITE", "READ_ONLY", "NO_ACCESS"],
            obj=files_sdk.AccessType,
        ),
        client_exceptions=dict(
            type="list",
            elements="dict",
            options=client_exception_spec,
            obj=files_sdk.ClientException,
        ),
        is_v4_acl_enabled=dict(type="bool"),
        tls_type=dict(
            type="str",
            choices=["NONE", "TLS", "MTLS"],
            obj=files_sdk.TlsType,
        ),
    )

    multi_protocol_properties_spec = dict(
        is_case_sensitive_namespace_enabled=dict(type="bool"),
        is_symlink_creation_enabled=dict(type="bool"),
        is_simultaneous_access_enabled=dict(type="bool"),
    )

    worm_spec = dict(
        worm_type=dict(
            type="str",
            choices=["SHARE_LEVEL", "DISABLED"],
            obj=files_sdk.WormType,
        ),
        cooloff_interval_seconds=dict(type="int"),
        retention_period_seconds=dict(type="int"),
    )

    module_args = dict(
        ext_id=dict(type="str"),
        file_server_ext_id=dict(type="str", required=True),
        name=dict(type="str"),
        description=dict(type="str"),
        snapshot_policy_ext_id=dict(type="str"),
        max_size_gb=dict(type="int"),
        type=dict(
            type="str",
            choices=["HOMES", "GENERAL", "DISTRIBUTED", "STANDARD"],
            obj=files_sdk.MountTargetType,
        ),
        path=dict(type="str"),
        connected_mount_target_path=dict(type="str"),
        is_compression_enabled=dict(type="bool"),
        blocked_file_extensions=dict(type="list", elements="str"),
        protocol=dict(
            type="str",
            choices=["SMB", "NFS", "NONE", "INCOMPATIBLE"],
            obj=files_sdk.MountTargetProtocolType,
        ),
        secondary_protocol=dict(
            type="list",
            elements="str",
            choices=["SMB", "NFS", "NONE", "INCOMPATIBLE"],
            obj=files_sdk.MountTargetProtocolType,
        ),
        is_previous_version_enabled=dict(type="bool"),
        smb_properties=dict(
            type="dict",
            options=smb_properties_spec,
            obj=files_sdk.SmbProtocolProperties,
        ),
        nfs_properties=dict(
            type="dict",
            options=nfs_properties_spec,
            obj=files_sdk.NfsProtocolProperties,
        ),
        multi_protocol_properties=dict(
            type="dict",
            options=multi_protocol_properties_spec,
            obj=files_sdk.MultiProtocolProperties,
        ),
        blocked_clients=dict(
            type="dict",
            options=blocked_clients_spec,
            obj=files_sdk.BlockedClient,
        ),
        is_long_name_enabled=dict(type="bool"),
        worm_spec=dict(type="dict", options=worm_spec, obj=files_sdk.WormSpec),
        workload_type=dict(
            type="str",
            choices=["UNDEFINED", "RANDOM", "DEFAULT", "SEQUENTIAL"],
            obj=files_sdk.MountTargetWorkloadType,
        ),
        is_snapshot_paused=dict(type="bool"),
        is_tiering_enabled=dict(type="bool"),
        is_read_only=dict(type="bool"),
        current_offline_bytes=dict(type="int"),
        is_marked_for_deletion=dict(type="bool"),
    )
    return module_args


def _build_body_attr(module):
    # file_server_ext_id is a path parameter, but it also collides with the
    # read-only MountTarget.file_server_ext_id model attribute. Exclude it (and
    # the ext_id path param) from the body so SpecGenerator does not set a
    # read-only field on the request model.
    attr = deepcopy(module.params)
    attr.pop("file_server_ext_id", None)
    attr.pop("ext_id", None)
    return attr


def create_mount_target(module, result, api_instance):
    validate_required_params(module, ["name"])
    file_server_ext_id = module.params.get("file_server_ext_id")
    sg = SpecGenerator(module)
    default_spec = files_sdk.MountTarget()
    spec, err = sg.generate_spec(obj=default_spec, attr=_build_body_attr(module))
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating create mount target spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_mount_target(
            fileServerExtId=file_server_ext_id, body=spec
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating mount target",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        ext_id = get_entity_ext_id_from_task(task_status)
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_mount_target(module, api_instance, file_server_ext_id, ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for mount target"
                ),
                msg="Failed to get entity ext_id from task for mount target",
            )
    result["changed"] = True


def check_mount_target_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    for field in READ_ONLY_ATTRIBUTES:
        old_spec.pop(field, None)
        update_spec.pop(field, None)
    return old_spec == update_spec


def update_mount_target(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id

    current_spec = get_mount_target(module, api_instance, file_server_ext_id, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating mount target", **result
        )
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(
        obj=deepcopy(current_spec), attr=_build_body_attr(module)
    )
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating update mount target spec", **result)

    strip_read_only_fields(update_spec, fields=READ_ONLY_ATTRIBUTES)

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_mount_target_idempotency(current_spec.to_dict(), update_spec.to_dict()):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.update_mount_target_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating mount target",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_mount_target(module, api_instance, file_server_ext_id, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_mount_target(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Mount target with ext_id:{0} will be deleted.".format(ext_id)
        return

    current_spec = get_mount_target(module, api_instance, file_server_ext_id, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting mount target", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_mount_target_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting mount target",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id, True)
        result["response"] = strip_internal_attributes(task_status.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
        required_if=[
            ("state", "absent", ("ext_id",)),
            ("state", "present", ("name", "ext_id"), True),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_files_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_mount_targets_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_mount_target(module, result, api_instance)
        else:
            create_mount_target(module, result, api_instance)
    else:
        delete_mount_target(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
