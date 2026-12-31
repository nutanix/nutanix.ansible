#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_files_partner_servers_v2
short_description: Create, Update, Delete partner servers for a file server in Nutanix Prism Central
version_added: "2.7.0"
description:
    - Create, Update, and Delete partner servers registered with a Nutanix file server.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create a Partner Server) -
      Required Roles: Files Admin, Prism Admin, Super Admin
    - >-
      B(Update a Partner Server) -
      Required Roles: Files Admin, Prism Admin, Super Admin
    - >-
      B(Delete a Partner Server) -
      Required Roles: Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will create a partner server.
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will update the partner server.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will delete the partner server.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - Partner server external identifier.
            - Required for updating or deleting a partner server.
        type: str
    file_server_ext_id:
        description:
            - The external identifier of the file server.
        type: str
        required: true
    name:
        description:
            - Partner server name.
            - Required for create operation.
        type: str
    description:
        description:
            - Partner server details or any third-party vendors to register the server with AFS.
        type: str
    vendor_name:
        description:
            - Vendor name of the partner server. For partner type ANTIVIRUS, vendor name denotes the icapServiceName.
            - Required for create operation.
        type: str
    partner_type:
        description:
            - Usage type of the partner server.
            - Required for create operation.
        type: str
        choices:
            - NOTIFICATION
            - BACKUP
            - MIGRATION
            - DATALENS_ONPREM_NOTIFICATION
    vendor_properties:
        description:
            - Partner server configuration for the BACKUP, MIGRATION and NOTIFICATION types of servers.
            - Attributes C(vendor_properties) and C(backup_server_config) are mutually exclusive.
        type: dict
        suboptions:
            custom_properties:
                description:
                    - Indicates the vendor specific custom properties of the partner server.
                    - It contains key value pairs separated by pipe(|) operator.
                type: list
                elements: dict
                suboptions:
                    name:
                        description:
                            - The key of this key-value string pair.
                        type: str
                    value:
                        description:
                            - The value associated with the key for this key-value string pair.
                        type: str
            address:
                description:
                    - Address of the partner server. Address can be in IPV4, IPV6 or FQDN format.
                type: dict
                suboptions:
                    ipv4:
                        description:
                            - An unique address that identifies a device on the internet or a local network in IPv4 format.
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
                                default: 32
                    ipv6:
                        description:
                            - An unique address that identifies a device on the internet or a local network in IPv6 format.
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
                                default: 128
                    fqdn:
                        description:
                            - A fully qualified domain name that specifies its exact location in the tree hierarchy of the Domain Name System.
                        type: dict
                        suboptions:
                            value:
                                description:
                                    - The fully qualified domain name of the host.
                                type: str
                                required: true
            port:
                description:
                    - Partner server port.
                type: int
            server_type:
                description:
                    - Type of the server, PRIMARY server type is allowed.
                    - This field is only applicable to partner server of type NOTIFICATION.
                type: str
                choices:
                    - PRIMARY
                    - SECONDARY
    backup_server_config:
        description:
            - Configuration for partner server of type BACKUP.
            - Attributes C(vendor_properties) and C(backup_server_config) are mutually exclusive.
        type: dict
        suboptions:
            expiry_in_secs:
                description:
                    - The expiry time in seconds for the backup client to access the shares.
                    - The default value is 24 hours.
                type: int
                default: 86400
            backup_client_access_configs:
                description:
                    - List of backup client details along with request access permissions.
                type: list
                elements: dict
                suboptions:
                    address:
                        description:
                            - Address of the backup server. Address can be in IPV4, IPV6 or FQDN format.
                        type: dict
                        required: true
                        suboptions:
                            ipv4:
                                description:
                                    - An unique address that identifies a device on the internet or a local network in IPv4 format.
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
                                        default: 32
                            ipv6:
                                description:
                                    - An unique address that identifies a device on the internet or a local network in IPv6 format.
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
                                        default: 128
                            fqdn:
                                description:
                                    - A fully qualified domain name that specifies its exact location in the tree hierarchy of the Domain Name System.
                                type: dict
                                suboptions:
                                    value:
                                        description:
                                            - The fully qualified domain name of the host.
                                        type: str
                                        required: true
                    access_type:
                        description:
                            - Access type for backup server.
                        type: str
                        required: true
                        choices:
                            - READ_WRITE
                            - READ_ONLY
                    mount_target_ext_id:
                        description:
                            - Mount target external identifier for the partner server.
                        type: str
                    operation_type:
                        description:
                            - Backup server (client IP-address/FQDN) management operation.
                        type: str
                        required: true
                        choices:
                            - ADD
                            - REMOVE
    wait:
        description:
            - Wait for the task to complete.
        type: bool
        default: true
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
- name: Create a notification partner server
  nutanix.ncp.ntnx_files_partner_servers_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "18f78959-14a6-4c47-b5db-920460c4b668"
    name: "partner_server_ansible"
    description: "Partner server created by Ansible"
    vendor_name: "kafka"
    partner_type: "NOTIFICATION"
    vendor_properties:
      address:
        ipv4:
          value: "10.5.119.71"
      port: 29092
      server_type: "PRIMARY"
      custom_properties:
        - name: "kafkatopic"
          value: "1P1R"
  register: result
  ignore_errors: true

