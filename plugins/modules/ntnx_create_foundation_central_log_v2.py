#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_create_foundation_central_log_v2
short_description: Create a Foundation Central log bundle
version_added: "2.7.0"
description:
    - Create a Foundation Central log bundle for a given time window.
    - This is a one-shot action that triggers a task to collect the logs.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create a Foundation Central log bundle) -
      Required Roles: Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=life_cycle_management)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will create a Foundation Central log bundle.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    start_time:
        description:
            - Start of the time window for the Foundation Central log collection.
            - The log collection API gathers logs generated at or after this time.
            - The UTC date and time in ISO-8601 format.
        type: str
        required: false
    end_time:
        description:
            - End of the time window for the Foundation Central log collection.
            - The log collection API gathers logs generated up to this time.
            - The UTC date and time in ISO-8601 format.
        type: str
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
- name: Create a Foundation Central log bundle for a time window
  nutanix.ncp.ntnx_create_foundation_central_log_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    start_time: "2027-01-01T00:00:00+00:00"
    end_time: "2027-01-02T00:00:00+00:00"
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for creating the Foundation Central log bundle.
        - If C(wait) is true, it will contain the final task payload after completion.
        - If C(wait) is false, it will contain the initial task details.
    type: dict
    returned: always
    sample:
        {
            "completed_time": "2027-01-02T05:31:44.875612+00:00",
            "created_time": "2027-01-02T05:31:44.382175+00:00",
            "entities_affected": [
                {
                    "ext_id": "a4c0a5d2-6e2f-4a52-9d3e-5d7b1f1c8e11",
                    "rel": "lifecycle:serviceability:foundation-central-log"
                }
            ],
            "ext_id": "ZXJnb24=:f1e19e35-8c51-53f5-a699-70dd11f8724d",
            "operation": "CreateFoundationCentralLog",
            "progress_percentage": 100,
            "status": "SUCCEEDED"
        }
task_ext_id:
    description: The external ID of the task.
    type: str
    returned: when the Foundation Central log bundle creation is triggered
    sample: "ZXJnb24=:f1e19e35-8c51-53f5-a699-70dd11f8724d"
changed:
    description: This indicates whether the task resulted in any changes
    type: bool
    returned: always
    sample: true
error:
    description: This indicates the error message if any error occurred
    type: str
    returned: When an error occurs
failed:
    description: This indicates whether the task failed
    type: bool
    returned: always
    sample: false
msg:
    description: This indicates the message if any message occurred
    type: str
    returned: When there is an error
    sample: "Api Exception raised while creating Foundation Central log bundle"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.lcm.api_client import (  # noqa: E402
    get_foundation_central_logs_api_instance,
)
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
)

SDK_IMP_ERROR = None
try:
    import ntnx_lifecycle_py_client as lifecycle_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as lifecycle_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        start_time=dict(type="str"),
        end_time=dict(type="str"),
    )
    return module_args


def create_foundation_central_log(module, result, api_instance):
    sg = SpecGenerator(module)
    default_spec = lifecycle_sdk.FoundationCentralLog()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating spec for creating Foundation Central log bundle",
            **result,
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_foundation_central_log(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating Foundation Central log bundle",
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
            msg=missing_required_lib("ntnx_lifecycle_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {
        "changed": False,
        "failed": False,
        "response": None,
    }
    api_instance = get_foundation_central_logs_api_instance(module)
    create_foundation_central_log(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
