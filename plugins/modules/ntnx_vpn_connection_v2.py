#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_vpn_connection_v2
short_description: Create, Update, Delete VPN connections in Nutanix Prism Central
version_added: "2.7.0"
description:
  - This module allows you to create, update and delete VPN connections in Nutanix Prism Central.
  - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
      The required roles depend on the operation being performed.
    - >-
      B(Create a VPN connection) -
      Required Roles: Prism Admin, Super Admin
    - >-
      B(Update a VPN connection) -
      Required Roles: Prism Admin, Super Admin
    - >-
      B(Delete a VPN connection) -
      Required Roles: Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=networking)"
options:
  state:
    description:
      - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will be create VPN connection.
      - If C(state) is set to C(present) and C(ext_id) is provided then the operation will be update VPN connection.
      - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will be delete VPN connection.
    type: str
    required: false
    choices:
      - present
      - absent
    default: present
  ext_id:
    description:
      - The external ID of the VPN connection.
      - Required for update and delete operations.
    type: str
    required: false
  name:
    description:
      - VPN connection name.
      - Required for create operation.
    type: str
    required: false
  description:
    description:
      - VPN connection description.
    type: str
    required: false
  local_gateway_reference:
    description:
      - The local VPN gateway reference.
      - Required for create operation.
    type: str
    required: false
  remote_gateway_reference:
    description:
      - The remote VPN gateway reference.
      - Required for create operation.
    type: str
    required: false
  ipsec_config:
    description:
      - IPSec configuration.
      - Required for create operation.
    type: dict
    required: false
    suboptions:
      pre_shared_key:
        description:
          - Shared secret for authentication between gateway peers.
        type: str
        required: true
      local_vti_ip:
        description:
          - Local VTI IP address.
        type: dict
        required: false
        suboptions:
          ipv4:
            description:
              - IPv4 address.
            type: dict
            required: false
            suboptions:
              value:
                description:
                  - The IPv4 address value.
                type: str
                required: true
              prefix_length:
                description:
                  - Prefix length of the network.
                type: int
                required: false
                default: 32
          ipv6:
            description:
              - IPv6 address.
            type: dict
            required: false
            suboptions:
              value:
                description:
                  - The IPv6 address value.
                type: str
                required: true
              prefix_length:
                description:
                  - Prefix length of the network.
                type: int
                required: false
                default: 128
      remote_vti_ip:
        description:
          - Remote VTI IP address.
        type: dict
        required: false
        suboptions:
          ipv4:
            description:
              - IPv4 address.
            type: dict
            required: false
            suboptions:
              value:
                description:
                  - The IPv4 address value.
                type: str
                required: true
              prefix_length:
                description:
                  - Prefix length of the network.
                type: int
                required: false
                default: 32
          ipv6:
            description:
              - IPv6 address.
            type: dict
            required: false
            suboptions:
              value:
                description:
                  - The IPv6 address value.
                type: str
                required: true
              prefix_length:
                description:
                  - Prefix length of the network.
                type: int
                required: false
                default: 128
      local_authentication_id:
        description:
          - Local IKE authentication Id used for this connection.
        type: str
        required: false
      remote_authentication_id:
        description:
          - IKE authentication Id of the remote peer.
        type: str
        required: false
      ike_lifetime_secs:
        description:
          - IKE lifetime in seconds.
        type: int
        required: false
      ipsec_lifetime_secs:
        description:
          - IPSec lifetime in seconds.
        type: int
        required: false
      esp_pfs_dh_group_number:
        description:
          - Diffie-Hellman group value for Perfect Forward Secrecy.
        type: int
        required: false
      ike_encryption_algorithm:
        description:
          - IKE encryption algorithm.
        type: str
        required: false
        choices:
          - AES128
          - AES256
          - TRIPLE_DES
          - AES256GCM128
      ike_authentication_algorithm:
        description:
          - IKE authentication algorithm.
        type: str
        required: false
        choices:
          - MD5
          - SHA1
          - SHA256
          - SHA384
          - SHA512
      ipsec_encryption_algorithm:
        description:
          - IPSec encryption algorithm.
        type: str
        required: false
        choices:
          - AES128
          - AES256
          - TRIPLE_DES
          - AES256GCM128
      ipsec_authentication_algorithm:
        description:
          - IPSec authentication algorithm.
        type: str
        required: false
        choices:
          - MD5
          - SHA1
          - SHA256
          - SHA384
          - SHA512
  dpd_config:
    description:
      - Dead peer detection configuration.
    type: dict
    required: false
    suboptions:
      operation:
        description:
          - Operation to be performed on detecting a dead peer.
        type: str
        required: false
        choices:
          - RESTART
          - CLEAR
          - HOLD
      interval_secs:
        description:
          - The amount of time the peer waits for traffic before sending a DPD request.
        type: int
        required: false
      timeout_secs:
        description:
          - The maximum amount of time to wait for a DPD response before marking the peer as dead.
        type: int
        required: false
  qos_config:
    description:
      - Quality of Service configuration for the VPN IPSec tunnel.
    type: dict
    required: false
    suboptions:
      ingress_limit_mbps:
        description:
          - Ingress traffic limit in Mbps.
        type: int
        required: false
      egress_limit_mbps:
        description:
          - Egress traffic limit in Mbps.
        type: int
        required: false
  local_gateway_role:
    description:
      - Local gateway role in the connection.
      - Required for create operation.
    type: str
    required: false
    choices:
      - INITIATOR
      - ACCEPTOR
  dynamic_route_priority:
    description:
      - Priority assigned to routes received on this connection over eBGP.
    type: int
    required: false
  advertised_prefixes:
    description:
      - IP prefixes advertised to the remote gateway over BGP.
    type: list
    elements: dict
    required: false
    suboptions:
      ipv4:
        description:
          - IPv4 subnet.
        type: dict
        required: false
        suboptions:
          ip:
            description:
              - IP address.
            type: dict
            required: true
            suboptions:
              value:
                description:
                  - The IPv4 address value.
                type: str
                required: true
              prefix_length:
                description:
                  - Prefix length.
                type: int
                required: false
                default: 32
          prefix_length:
            description:
              - Prefix length of the IPv4 subnet.
            type: int
            required: true
      ipv6:
        description:
          - IPv6 subnet.
        type: dict
        required: false
        suboptions:
          ip:
            description:
              - IP address.
            type: dict
            required: true
            suboptions:
              value:
                description:
                  - The IPv6 address value.
                type: str
                required: true
              prefix_length:
                description:
                  - Prefix length.
                type: int
                required: false
                default: 128
          prefix_length:
            description:
              - Prefix length of the IPv6 subnet.
            type: int
            required: true
  project_ext_id:
    description:
      - UUID of the project that owns this entity.
    type: str
    required: false
  metadata:
    description:
      - Metadata associated with this resource.
    type: dict
    required: false
    suboptions:
      owner_reference_id:
        description:
          - A globally unique identifier that represents the owner of this resource.
        type: str
        required: false
      owner_user_name:
        description:
          - The userName of the owner of this resource.
        type: str
        required: false
      project_reference_id:
        description:
          - A globally unique identifier that represents the project this resource belongs to.
        type: str
        required: false
      project_name:
        description:
          - The name of the project this resource belongs to.
        type: str
        required: false
      category_ids:
        description:
          - A list of globally unique identifiers that represent all the categories the resource is associated with.
        type: list
        elements: str
        required: false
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
- name: Create VPN connection
  nutanix.ncp.ntnx_vpn_connection_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: "vpn_connection_ansible"
    description: "VPN connection created by Ansible"
    local_gateway_reference: "a1b2c3d4-1234-5678-9abc-def012345678"
    remote_gateway_reference: "b2c3d4e5-2345-6789-abcd-ef0123456789"
    ipsec_config:
      pre_shared_key: "mySecretKey123"
      ike_encryption_algorithm: "AES256"
      ike_authentication_algorithm: "SHA256"
      ipsec_encryption_algorithm: "AES256"
      ipsec_authentication_algorithm: "SHA256"
    local_gateway_role: "INITIATOR"
    dynamic_route_priority: 100
  register: result
  ignore_errors: true

