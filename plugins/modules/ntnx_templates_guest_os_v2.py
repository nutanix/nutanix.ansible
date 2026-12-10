#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2024, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
module: ntnx_templates_guest_os_v2
short_description: Manage guest OS updates for Nutanix AHV templates.
description:
    - This module allows you to initiate, complete, or cancel guest OS updates for Nutanix AHV templates.
    - This module uses PC v4 APIs based SDKs
version_added: "2.0.0"
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Initiate guest OS update) -
      Required Roles: Prism Admin, Super Admin, Virtual Machine Admin
    - >-
      B(Complete guest OS update) -
      Required Roles: Prism Admin, Super Admin, Virtual Machine Admin
    - >-
      B(Cancel guest OS update) -
      Required Roles: Prism Admin, Super Admin, Virtual Machine Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=vmm)"
options:
    state:
        description:
            - The state of the guest OS update.
        type: str
        choices: ['start', 'cancel', 'finish']
        default: start
    template_ext_id:
        description:
            - The identifier of a Template.
            - required for all states.
        type: str
        required: true
    version_id:
        description:
            - The identifier of a Template Version.
            - Can be passed only when state is start.
        type: str
        required: false
    version_name:
        description:
            - The user defined name of a Template Version.
            - required for finish state to complete guest OS update.
        type: str
    version_description:
        description:
            - The user defined description of a Template Version.
            - required for finish state to complete guest OS update.
        type: str
    is_active_version:
        description:
            - Specify whether to mark the Template Version as active or not.
              The newly created Version during Template Creation, updating
              or Guest OS updating is set to Active by default unless specified otherwise.
        type: bool
extends_documentation_fragment:
      - nutanix.ncp.ntnx_credentials
      - nutanix.ncp.ntnx_operations_v2
      - nutanix.ncp.ntnx_logger
      - nutanix.ncp.ntnx_proxy_v2
author:
 - Gevorg Khachatryan (@Gevorg-Khachatryan-97)
 - Alaa Bishtawi (@alaa-bish)
"""

EXAMPLES = r"""
- name: initiate_guest_os_update
  nutanix.ncp.ntnx_templates_guest_os_v2:
    template_ext_id: "{{ template1_ext_id }}"
    version_id: "{{version1_ext_id}}"
    state: start
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false

- name: cancel guest_os_update
  nutanix.ncp.ntnx_templates_guest_os_v2:
    template_ext_id: "{{ template1_ext_id }}"
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: cancel

- name: finish guest_os_update
  nutanix.ncp.ntnx_templates_guest_os_v2:
    template_ext_id: "{{ template1_ext_id }}"
    version_name: "{{ version1_name }}"
    version_description: "{{ version1_description }}"
    is_active_version: "{{ is_active_version }}"
    state: finish
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
"""

RETURN = r"""
response:
    description: Task status details for the guest OS update operation.
    type: dict
    returned: always
    sample:
        {
            "app_name": null,
            "batch_summary": null,
            "cluster_ext_ids": null,
            "completed_time": "2025-11-24T13:33:47.575229+00:00",
            "completion_details": null,
            "created_time": "2025-11-24T13:33:41.930110+00:00",
            "entities_affected": [
                {
                    "ext_id": "a189abcb-e5e6-4392-b5ed-07807dad9525",
                    "name": "NrCQvMfvacvRansible-agtemplate",
                    "rel": "vmm:content:template"
                },
                {
                    "ext_id": "a8de76f8-2f86-41e2-52de-8b8c16d666cf",
                    "name": "Template-update-os_NrCQvMfvacvRansibl_Initial Version",
                    "rel": "vmm:ahv:config:vm"
                }
            ],
            "error_messages": null,
            "ext_id": "ZXJnb24=:58f65d7e-c841-4c4b-9c7a-198e351003aa",
            "is_background_task": false,
            "is_cancelable": false,
            "last_updated_time": "2025-11-24T13:33:47.575228+00:00",
            "legacy_error_message": null,
            "number_of_entities_affected": 2,
            "number_of_subtasks": 2,
            "operation": "kVmTemplateInitiateGuestChanges",
            "operation_description": "Initiate Guest OS Update",
            "owned_by": {
                "ext_id": "00000000-0000-0000-0000-000000000000",
                "name": "admin"
            },
            "parent_task": null,
            "progress_percentage": 100,
            "resource_links": null,
            "root_task": null,
            "started_time": "2025-11-24T13:33:41.940967+00:00",
            "status": "SUCCEEDED",
            "sub_steps": null,
            "sub_tasks": [
                {
                    "ext_id": "ZXJnb24=:0b3fa79e-bbae-409a-87bd-360860f7f7ba",
                    "href": "https://10.99.83.66:9440/api/prism/v4.2/config/tasks/ZXJnb24=:0b3fa79e-bbae-409a-87bd-360860f7f7ba",
                    "rel": "subtask"
                },
                {
                    "ext_id": "ZXJnb24=:070ce320-235f-4359-9575-0b2cae8af6d6",
                    "href": "https://10.99.83.66:9440/api/prism/v4.2/config/tasks/ZXJnb24=:070ce320-235f-4359-9575-0b2cae8af6d6",
                    "rel": "subtask"
                }
            ],
            "warnings": null
        }