- name: Update the partner server
  nutanix.ncp.ntnx_files_partner_servers_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "18f78959-14a6-4c47-b5db-920460c4b668"
    ext_id: "a1b2c3d4-14a6-4c47-b5db-920460c4b668"
    name: "partner_server_ansible_updated"
    description: "Partner server updated by Ansible"
    vendor_name: "kafka"
    partner_type: "NOTIFICATION"
    vendor_properties:
      address:
        ipv4:
          value: "10.5.119.72"
      port: 39092
      server_type: "PRIMARY"
  register: result
  ignore_errors: true

- name: Delete the partner server
  nutanix.ncp.ntnx_files_partner_servers_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    file_server_ext_id: "18f78959-14a6-4c47-b5db-920460c4b668"
    ext_id: "a1b2c3d4-14a6-4c47-b5db-920460c4b668"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting a partner server.
        - If C(wait) is true and the operation is Create or Update, it will contain the partner server details.
        - If C(wait) is false or the operation is Delete, it will contain the task details.
    returned: always
    type: dict
    sample:
        {
            "backup_server_config": null,
            "description": "Partner server created by Ansible",
            "ext_id": "a1b2c3d4-14a6-4c47-b5db-920460c4b668",
            "links": null,
            "name": "partner_server_ansible",
            "partner_type": "NOTIFICATION",
            "tenant_id": null,
            "vendor_name": "kafka",
            "vendor_properties": {
                "address": {
                    "fqdn": null,
                    "ipv4": {
                        "prefix_length": 32,
                        "value": "10.5.119.71"
                    },
                    "ipv6": null
                },
                "connection_status": null,
                "custom_properties": [
                    {
                        "name": "kafkatopic",
                        "value": "1P1R"
                    }
                ],
                "port": 29092,
                "server_type": "PRIMARY"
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
        - The external ID of the partner server.
    returned: always
    type: str
    sample: "a1b2c3d4-14a6-4c47-b5db-920460c4b668"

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
    sample: "Api Exception raised while creating partner server"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_etag,
    get_partner_servers_api_instance,
)
from ..module_utils.v4.files.helpers import get_partner_server  # noqa: E402
from ..module_utils.v4.prism.tasks import (  # noqa: E402
    get_entity_ext_id_from_task,
    wait_for_completion,
)
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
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


def get_module_spec():

    ipv4_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int", required=False, default=32),
    )

    ipv6_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int", required=False, default=128),
    )

    fqdn_spec = dict(
        value=dict(type="str", required=True),
    )

    address_spec = dict(
        ipv4=dict(type="dict", options=ipv4_spec, obj=files_sdk.IPv4Address),
        ipv6=dict(type="dict", options=ipv6_spec, obj=files_sdk.IPv6Address),
        fqdn=dict(type="dict", options=fqdn_spec, obj=files_sdk.FQDN),
    )

    custom_property_spec = dict(
        name=dict(type="str"),
        value=dict(type="str"),
    )

    vendor_properties_spec = dict(
        custom_properties=dict(
            type="list",
            elements="dict",
            options=custom_property_spec,
            obj=files_sdk.KVStringPair,
        ),
        address=dict(
            type="dict",
            options=address_spec,
            obj=files_sdk.IPAddressOrFQDN,
        ),
        port=dict(type="int"),
        server_type=dict(
            type="str",
            choices=["PRIMARY", "SECONDARY"],
            obj=files_sdk.ServerType,
        ),
    )

    backup_client_access_config_spec = dict(
        address=dict(
            type="dict",
            required=True,
            options=address_spec,
            obj=files_sdk.IPAddressOrFQDN,
        ),
        access_type=dict(
            type="str",
            required=True,
            choices=["READ_WRITE", "READ_ONLY"],
            obj=files_sdk.BackupAccessType,
        ),
        mount_target_ext_id=dict(type="str"),
        operation_type=dict(
            type="str",
            required=True,
            choices=["ADD", "REMOVE"],
            obj=files_sdk.OperationType,
        ),
    )

    backup_server_config_spec = dict(
        expiry_in_secs=dict(type="int", default=86400),
        backup_client_access_configs=dict(
            type="list",
            elements="dict",
            options=backup_client_access_config_spec,
            obj=files_sdk.BackupServerAccessControlBlock,
        ),
    )

    module_args = dict(
        ext_id=dict(type="str"),
        file_server_ext_id=dict(type="str", required=True),
        name=dict(type="str"),
        description=dict(type="str"),
        vendor_name=dict(type="str"),
        partner_type=dict(
            type="str",
            choices=[
                "NOTIFICATION",
                "BACKUP",
                "MIGRATION",
                "DATALENS_ONPREM_NOTIFICATION",
            ],
            obj=files_sdk.PartnerType,
        ),
        vendor_properties=dict(
            type="dict",
            options=vendor_properties_spec,
            obj=files_sdk.VendorProperties,
        ),
        backup_server_config=dict(
            type="dict",
            options=backup_server_config_spec,
            obj=files_sdk.BackupServerConfig,
        ),
    )
    return module_args


