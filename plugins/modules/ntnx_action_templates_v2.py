#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_action_templates_v2
short_description: Create, Update, Delete action templates in Nutanix Prism Central
version_added: "2.7.0"
description:
    - Create, Update and Delete action templates in Nutanix Prism Central.
    - This endpoint is associated with the xplay feature.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create a Action Template) -
      Required Roles: Intelligent Ops Admin, NCM Admin
    - >-
      B(Update a Action Template) -
      Required Roles: Aiops Full Access With Share, Aiops Full Access Without Share, Intelligent Ops Admin, NCM Admin
    - >-
      B(Delete a Action Template) -
      Required Roles: Intelligent Ops Admin, NCM Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=devops)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will be create action template.
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will be update action template.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will be delete action template.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The external ID of the action template.
            - Required for update and delete operations.
        type: str
        required: false
    display_name:
        description:
            - The display name of the ActionTemplate entity.
            - Required for create operation.
        type: str
        required: false
    description:
        description:
            - Description of the ActionTemplate entity.
        type: str
        required: false
    action_type_reference:
        description:
            - The action type reference of the ActionTemplate entity.
            - Required for create operation.
        type: dict
        required: false
        suboptions:
            type:
                description:
                    - The type of the referenced entity.
                type: str
                required: true
            name:
                description:
                    - The name of the referenced entity.
                type: str
                required: false
            ext_id:
                description:
                    - The External ID of the referenced entity.
                type: str
                required: true
            reference_domain:
                description:
                    - The External ID of the reference domain of the referenced entity.
                type: str
                required: false
    input_parameters:
        description:
            - The input parameter list for the ActionTemplate entity.
        type: list
        elements: dict
        required: false
        suboptions:
            name:
                description:
                    - The key of this key-value string pair.
                type: str
                required: false
            value:
                description:
                    - The value associated with the key for this key-value string pair.
                type: str
                required: false
    is_system_generated:
        description:
            - Flag to check if the ActionTemplate entity is a blank or user-defined template.
        type: bool
        required: false
    labels:
        description:
            - The group/bucket in which the component falls into.
        type: list
        elements: str
        required: false
    is_enabled:
        description:
            - Flag to check if the ActionTemplate entity is enabled.
        type: bool
        required: false
    is_hidden:
        description:
            - Flag to check if the ActionTemplate entity is hidden from the UI.
        type: bool
        required: false
    creation_user_metadata:
        description:
            - Metadata of the user who created this ActionTemplate entity.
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
- name: Create action template
  nutanix.ncp.ntnx_action_templates_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    display_name: "ansible_action_template"
    description: "Action template created by Ansible"
    is_enabled: true
    is_hidden: false
    labels:
      - "ansible"
    action_type_reference:
      type: "ACTION_TYPE"
      ext_id: "19e46138-dcd2-4976-9e9c-51fd9e766d76"
    input_parameters:
      - name: "message"
        value: "hello"
  register: result
  ignore_errors: true

- name: Update action template
  nutanix.ncp.ntnx_action_templates_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "cc9b0a1f-7d9c-4b06-9c9e-0c7b1d2e3f4a"
    display_name: "ansible_action_template_updated"
    description: "Action template updated by Ansible"
    is_enabled: false
    is_hidden: false
    labels:
      - "ansible"
      - "updated"
    action_type_reference:
      type: "ACTION_TYPE"
      ext_id: "19e46138-dcd2-4976-9e9c-51fd9e766d76"
    input_parameters:
      - name: "message"
        value: "hello-updated"
  register: result
  ignore_errors: true