- name: Update VPN connection
  nutanix.ncp.ntnx_vpn_connection_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "11111111-2222-3333-4444-555555555555"
    name: "vpn_connection_ansible_updated"
    description: "Updated VPN connection description"
    local_gateway_reference: "a1b2c3d4-1234-5678-9abc-def012345678"
    remote_gateway_reference: "b2c3d4e5-2345-6789-abcd-ef0123456789"
    ipsec_config:
      pre_shared_key: "mySecretKey123Updated"
    local_gateway_role: "INITIATOR"
  register: result
  ignore_errors: true

- name: Delete VPN connection
  nutanix.ncp.ntnx_vpn_connection_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "11111111-2222-3333-4444-555555555555"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - Response for creating, updating, or deleting VPN connection.
    - If C(wait) is true and the operation is Create or Update, it will contain the VPN connection details.
    - If C(wait) is false or the operation is Delete, it will contain the task details.
  returned: always
  type: dict
  sample:
    {
      "advertised_prefixes": null,
      "description": "VPN connection created by Ansible",
      "dpd_config": {
        "interval_secs": 30,
        "operation": "HOLD",
        "timeout_secs": 120
      },
      "dynamic_route_priority": 100,
      "ebgp_status": {
        "message": "EBGP session established",
        "state": "UP"
      },
      "ext_id": "11111111-2222-3333-4444-555555555555",
      "ipsec_config": {
        "esp_pfs_dh_group_number": 14,
        "ike_authentication_algorithm": "SHA256",
        "ike_encryption_algorithm": "AES256",
        "ike_lifetime_secs": 28800,
        "ipsec_authentication_algorithm": "SHA256",
        "ipsec_encryption_algorithm": "AES256",
        "ipsec_lifetime_secs": 3600,
        "local_authentication_id": "local-id",
        "pre_shared_key": "mySecretKey123",
        "remote_authentication_id": "remote-id"
      },
      "ipsec_tunnel_status": {
        "message": "Tunnel is up",
        "state": "UP"
      },
      "learned_prefixes": null,
      "links": null,
      "local_gateway_reference": "a1b2c3d4-1234-5678-9abc-def012345678",
      "local_gateway_role": "INITIATOR",
      "metadata": null,
      "name": "vpn_connection_ansible",
      "project_ext_id": null,
      "qos_config": {
        "egress_limit_mbps": 100,
        "ingress_limit_mbps": 100
      },
      "remote_gateway_reference": "b2c3d4e5-2345-6789-abcd-ef0123456789",
      "tenant_id": null
    }

