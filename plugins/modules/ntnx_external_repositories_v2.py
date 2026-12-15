#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_external_repositories_v2
short_description: Create, update and delete external repositories in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to create, update and delete external repositories in Nutanix Prism Central.
    - An external repository references an external storage location (for example an NFS server) used by Nutanix services.
    - If C(state) is C(present) and C(ext_id) is not provided, an external repository is created.
    - If C(state) is C(present) and C(ext_id) is provided, the external repository is updated.
    - If C(state) is C(absent) and C(ext_id) is provided, the external repository is deleted.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
      The required roles depend on the operation being performed.
    - >-
      B(Create External Repository) -
      Required Roles: Backup Admin, Cluster Admin, Disaster Recovery Admin, Internal Super Admin, Prism Admin,
      Project Admin, Project Manager, Super Admin, Tenant Admin, Tenant Consumer
    - >-
      B(Update External Repository) -
      Required Roles: Backup Admin, Cluster Admin, Disaster Recovery Admin, Internal Super Admin, Prism Admin,
      Project Admin, Project Manager, Super Admin, Tenant Admin, Tenant Consumer
    - >-
      B(Delete External Repository) -
      Required Roles: Backup Admin, Cluster Admin, Disaster Recovery Admin, Internal Super Admin, Prism Admin,
      Project Admin, Project Manager, Super Admin, Tenant Admin, Tenant Consumer
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=multi_domain_management)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will be create external repository.
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will be update external repository.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will be delete external repository.
        type: str
        required: false
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The External ID of the external repository.
            - Required for the update and delete operations.
        type: str
        required: false
    name:
        description:
            - External repository name.
            - Required for the create operation.
        type: str
        required: false
    location:
        description:
            - Location details of the external repository.
            - Required for the create operation.
            - This value cannot be modified after creation.
        type: dict
        required: false
        suboptions:
            nfs:
                description:
                    - NFS configuration details.
                type: dict
                required: true
                suboptions:
                    export_name:
                        description:
                            - NFS repository export name details.
                            - This value cannot be modified after creation.
                        type: str
                        required: true
                    addresses:
                        description:
                            - List of NFS server addresses.
                        type: list
                        elements: dict
                        required: true
                        suboptions:
                            address:
                                description:
                                    - Server IP Address or FQDN.
                                type: dict
                                required: true
                                suboptions:
                                    ipv4:
                                        description:
                                            - The IPv4 address of the host.
                                        type: dict
                                        required: false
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
                                                required: false
                                    ipv6:
                                        description:
                                            - The IPv6 address of the host.
                                        type: dict
                                        required: false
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
                                                required: false
                                    fqdn:
                                        description:
                                            - The fully qualified domain name of the host.
                                        type: dict
                                        required: false
                                        suboptions:
                                            value:
                                                description:
                                                    - The fully qualified domain name of the host.
                                                type: str
                                                required: true
                            port:
                                description:
                                    - Server port number.
                                type: int
                                required: true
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
- name: Create external repository with an NFS location
  nutanix.ncp.ntnx_external_repositories_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: "external_repository_ansible"
    location:
      nfs:
        export_name: "/export/ansible"
        addresses:
          - address:
              ipv4:
                value: "10.44.76.100"
            port: 2049
  register: result
  ignore_errors: true

- name: Update external repository name
  nutanix.ncp.ntnx_external_repositories_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "2e40ff57-20aa-4d2b-b179-298db969c20d"
    name: "external_repository_ansible_updated"
  register: result
  ignore_errors: true

