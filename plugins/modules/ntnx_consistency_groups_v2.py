#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_consistency_groups_v2
short_description: Create, Update, Delete consistency groups in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to create, update, and delete consistency groups in Nutanix Prism Central.
    - Consistency groups enable grouping of entities, such as VMs or volume groups, or both,
      to ensure the creation of a consistent recovery point across all included entities.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
      The required roles depend on the operation being performed.
    - >-
      B(Create Consistency Group) -
      Required Roles: CSI System, Disaster Recovery Admin, Kubernetes Data Services System, Prism Admin,
      Project Manager, Self-Service Admin (Deprecated), Super Admin
    - >-
      B(Update Consistency Group) -
      Required Roles: CSI System, Disaster Recovery Admin, Kubernetes Data Services System, Prism Admin,
      Project Manager, Self-Service Admin (Deprecated), Super Admin
    - >-
      B(Delete Consistency Group) -
      Required Roles: Disaster Recovery Admin, Prism Admin, Project Manager, Self-Service Admin (Deprecated), Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=dataprotection)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will be to create a consistency group.
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will be to update the consistency group.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will be to delete the consistency group.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The external ID of the consistency group.
            - Required for updating or deleting a consistency group.
        type: str
        required: false
    name:
        description:
            - Name of the consistency group.
            - Required for creating a consistency group.
        type: str
        required: false
    members:
        description:
            - External identifiers of the members (VM or volume group) of the consistency group.
            - Required for creating a consistency group.
        type: list
        elements: dict
        required: false
        suboptions:
            entity_ext_id:
                description:
                    - External identifier of the member (VM or volume group) of the consistency group object.
                type: str
                required: true
            entity_type:
                description:
                    - The type of member (VM or volume group) of the consistency group object.
                type: str
                required: true
                choices:
                    - VM
                    - VOLUME_GROUP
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
- name: Create a consistency group with VM and volume group members
  nutanix.ncp.ntnx_consistency_groups_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: "consistency_group_ansible"
    members:
      - entity_ext_id: "0143b528-bda8-4753-ae8e-b4c91fd608bc"
        entity_type: "VM"
      - entity_ext_id: "6a1e8c94-3fde-4fde-87b1-1f6f9f0a37a3"
        entity_type: "VOLUME_GROUP"
  register: result
  ignore_errors: true

- name: Update a consistency group
  nutanix.ncp.ntnx_consistency_groups_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "84196575-327d-4ba5-9c78-9dff781217f4"
    name: "consistency_group_ansible_updated"
    members:
      - entity_ext_id: "0143b528-bda8-4753-ae8e-b4c91fd608bc"
        entity_type: "VM"
  register: result
  ignore_errors: true

- name: Delete a consistency group
  nutanix.ncp.ntnx_consistency_groups_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "84196575-327d-4ba5-9c78-9dff781217f4"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting a consistency group.
        - For create and update operations, it will contain the consistency group details.
        - For delete operations, it will contain the task or operation status details.
    returned: always
    type: dict
    sample:
        {
            "cluster_ext_id": "000661bb-17eb-544a-145e-5254001255b1",
            "ext_id": "57adcab7-3b0a-35e3-a6ee-e5c6c1022707",
            "links": null,
            "members": [
                {
                    "entity_ext_id": "41f68193-0b43-449e-4cc1-44f30800b716",
                    "entity_type": "VM"
                }
            ],
            "name": "consistency_group_ansible",
            "owner_ext_id": "00000000-0000-0000-0000-000000000000",
            "project_ext_id": null,
            "protection_policy_ext_id": null,
            "tenant_id": null
        }
ext_id:
    description:
        - The external ID of the consistency group.
    returned: always
    type: str
    sample: "57adcab7-3b0a-35e3-a6ee-e5c6c1022707"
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
    returned: When there is an error, module is idempotent or in check mode operation
    type: str
    sample: "Consistency group with ext_id:57adcab7-3b0a-35e3-a6ee-e5c6c1022707 will be deleted."
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.data_protection.api_client import (  # noqa: E402
    get_consistency_group_api_instance,
    get_etag,
)
from ..module_utils.v4.data_protection.helpers import (  # noqa: E402
    get_consistency_group,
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
    import ntnx_dataprotection_py_client as dataprotection_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as dataprotection_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")

# Server-populated / read-only attributes that must not be sent back on update
# (the API rejects them with DP-10100) and must be ignored during idempotency.
READ_ONLY_ATTRIBUTES = (
    "owner_ext_id",
    "cluster_ext_id",
    "protection_policy_ext_id",
)


def get_module_spec():

    member_spec = dict(
        entity_ext_id=dict(type="str", required=True),
        entity_type=dict(
            type="str",
            required=True,
            choices=["VM", "VOLUME_GROUP"],
            obj=dataprotection_sdk.ConsistencyGroupMemberType,
        ),
    )

    module_args = dict(
        ext_id=dict(type="str"),
        name=dict(type="str"),
        members=dict(
            type="list",
            elements="dict",
            options=member_spec,
            obj=dataprotection_sdk.ConsistencyGroupMember,
        ),
    )
    return module_args


def create_consistency_group(module, result, api_instance):
    validate_required_params(module, ["name", "members"])
    sg = SpecGenerator(module)
    default_spec = dataprotection_sdk.ConsistencyGroup()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating create consistency group spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_consistency_group(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating consistency group",
        )
    result["ext_id"] = resp.data.ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    result["changed"] = True


def check_consistency_group_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    for attr in READ_ONLY_ATTRIBUTES:
        old_spec.pop(attr, None)
        update_spec.pop(attr, None)
    return old_spec == update_spec


def update_consistency_group(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    current_spec = get_consistency_group(module, api_instance, ext_id)
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(current_spec))
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating update consistency group spec", **result
        )

    strip_read_only_fields(update_spec, fields=READ_ONLY_ATTRIBUTES)

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_consistency_group_idempotency(
        current_spec.to_dict(), update_spec.to_dict()
    ):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating consistency group", **result
        )
    kwargs = {"if_match": etag}
    try:
        api_instance.update_consistency_group_by_id(
            extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating consistency group",
        )
    resp = get_consistency_group(module, api_instance, ext_id)
    result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_consistency_group(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Consistency group with ext_id:{0} will be deleted.".format(
            ext_id
        )
        return

    resp = None
    try:
        resp = api_instance.delete_consistency_group_by_id(extId=ext_id)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting consistency group",
        )
    if resp is not None and getattr(resp, "data", None) is not None:
        result["response"] = strip_internal_attributes(resp.data.to_dict())
    else:
        result["msg"] = (
            "Consistency group with ext_id:{0} deleted successfully.".format(ext_id)
        )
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
            msg=missing_required_lib("ntnx_dataprotection_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_consistency_group_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_consistency_group(module, result, api_instance)
        else:
            create_consistency_group(module, result, api_instance)
    else:
        delete_consistency_group(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