task_ext_id:
  description:
    - The external ID of the task.
  returned: always
  type: str
  sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

ext_id:
  description:
    - The external ID of the VPN connection.
  returned: always
  type: str
  sample: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"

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
  sample: "Api Exception raised while creating vpn connection"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.network.api_client import (  # noqa: E402
    get_etag,
    get_vpn_connections_api_instance,
)
from ..module_utils.v4.network.helpers import get_vpn_connection  # noqa: E402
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
    import ntnx_networking_py_client as networking_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as networking_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


READ_ONLY_FIELDS = (
    "learned_prefixes",
    "ipsec_tunnel_status",
    "ebgp_status",
    "ext_id",
    "links",
    "tenant_id",
)


def _get_ipv4_address_spec():
    return dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int", required=False, default=32),
    )


def _get_ipv6_address_spec():
    return dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int", required=False, default=128),
    )


def _get_ip_address_spec():
    return dict(
        ipv4=dict(
            type="dict",
            options=_get_ipv4_address_spec(),
            required=False,
            obj=networking_sdk.IPv4Address,
        ),
        ipv6=dict(
            type="dict",
            options=_get_ipv6_address_spec(),
            required=False,
            obj=networking_sdk.IPv6Address,
        ),
    )


def _get_ip_address_or_ip_spec():
    return dict(
        ipv4=dict(
            type="dict",
            options=_get_ipv4_address_spec(),
            required=False,
            obj=networking_sdk.IPv4Address,
        ),
        ipv6=dict(
            type="dict",
            options=_get_ipv6_address_spec(),
            required=False,
            obj=networking_sdk.IPv6Address,
        ),
    )