task_ext_id:
    description: The unique identifier of the task for the guest OS update operation.
    type: str
    returned: always
    sample: "ZXJnb24=:0e040d14-5dcf-5302-8b48-d3c6cf115cd1"
changed:
    description: This indicates whether the task resulted in any changes
    type: bool
    returned: always
    sample: true
failed:
    description: This field typically holds information about if the task have failed
    returned: always
    type: bool
    sample: false
template_ext_id:
    description: Template external ID of the template.
    type: str
    returned: always
    sample: "0005b6b1-0b3b-4b3b-8b3b-0b3b4b3b4b3b"
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error or check mode operation
    type: str
    sample: "Failed generating initiate guest os update spec"
error:
    description: The error message if any.
    type: str
    returned: when error occurs
"""

import traceback  # noqa: E402
import warnings  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
    validate_required_params,
)
from ..module_utils.v4.vmm.api_client import (  # noqa: E402
    get_etag,
    get_templates_api_instance,
)
from ..module_utils.v4.vmm.helpers import get_template  # noqa: E402

SDK_IMP_ERROR = None
try:
    import ntnx_vmm_py_client as vmm_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as vmm_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        state=dict(type="str", choices=["start", "cancel", "finish"], default="start"),
        template_ext_id=dict(type="str", required=True),
        version_id=dict(type="str", required=False),
        version_name=dict(type="str"),
        version_description=dict(type="str"),
        is_active_version=dict(type="bool"),
    )

    return module_args


def initiate_guest_os_update(module, result):
    templates = get_templates_api_instance(module)
    ext_id = module.params.get("template_ext_id")
    result["template_ext_id"] = ext_id

    current_spec = get_template(module, templates, ext_id)

    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for initiate guest os update", **result
        )

    sg = SpecGenerator(module)
    default_spec = vmm_sdk.InitiateGuestUpdateSpec()
    spec, err = sg.generate_spec(obj=default_spec)

    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating initiate guest os update spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        result["msg"] = "Guest OS update will be initiated"
        return

    kwargs = {"if_match": etag}

    try:
        resp = templates.initiate_guest_update(extId=ext_id, body=spec, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while initiating guest os update",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())

    if task_ext_id and module.params.get("wait"):
        task = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task.to_dict())

    result["changed"] = True


def complete_guest_os_update(module, result):
    validate_required_params(module, ["version_name", "version_description"])
    templates = get_templates_api_instance(module)
    ext_id = module.params.get("template_ext_id")
    result["template_ext_id"] = ext_id

    current_spec = get_template(module, templates, ext_id)

    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for complete guest os update", **result
        )

    sg = SpecGenerator(module)
    default_spec = vmm_sdk.CompleteGuestUpdateSpec()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating complete guest os update spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        result["msg"] = "Guest OS update will be completed"
        return

    kwargs = {"if_match": etag}

    try:
        resp = templates.complete_guest_update(extId=ext_id, body=spec, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while completing guest os update",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())

    if task_ext_id and module.params.get("wait"):
        task = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task.to_dict())

    result["changed"] = True


def cancel_guest_os_update(module, result):
    templates = get_templates_api_instance(module)
    ext_id = module.params.get("template_ext_id")
    result["template_ext_id"] = ext_id

    current_spec = get_template(module, templates, ext_id)

    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for initiate guest os update", **result
        )

    kwargs = {"if_match": etag}

    try:
        resp = templates.cancel_guest_update(extId=ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while initiating guest os update",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())

    if task_ext_id and module.params.get("wait"):
        task = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task.to_dict())

    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_vmm_py_client"), exception=SDK_IMP_ERROR
        )

    remove_param_with_none_value(module.params)
    result = {
        "changed": False,
        "error": None,
        "response": None,
    }
    state = module.params["state"]
    if state == "start":
        initiate_guest_os_update(module, result)
    elif state == "finish":
        complete_guest_os_update(module, result)
    else:
        cancel_guest_os_update(module, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
