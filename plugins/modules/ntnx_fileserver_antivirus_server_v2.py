#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_fileserver_antivirus_server_v2
short_description: Create, Update, Delete antivirus servers on a file server in Nutanix Prism Central
version_added: "2.7.0"
description:
    - Create, Update, Delete antivirus servers attached to a file server in Nutanix Prism Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create an Antivirus Server) -
      Required Roles: File Server Security Admin, Files Admin, Prism Admin, Super Admin
    - >-
      B(Update an Antivirus Server) -
      Required Roles: File Server Security Admin, Files Admin, Prism Admin, Super Admin
    - >-
      B(Delete an Antivirus Server) -
      Required Roles: File Server Security Admin, Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will create an antivirus server.
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will update the antivirus server.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will delete the antivirus server.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The external ID of the antivirus server.
            - Required for update and delete operations.
        type: str
    file_server_ext_id:
        description:
            - The external ID of the file server to which the antivirus server belongs.
        type: str
        required: true
    description:
        description:
            - Antivirus server description.
        type: str
    address:
        description:
            - Address of the antivirus server.
            - Required for create operation.
            - This field cannot be modified during an update operation.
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
            fqdn:
                description:
                    - A fully qualified domain name that specifies its exact location in the tree hierarchy of the Domain Name System.
                type: dict
                suboptions:
                    value:
                        description:
                            - The fully qualified domain name of the host.
                        type: str
    port:
        description:
            - Antivirus server port.
            - Required for create operation.
            - This field cannot be modified during an update operation.
        type: int
    partner_service_name:
        description:
            - Internet Content Adaptation Protocol (ICAP) service name.
        type: str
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
- name: Create antivirus server with IPv4 address
  nutanix.ncp.ntnx_fileserver_antivirus_server_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "dc472dac-e150-44ea-9d28-d7e03c600681"
    description: "Antivirus server created by Ansible"
    address:
      ipv4:
        value: "10.1.1.10"
    port: 1344
    partner_service_name: "icap-service"
  register: result
  ignore_errors: true

- name: Update antivirus server
  nutanix.ncp.ntnx_fileserver_antivirus_server_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "dc472dac-e150-44ea-9d28-d7e03c600681"
    ext_id: "18f78959-14a6-4c47-b5db-920460c4b668"
    description: "Antivirus server updated by Ansible"
    partner_service_name: "icap-service-updated"
  register: result
  ignore_errors: true

- name: Delete antivirus server
  nutanix.ncp.ntnx_fileserver_antivirus_server_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    file_server_ext_id: "dc472dac-e150-44ea-9d28-d7e03c600681"
    ext_id: "18f78959-14a6-4c47-b5db-920460c4b668"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting antivirus server.
        - If C(wait) is true and the operation is Create or Update, it will contain the antivirus server details.
        - If C(wait) is false or the operation is Delete, it will contain the task details.
    returned: always
    type: dict
    sample:
        {
            "address": {
                "ipv4": {
                    "prefix_length": 32,
                    "value": "10.1.1.10"
                },
                "ipv6": null,
                "fqdn": null
            },
            "connection_status": "NOT_TESTED",
            "description": "Antivirus server created by Ansible",
            "ext_id": "18f78959-14a6-4c47-b5db-920460c4b668",
            "links": null,
            "partner_service_name": "icap-service",
            "port": 1344,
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
        - The external ID of the antivirus server.
    returned: always
    type: str
    sample: "18f78959-14a6-4c47-b5db-920460c4b668"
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
    sample: "Api Exception raised while creating antivirus server"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_antivirus_servers_api_instance,
    get_etag,
)
from ..module_utils.v4.files.helpers import get_antivirus_server  # noqa: E402
from ..module_utils.v4.prism.tasks import (  # noqa: E402
    get_entity_ext_id_from_task,
    wait_for_completion,
)
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    raise_unsupported_update_fields,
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

    ipv4_address_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int"),
    )

    ipv6_address_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int"),
    )

    fqdn_spec = dict(
        value=dict(type="str"),
    )

    address_spec = dict(
        ipv4=dict(
            type="dict",
            options=ipv4_address_spec,
            obj=files_sdk.IPv4Address,
        ),
        ipv6=dict(
            type="dict",
            options=ipv6_address_spec,
            obj=files_sdk.IPv6Address,
        ),
        fqdn=dict(
            type="dict",
            options=fqdn_spec,
            obj=files_sdk.FQDN,
        ),
    )

    module_args = dict(
        ext_id=dict(type="str"),
        file_server_ext_id=dict(type="str", required=True),
        description=dict(type="str"),
        address=dict(
            type="dict",
            options=address_spec,
            obj=files_sdk.IPAddressOrFQDN,
            mutually_exclusive=[("ipv4", "ipv6", "fqdn")],
        ),
        port=dict(type="int"),
        partner_service_name=dict(type="str"),
    )
    return module_args


def create_antivirus_server(module, result, api_instance):
    file_server_ext_id = module.params.get("file_server_ext_id")
    validate_required_params(module, ["address", "port"])
    sg = SpecGenerator(module)
    default_spec = files_sdk.AntivirusServer()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating create antivirus server spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_antivirus_server(
            fileServerExtId=file_server_ext_id, body=spec
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating antivirus server",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        ext_id = get_entity_ext_id_from_task(
            task_status, rel=TASK_CONSTANTS.RelEntityType.ANTIVIRUS_SERVER
        )
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_antivirus_server(
                module, api_instance, file_server_ext_id, ext_id
            )
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for antivirus server"
                ),
                msg="Failed to get entity ext_id from task for antivirus server",
            )
    result["changed"] = True


def check_antivirus_server_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    old_spec.pop("connection_status", None)
    update_spec.pop("connection_status", None)
    return old_spec == update_spec


def update_antivirus_server(module, result, api_instance):
    file_server_ext_id = module.params.get("file_server_ext_id")
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    old_spec = get_antivirus_server(module, api_instance, file_server_ext_id, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating antivirus server", **result
        )
    kwargs = {"if_match": etag}
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(old_spec))
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating update antivirus server spec", **result)

    raise_unsupported_update_fields(module, old_spec, update_spec, ["address", "port"])

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_antivirus_server_idempotency(old_spec.to_dict(), update_spec.to_dict()):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    resp = None
    try:
        resp = api_instance.update_antivirus_server_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating antivirus server",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_antivirus_server(module, api_instance, file_server_ext_id, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_antivirus_server(module, result, api_instance):
    file_server_ext_id = module.params.get("file_server_ext_id")
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Antivirus server with ext_id:{0} will be deleted.".format(
            ext_id
        )
        return

    old_spec = get_antivirus_server(module, api_instance, file_server_ext_id, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting antivirus server", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_antivirus_server_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting antivirus server",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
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
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_files_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_antivirus_servers_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_antivirus_server(module, result, api_instance)
        else:
            create_antivirus_server(module, result, api_instance)
    else:
        delete_antivirus_server(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