- name: Delete action template
  nutanix.ncp.ntnx_action_templates_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "cc9b0a1f-7d9c-4b06-9c9e-0c7b1d2e3f4a"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - Response for creating, updating, or deleting action template.
    - If C(wait) is true and the operation is Create or Update, it will contain the action template details.
    - If C(wait) is false or the operation is Delete, it will contain the task details.
  returned: always
  type: dict
  sample:
    {
      "action_type_reference": {
          "ext_id": "19e46138-dcd2-4976-9e9c-51fd9e766d76",
          "name": null,
          "reference_domain": null,
          "type": "ACTION_TYPE"
      },
      "creation_user_metadata": null,
      "description": "Action template created by Ansible",
      "display_name": "ansible_action_template",
      "ext_id": "cc9b0a1f-7d9c-4b06-9c9e-0c7b1d2e3f4a",
      "input_parameters": [
          {
              "name": "message",
              "value": "hello"
          }
      ],
      "is_enabled": true,
      "is_hidden": false,
      "is_system_generated": false,
      "labels": [
          "ansible"
      ],
      "links": null,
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
    - The external ID of the action template.
  returned: always
  type: str
  sample: "cc9b0a1f-7d9c-4b06-9c9e-0c7b1d2e3f4a"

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
  sample: "Api Exception raised while creating action template"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.devops.api_client import (  # noqa: E402
    get_action_templates_api_instance,
    get_etag,
)
from ..module_utils.v4.devops.helpers import get_action_template  # noqa: E402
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
    import ntnx_devops_py_client as devops_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as devops_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    entity_reference_spec = dict(
        type=dict(type="str", required=True),
        name=dict(type="str", required=False),
        ext_id=dict(type="str", required=True),
        reference_domain=dict(type="str", required=False),
    )

    input_parameter_spec = dict(
        name=dict(type="str", required=False),
        value=dict(type="str", required=False),
    )

    creation_user_metadata_spec = dict(
        owner_reference_id=dict(type="str", required=False),
        owner_user_name=dict(type="str", required=False),
        project_reference_id=dict(type="str", required=False),
        project_name=dict(type="str", required=False),
        category_ids=dict(type="list", elements="str", required=False),
    )

    module_args = dict(
        ext_id=dict(type="str"),
        display_name=dict(type="str"),
        description=dict(type="str"),
        action_type_reference=dict(
            type="dict",
            options=entity_reference_spec,
            obj=devops_sdk.EntityReference,
        ),
        input_parameters=dict(
            type="list",
            elements="dict",
            options=input_parameter_spec,
            obj=devops_sdk.KVStringPair,
        ),
        is_system_generated=dict(type="bool"),
        labels=dict(type="list", elements="str"),
        is_enabled=dict(type="bool"),
        is_hidden=dict(type="bool"),
        creation_user_metadata=dict(
            type="dict",
            options=creation_user_metadata_spec,
            obj=devops_sdk.Metadata,
        ),
    )
    return module_args


def create_action_template(module, api_instance, result):
    validate_required_params(module, ["display_name", "action_type_reference"])
    sg = SpecGenerator(module)
    default_spec = devops_sdk.ActionTemplate()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating create action template spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_action_template(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating action template",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        ext_id = get_entity_ext_id_from_task(task_status)
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_action_template(module, api_instance, ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for action template"
                ),
                msg="Failed to get entity ext_id from task for action template",
            )
    result["changed"] = True


def check_action_template_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_action_template(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    old_spec = get_action_template(module, api_instance, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating action template", **result
        )
    kwargs = {"if_match": etag}
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(old_spec))
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating update action template spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_action_template_idempotency(old_spec.to_dict(), update_spec.to_dict()):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    resp = None
    try:
        resp = api_instance.update_action_template_by_id(
            extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating action template",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_action_template(module, api_instance, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_action_template(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Action template with ext_id:{0} will be deleted.".format(
            ext_id
        )
        return

    old_spec = get_action_template(module, api_instance, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting action template", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_action_template_by_id(extId=ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting action template",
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
            ("state", "present", ("display_name", "ext_id"), True),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_devops_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_action_templates_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_action_template(module, api_instance, result)
        else:
            create_action_template(module, api_instance, result)
    else:
        delete_action_template(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
