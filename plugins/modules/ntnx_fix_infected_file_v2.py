#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_fix_infected_file_v2
short_description: Manage security of an infected file on a Nutanix file server
version_added: "2.7.0"
description:
    - Perform a security action on an infected file with the given external identifier.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Fix an infected file) -
      Required Roles: File Server Security Admin, Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will perform the security action on the infected file.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    file_server_ext_id:
        description:
            - The external identifier of the file server.
        type: str
        required: true
    ext_id:
        description:
            - The external identifier of the infected file.
        type: str
        required: true
    action:
        description:
            - Security action to perform on the infected file.
        type: str
        required: true
        choices:
            - RESCAN
            - RESET
            - QUARANTINE
            - UNQUARANTINE
    wait:
        description:
            - Wait for the task to complete.
        type: bool
        required: false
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
- name: Quarantine an infected file
  nutanix.ncp.ntnx_fix_infected_file_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "be78c879-2fb7-4d66-af3e-8dd5d3c6fe7b"
    ext_id: "f69265ce-6a66-422f-a903-d8fc28727823"
    action: QUARANTINE
  register: result
  ignore_errors: true

- name: Rescan an infected file
  nutanix.ncp.ntnx_fix_infected_file_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "be78c879-2fb7-4d66-af3e-8dd5d3c6fe7b"
    ext_id: "f69265ce-6a66-422f-a903-d8fc28727823"
    action: RESCAN
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for the security action on the infected file.
        - If C(wait) is true, it will contain the final task payload after completion.
        - If C(wait) is false, it will contain the initial task details.
    returned: always
    type: dict
    sample:
        {
            "cluster_ext_ids": [
                "00061fa4-ef93-7dd8-185b-ac1f6b6f97e2"
            ],
            "completed_time": "2027-01-15T06:26:51.524581+00:00",
            "created_time": "2027-01-15T06:26:47.167906+00:00",
            "entities_affected": [
                {
                    "ext_id": "f69265ce-6a66-422f-a903-d8fc28727823",
                    "name": "infected-file",
                    "rel": "files:config:infected-file"
                }
            ],
            "error_messages": null,
            "ext_id": "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209",
            "is_cancelable": false,
            "last_updated_time": "2027-01-15T06:26:51.524581+00:00",
            "legacy_error_message": null,
            "operation": "FixInfectedFile",
            "operation_description": "Manage security of an infected file",
            "owned_by": {
                "ext_id": "00000000-0000-0000-0000-000000000000",
                "name": "admin"
            },
            "parent_task": null,
            "progress_percentage": 100,
            "started_time": "2027-01-15T06:26:47.185754+00:00",
            "status": "SUCCEEDED",
            "sub_steps": null,
            "sub_tasks": null,
            "warnings": null
        }
task_ext_id:
    description:
        - The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
ext_id:
    description:
        - The external ID of the infected file.
    returned: always
    type: str
    sample: "f69265ce-6a66-422f-a903-d8fc28727823"
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: true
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
    returned: When there is an error or in check mode operation
    type: str
    sample: "Api Exception raised while performing security action on infected file"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_etag,
    get_infected_files_api_instance,
)
from ..module_utils.v4.files.helpers import get_infected_file  # noqa: E402
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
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
    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        file_server_ext_id=dict(type="str", required=True),
        ext_id=dict(type="str", required=True),
        action=dict(
            type="str",
            required=True,
            choices=["RESCAN", "RESET", "QUARANTINE", "UNQUARANTINE"],
            obj=files_sdk.InfectedFileActionType,
        ),
    )
    return module_args


def fix_infected_file(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id

    sg = SpecGenerator(module)
    default_spec = files_sdk.InfectedFileFixSpec()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating fix infected file spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    current = get_infected_file(module, api_instance, ext_id, file_server_ext_id)
    etag = get_etag(data=current)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for fixing infected file", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.fix_infected_file(
            fileServerExtId=file_server_ext_id, extId=ext_id, body=spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while performing security action on infected file",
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
            msg=missing_required_lib("ntnx_files_py_client"),
            exception=SDK_IMP_ERROR,
        )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_infected_files_api_instance(module)
    fix_infected_file(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