def _get_ip_subnet_spec():
    return dict(
        ipv4=dict(
            type="dict",
            required=False,
            obj=networking_sdk.IPv4Subnet,
            options=dict(
                ip=dict(
                    type="dict",
                    required=True,
                    options=_get_ipv4_address_spec(),
                    obj=networking_sdk.IPv4Address,
                ),
                prefix_length=dict(type="int", required=True),
            ),
        ),
        ipv6=dict(
            type="dict",
            required=False,
            obj=networking_sdk.IPv6Subnet,
            options=dict(
                ip=dict(
                    type="dict",
                    required=True,
                    options=_get_ipv6_address_spec(),
                    obj=networking_sdk.IPv6Address,
                ),
                prefix_length=dict(type="int", required=True),
            ),
        ),
    )


def _get_ipsec_config_spec():
    return dict(
        pre_shared_key=dict(type="str", required=True, no_log=True),
        local_vti_ip=dict(
            type="dict",
            options=_get_ip_address_spec(),
            required=False,
            obj=networking_sdk.IPAddress,
        ),
        remote_vti_ip=dict(
            type="dict",
            options=_get_ip_address_spec(),
            required=False,
            obj=networking_sdk.IPAddress,
        ),
        local_authentication_id=dict(type="str", required=False),
        remote_authentication_id=dict(type="str", required=False),
        ike_lifetime_secs=dict(type="int", required=False),
        ipsec_lifetime_secs=dict(type="int", required=False),
        esp_pfs_dh_group_number=dict(type="int", required=False),
        ike_encryption_algorithm=dict(
            type="str",
            required=False,
            choices=["AES128", "AES256", "TRIPLE_DES", "AES256GCM128"],
            obj=networking_sdk.EncryptionAlgorithm,
        ),
        ike_authentication_algorithm=dict(
            type="str",
            required=False,
            choices=["MD5", "SHA1", "SHA256", "SHA384", "SHA512"],
            obj=networking_sdk.AuthenticationAlgorithm,
        ),
        ipsec_encryption_algorithm=dict(
            type="str",
            required=False,
            choices=["AES128", "AES256", "TRIPLE_DES", "AES256GCM128"],
            obj=networking_sdk.EncryptionAlgorithm,
        ),
        ipsec_authentication_algorithm=dict(
            type="str",
            required=False,
            choices=["MD5", "SHA1", "SHA256", "SHA384", "SHA512"],
            obj=networking_sdk.AuthenticationAlgorithm,
        ),
    )


def _get_dpd_config_spec():
    return dict(
        operation=dict(
            type="str",
            required=False,
            choices=["RESTART", "CLEAR", "HOLD"],
            obj=networking_sdk.DpdOperation,
        ),
        interval_secs=dict(type="int", required=False),
        timeout_secs=dict(type="int", required=False),
    )


def _get_qos_config_spec():
    return dict(
        ingress_limit_mbps=dict(type="int", required=False),
        egress_limit_mbps=dict(type="int", required=False),
    )


def _get_ip_subnet_list_spec():
    return dict(
        ipv4=dict(
            type="dict",
            required=False,
            obj=networking_sdk.IPv4Subnet,
            options=dict(
                ip=dict(
                    type="dict",
                    required=True,
                    options=_get_ipv4_address_spec(),
                    obj=networking_sdk.IPv4Address,
                ),
                prefix_length=dict(type="int", required=True),
            ),
        ),
        ipv6=dict(
            type="dict",
            required=False,
            obj=networking_sdk.IPv6Subnet,
            options=dict(
                ip=dict(
                    type="dict",
                    required=True,
                    options=_get_ipv6_address_spec(),
                    obj=networking_sdk.IPv6Address,
                ),
                prefix_length=dict(type="int", required=True),
            ),
        ),
    )