def create_partner_server(module, result, api_instance):
    validate_required_params(module, ["name", "vendor_name", "partner_type"])
    file_server_ext_id = module.params.get("file_server_ext_id")
    sg = SpecGenerator(module)
    default_spec = files_sdk.PartnerServer()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating create partner server spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_partner_server(
            fileServerExtId=file_server_ext_id, body=spec
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating partner server",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        ext_id = get_entity_ext_id_from_task(
            task_status, rel=TASK_CONSTANTS.RelEntityType.PARTNER_SERVER
        )
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_partner_server(module, api_instance, ext_id, file_server_ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for Partner Server"
                ),
                msg="Failed to get entity ext_id from task for Partner Server",
            )
    result["changed"] = True


def check_partner_server_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_partner_server(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id
    old_spec = get_partner_server(module, api_instance, ext_id, file_server_ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating partner server", **result
        )
    kwargs = {"if_match": etag}
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(old_spec))
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating update partner server spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_partner_server_idempotency(old_spec.to_dict(), update_spec.to_dict()):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    resp = None
    try:
        resp = api_instance.update_partner_server_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating partner server",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_partner_server(module, api_instance, ext_id, file_server_ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_partner_server(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Partner server with ext_id:{0} will be deleted.".format(ext_id)
        return

    old_spec = get_partner_server(module, api_instance, ext_id, file_server_ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting partner server", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_partner_server_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting partner server",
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
        mutually_exclusive=[
            ("vendor_properties", "backup_server_config"),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_files_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_partner_servers_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_partner_server(module, result, api_instance)
        else:
            create_partner_server(module, result, api_instance)
    else:
        delete_partner_server(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