- name: Delete external repository
  nutanix.ncp.ntnx_external_repositories_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "2e40ff57-20aa-4d2b-b179-298db969c20d"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting external repository.
        - If C(wait) is true and the operation is Create or Update, it will contain the external repository details.
        - If C(wait) is false or the operation is Delete, it will contain the task details.
    returned: always
    type: dict
    sample:
        {
            "ext_id": "24f60873-c073-43ef-63b3-43bc80633327",
            "links": null,
            "location": {
                "addresses": [
                    {
                        "address": {
                            "fqdn": null,
                            "ipv4": {
                                "prefix_length": null,
                                "value": "10.44.76.100"
                            },
                            "ipv6": null
                        },
                        "port": 2049
                    }
                ],
                "export_name": "/export/ansible"
            },
            "name": "external_repository_ansible",
            "owner_ext_id": null,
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
        - The external ID of the external repository.
    returned: always
    type: str
    sample: "24f60873-c073-43ef-63b3-43bc80633327"

changed:
    description: This indicates whether the task resulted in any changes.
    returned: always
    type: bool
    sample: true

skipped:
    description: This indicates whether the task was skipped.
    returned: when module is idempotent
    type: bool
    sample: false

error:
    description: This indicates the error message if any error occurred.
    returned: When an error occurs
    type: str

failed:
    description: This indicates whether the task failed.
    returned: always
    type: bool
    sample: false

msg:
    description: This indicates the message if any message occurred.
    returned: When there is an error, module is idempotent or check mode (in delete operation)
    type: str
    sample: "Api Exception raised while creating external repository"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.multidomain.api_client import (  # noqa: E402
    get_etag,
    get_external_repositories_api_instance,
)
from ..module_utils.v4.multidomain.helpers import get_external_repository  # noqa: E402
from ..module_utils.v4.prism.tasks import (  # noqa: E402
    get_ext_id_from_task_completion_details,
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
    import ntnx_multidomain_py_client as multidomain_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as multidomain_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")

# Server-populated read-only fields excluded from the update payload and
# idempotency comparison (they are never user-provided inputs).
READ_ONLY_ATTRIBUTES = ("owner_ext_id",)


def get_module_spec():
    ipv4_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int", required=False),
    )

    ipv6_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int", required=False),
    )

    fqdn_spec = dict(
        value=dict(type="str", required=True),
    )

    address_spec = dict(
        ipv4=dict(
            type="dict",
            options=ipv4_spec,
            obj=multidomain_sdk.IPv4Address,
            required=False,
        ),
        ipv6=dict(
            type="dict",
            options=ipv6_spec,
            obj=multidomain_sdk.IPv6Address,
            required=False,
        ),
        fqdn=dict(
            type="dict",
            options=fqdn_spec,
            obj=multidomain_sdk.FQDN,
            required=False,
        ),
    )

    nfs_server_address_spec = dict(
        address=dict(
            type="dict",
            options=address_spec,
            obj=multidomain_sdk.IPAddressOrFQDN,
            required=True,
            mutually_exclusive=[("ipv4", "ipv6", "fqdn")],
        ),
        port=dict(type="int", required=True),
    )

    nfs_repository_spec = dict(
        export_name=dict(type="str", required=True),
        addresses=dict(
            type="list",
            elements="dict",
            options=nfs_server_address_spec,
            obj=multidomain_sdk.NFSServerAddress,
            required=True,
        ),
    )

    location_spec = dict(
        nfs=dict(
            type="dict",
            options=nfs_repository_spec,
            obj=multidomain_sdk.NfsRepository,
            required=True,
        ),
    )

    module_args = dict(
        ext_id=dict(type="str", required=False),
        name=dict(type="str", required=False),
        location=dict(
            type="dict",
            options=location_spec,
            obj={"nfs": multidomain_sdk.NfsRepository},
            required=False,
        ),
    )
    return module_args


def create_external_repository(module, api_instance, result):
    validate_required_params(module, ["name", "location"])

    sg = SpecGenerator(module)
    default_spec = multidomain_sdk.ExternalRepository()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating create external repository spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_external_repository(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating external repository",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task_status.to_dict())
        ext_id = get_ext_id_from_task_completion_details(
            task_status,
            name=TASK_CONSTANTS.CompletetionDetailsName.EXTERNAL_REPOSITORY,
        )
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_external_repository(module, api_instance, ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for External Repository"
                ),
                msg="Failed to get entity ext_id from task for External Repository",
            )
    result["changed"] = True


def check_external_repository_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    for field in READ_ONLY_ATTRIBUTES:
        old_spec.pop(field, None)
        update_spec.pop(field, None)
    return old_spec == update_spec


def update_external_repository(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    current_spec = get_external_repository(module, api_instance, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            msg="Unable to fetch etag for updating external repository", **result
        )

    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(current_spec))
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating update external repository spec", **result
        )

    # Drop server-populated read-only fields from the update payload.
    strip_read_only_fields(update_spec, fields=READ_ONLY_ATTRIBUTES)

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_external_repository_idempotency(
        current_spec.to_dict(), update_spec.to_dict()
    ):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.update_external_repository_by_id(
            extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating external repository",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_external_repository(module, api_instance, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_external_repository(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "External repository with ext_id:{0} will be deleted.".format(
            ext_id
        )
        return

    current_spec = get_external_repository(module, api_instance, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            msg="Unable to fetch etag for deleting external repository", **result
        )

    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_external_repository_by_id(extId=ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting external repository",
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
        required_if=[
            ("state", "present", ("name", "ext_id"), True),
            ("state", "absent", ("ext_id",)),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_multidomain_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {
        "changed": False,
        "response": None,
        "failed": False,
        "ext_id": None,
    }
    api_instance = get_external_repositories_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_external_repository(module, api_instance, result)
        else:
            create_external_repository(module, api_instance, result)
    else:
        delete_external_repository(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