def get_module_spec():

    module_args = dict(
        ext_id=dict(type="str"),
        name=dict(type="str"),
        description=dict(type="str"),
        local_gateway_reference=dict(type="str"),
        remote_gateway_reference=dict(type="str"),
        ipsec_config=dict(
            type="dict",
            options=_get_ipsec_config_spec(),
            required=False,
            obj=networking_sdk.IpsecConfig,
        ),
        dpd_config=dict(
            type="dict",
            options=_get_dpd_config_spec(),
            required=False,
            obj=networking_sdk.DpdConfig,
        ),
        qos_config=dict(
            type="dict",
            options=_get_qos_config_spec(),
            required=False,
            obj=networking_sdk.QosConfig,
        ),
        local_gateway_role=dict(
            type="str",
            choices=["INITIATOR", "ACCEPTOR"],
            obj=networking_sdk.GatewayRole,
        ),
        dynamic_route_priority=dict(type="int"),
        advertised_prefixes=dict(
            type="list",
            elements="dict",
            options=_get_ip_subnet_list_spec(),
            required=False,
            obj=networking_sdk.IPSubnet,
        ),
        project_ext_id=dict(type="str"),
        metadata=dict(
            type="dict",
            options=dict(
                owner_reference_id=dict(type="str"),
                owner_user_name=dict(type="str"),
                project_reference_id=dict(type="str"),
                project_name=dict(type="str"),
                category_ids=dict(type="list", elements="str"),
            ),
            obj=networking_sdk.Metadata,
        ),
    )
    return module_args


def create_vpn_connection(module, result, api_instance):
    validate_required_params(
        module,
        [
            "name",
            "local_gateway_reference",
            "remote_gateway_reference",
            "ipsec_config",
            "local_gateway_role",
        ],
    )
    sg = SpecGenerator(module)
    default_spec = networking_sdk.VpnConnection()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating create vpn connection spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_vpn_connection(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating vpn connection",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        resp = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
        ext_id = get_entity_ext_id_from_task(
            resp, rel=TASK_CONSTANTS.RelEntityType.VPN_CONNECTION
        )
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_vpn_connection(module, api_instance, ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for VpnConnection"
                ),
                msg="Failed to get entity ext_id from task for VpnConnection",
            )
    result["changed"] = True


def check_for_idempotency(old_spec_dict, update_spec_dict):
    old = deepcopy(old_spec_dict)
    new = deepcopy(update_spec_dict)
    strip_internal_attributes(old)
    strip_internal_attributes(new)
    for field in READ_ONLY_FIELDS:
        old.pop(field, None)
        new.pop(field, None)
    return old == new


def update_vpn_connection(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    old_spec = get_vpn_connection(module, api_instance, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            msg="Unable to fetch etag for updating vpn connection", **result
        )
    kwargs = {"if_match": etag}
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(old_spec))
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating update vpn connection spec", **result)

    strip_read_only_fields(update_spec, fields=READ_ONLY_FIELDS)

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_for_idempotency(old_spec.to_dict(), update_spec.to_dict()):
        result["skipped"] = True
        result["response"] = strip_internal_attributes(old_spec.to_dict())
        module.exit_json(msg="Nothing to change.", **result)

    resp = None
    try:
        resp = api_instance.update_vpn_connection_by_id(
            extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating vpn connection",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_vpn_connection(module, api_instance, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_vpn_connection(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Vpn connection with ext_id:{0} will be deleted.".format(ext_id)
        return

    old_spec = get_vpn_connection(module, api_instance, ext_id)
    etag = get_etag(data=old_spec)
    kwargs = {}
    if etag:
        kwargs["if_match"] = etag

    resp = None
    try:
        resp = api_instance.delete_vpn_connection_by_id(extId=ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting vpn connection",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task_status.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_networking_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_vpn_connections_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_vpn_connection(module, result, api_instance)
        else:
            create_vpn_connection(module, result, api_instance)
    else:
        delete_vpn_connection(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
