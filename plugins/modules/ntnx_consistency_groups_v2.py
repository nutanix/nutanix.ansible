#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

READ_ONLY_ATTRIBUTES = (
    "owner_ext_id",
    "cluster_ext_id",
    "protection_policy_ext_id",
)

DOCUMENTATION = r"""
---
module: ntnx_consistency_groups_v2
short_description: Create, update, and delete consistency groups
version_added: "2.7.0"
description:
  - This module allows you to create, update, and delete consistency groups in Nutanix Prism Central.
  - This module uses PC v4 APIs based SDKs
notes:
  - >-
    This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
  - >-
    B(Create a Consistency Group) - Required Roles: CSI System, Disaster Recovery Admin, Kubernetes Data Services System,
    Prism Admin, Project Manager, Self-Service Admin (deprecated), Super Admin
  - >-
    B(Update a Consistency Group) - Required Roles: CSI System, Disaster Recovery Admin, Kubernetes Data Services System,
    Prism Admin, Project Manager, Self-Service Admin (deprecated), Super Admin
  - >-
    B(Delete a Consistency Group) - Required Roles: Disaster Recovery Admin, Prism Admin, Project Manager,
    Self-Service Admin (deprecated), Super Admin
  - "Ref: U(https://developers.nutanix.com/api-reference?namespace=dataprotection&version=v4.5)"
options:
  state:
    description:
      - If C(state) is C(present) and C(ext_id) is not provided, the module creates a consistency group.
      - If C(state) is C(present) and C(ext_id) is provided, the module updates a consistency group.
      - If C(state) is C(absent), the module deletes a consistency group.
    type: str
    choices:
      - present
      - absent
    default: present
  ext_id:
    description:
      - The External ID of the consistency group.
      - Required for update and delete operations.
    type: str
  name:
    description:
      - Name of the consistency group.
      - Required for create and update operations.
    type: str
  project_ext_id:
    description:
      - External identifier of the project associated with this replication instance.
    type: str
  members:
    description:
      - Members of the consistency group.
      - Required for create and update operations.
    type: list
    elements: dict
    suboptions:
      entity_ext_id:
        description:
          - External identifier of the members (VM or volume group) of the consistency group object.
        type: str
        required: true
      entity_type:
        description:
          - A model representing the type of member (VM or volume group) of the consistency group object.
        type: str
        choices:
          - VM
          - VOLUME_GROUP
        required: true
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
- name: Create a consistency group
  nutanix.ncp.ntnx_consistency_groups_v2:
    state: present
    name: "consistency-group-example"
    project_ext_id: "bba6a1e8-c943-4fde-87b1-1f6f9f0a37a3"
    members:
      - entity_ext_id: "0143b528-bda8-4753-ae8e-b4c91fd608bc"
        entity_type: VM
  register: created

- name: Update a consistency group
  nutanix.ncp.ntnx_consistency_groups_v2:
    state: present
    ext_id: "{{ created.ext_id }}"
    name: "consistency-group-example-updated"
    members:
      - entity_ext_id: "0143b528-bda8-4753-ae8e-b4c91fd608bc"
        entity_type: VM
  register: updated

- name: Delete a consistency group
  nutanix.ncp.ntnx_consistency_groups_v2:
    state: absent
    ext_id: "{{ updated.ext_id }}"
  register: deleted
"""

RETURN = r"""
response:
  description:
    - Response for creating, updating, or deleting consistency group.
    - The create API returns consistency group details.
    - The update API returns update messages and the delete API returns its API response.
  returned: always
  type: dict
  sample:
    {
      "cluster_ext_id": "000661bb-17eb-544a-145e-5254001255b1",
      "ext_id": "b9ad4174-e61d-36a6-9771-00db020fbb07",
      "members": [
        {
          "entity_ext_id": "1eef25d0-ab2a-43c0-af4f-0c1521155607",
          "entity_type": "VM"
        }
      ],
      "name": "ansible-consistency-group-updated",
      "owner_ext_id": "00000000-0000-0000-0000-000000000000",
      "project_ext_id": null,
      "protection_policy_ext_id": null
    }
ext_id:
  description: The external ID of the consistency group.
  returned: when the operation targets a consistency group
  type: str
  sample: "b9ad4174-e61d-36a6-9771-00db020fbb07"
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
  returned: when an error occurs
  type: str
failed:
  description: This indicates whether the task failed
  returned: always
  type: bool
  sample: false
msg:
  description: This indicates the message if any message occurred
  returned: When there is an error, module is idempotent or check mode
  type: str
  sample: "Nothing to change."
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.data_protection.api_client import (  # noqa: E402
    get_consistency_groups_api_instance,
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

warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    member_spec = dict(
        entity_ext_id=dict(type="str", required=True),
        entity_type=dict(
            type="str",
            choices=["VM", "VOLUME_GROUP"],
            required=True,
            obj=dataprotection_sdk.ConsistencyGroupMemberType,
        ),
    )
    return dict(
        ext_id=dict(type="str"),
        name=dict(type="str"),
        project_ext_id=dict(type="str"),
        members=dict(
            type="list",
            elements="dict",
            options=member_spec,
            obj=dataprotection_sdk.ConsistencyGroupMember,
        ),
    )


def _serialize_response(data):
    if isinstance(data, list):
        data = [item.to_dict() if hasattr(item, "to_dict") else item for item in data]
    elif hasattr(data, "to_dict"):
        data = data.to_dict()
    return strip_internal_attributes(data)


def create_consistency_group(module, result, api_instance):
    validate_required_params(module, ["name", "members"])
    sg = SpecGenerator(module)
    spec, err = sg.generate_spec(obj=dataprotection_sdk.ConsistencyGroup())
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating create consistency group spec", **result
        )
    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return
    try:
        resp = api_instance.create_consistency_group(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating consistency group",
        )
    result["response"] = _serialize_response(resp.data)
    result["ext_id"] = getattr(resp.data, "ext_id", None)
    result["changed"] = True


def check_consistency_group_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    for field in READ_ONLY_ATTRIBUTES:
        old_spec.pop(field, None)
        update_spec.pop(field, None)
    return old_spec == update_spec


def update_consistency_group(module, result, api_instance):
    validate_required_params(module, ["name", "members"])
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
        module.fail_json(
            msg="Unable to fetch etag for updating consistency group", **result
        )
    try:
        resp = api_instance.update_consistency_group_by_id(
            extId=ext_id, body=update_spec, **{"if_match": etag}
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating consistency group",
        )
    result["response"] = _serialize_response(resp.data)
    result["changed"] = True


def delete_consistency_group(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    if module.check_mode:
        result["msg"] = "Consistency group with ext_id:{0} will be deleted.".format(
            ext_id
        )
        return
    try:
        resp = api_instance.delete_consistency_group_by_id(extId=ext_id)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting consistency group",
        )
    if resp and resp.data:
        result["response"] = _serialize_response(resp.data)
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
    api_instance = get_consistency_groups_api_instance(module)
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
