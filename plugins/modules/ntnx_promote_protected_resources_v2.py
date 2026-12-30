#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2025, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_promote_protected_resources_v2
short_description: Module to promote a protected resource in Nutanix Prism Central.
version_added: 2.1.0
description:
  - This module can be used to promote a protected resource in Nutanix Prism Central.
  - Supported only for protected resources that have synchronous protection policies.
  - Promote VM will create new VM in the secondary site (PC) for the given VM external ID.
  - Promote VG will create new VG in the another local cluster registered under same PC for the given VG external ID.
  - Promote VM uses secondary site PC IP and its credentials in C(nutanix_host) where Promote VG uses primary site PC IP.
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Promote protected resource) -
      Required Roles: Disaster Recovery Admin, Prism Admin, Project Manager, Super Admin, Self-Service Admin (deprecated)
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=dataprotection)"
options:
  state:
    description:
      - State of the module.
      - If state is present, the module will promote a protected resource.
      - If state is not present, the module will fail.
    type: str
    choices:
      - present
    default: present
  ext_id:
    description:
      - The external identifier of a protected VM or volume group.
    type: str
    required: true
  wait:
    description:
      - Wait for the task to complete.
    type: bool
    required: false
    default: True
  nutanix_host:
    description:
      - Remote Prism central hostname or IP address
      - C(nutanix_host). If not set then the value of the C(NUTANIX_HOST), environment variable is used.
      - In case of VG it is primary PC but in case of VM it is secondary PC.
    type: str
    required: true
  nutanix_port:
    description:
      - Remote Prism central port
      - C(nutanix_port). If not set then the value of the C(NUTANIX_PORT), environment variable is used.
    type: str
    default: "9440"
  nutanix_username:
    description:
      - Remote Prism central username
      - C(nutanix_username). If not set then the value of the C(NUTANIX_USERNAME), environment variable is used.
    type: str
    required: false
  nutanix_password:
    description:
      - Remote Prism central password
      - C(nutanix_password). If not set then the value of the C(NUTANIX_PASSWORD), environment variable is used.
    type: str
    required: false
  nutanix_api_key:
    description:
      - Remote Prism central API key. Created using Service Account API Key in Prism Central.
      - C(nutanix_api_key). If not set then the value of the C(NUTANIX_API_KEY), environment variable is used.
    type: str
    required: false
extends_documentation_fragment:
  - nutanix.ncp.ntnx_credentials
  - nutanix.ncp.ntnx_operations_v2
  - nutanix.ncp.ntnx_logger
  - nutanix.ncp.ntnx_proxy_v2
author:
  - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Promote VM
  nutanix.ncp.ntnx_promote_protected_resources_v2:
    nutanix_host: "{{ secondary_site_pc_ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: true  # set to false for clusters using a self-signed certificate
    ext_id: "1ca2963d-77b6-453a-ae23-2c19e7a954a3"
  register: result
  ignore_errors: true

- name: Promote VG
  nutanix.ncp.ntnx_promote_protected_resources_v2:
    nutanix_host: "{{ primary_site_pc_ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: true  # set to false for clusters using a self-signed certificate
    ext_id: "1ca2963d-77b6-453a-ae23-2c19e7a954a3"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description: Task response for promoting a protected resource.
  returned: always
  type: dict
  sample:
    {
      "cluster_ext_ids": [
          "00062aa9-5634-d950-185b-ac1f6b6f97e2"
      ],
      "completed_time": "2025-01-14T08:03:14.995979+00:00",
      "completion_details": [
          {
              "name": "promotedVmExtId",
              "value": "655ea7b5-22f6-4989-9820-4992f8165bc1"
          }
      ],
      "created_time": "2025-01-14T08:03:03.027768+00:00",
      "entities_affected": null,
      "error_messages": null,
      "ext_id": "ZXJnb24=:3db0a14c-53d4-4b3e-8c86-7417ee9cae43",
      "is_background_task": false,
      "is_cancelable": true,
      "last_updated_time": "2025-01-14T08:03:14.995978+00:00",
      "legacy_error_message": null,
      "number_of_entities_affected": 0,
      "number_of_subtasks": 0,
      "operation": "VmPromote",
      "operation_description": "Promote Virtual Machine",
      "owned_by": {
          "ext_id": "00000000-0000-0000-0000-000000000000",
          "name": "admin"
      },
      "parent_task": null,
      "progress_percentage": 100,
      "root_task": null,
      "started_time": "2025-01-14T08:03:03.089069+00:00",
      "status": "SUCCEEDED",
      "sub_steps": null,
      "sub_tasks": null,
      "warnings": null
    }

changed:
  description: This indicates whether the task resulted in any changes
  returned: always
  type: bool
  sample: true

msg:
  description: This indicates the message if any message occurred
  returned: When there is an error
  type: str
  sample: "Api Exception raised while promoting protected resource"

error:
  description: This field typically holds information about if the task have errors that occurred during the task execution
  returned: When an error occurs
  type: str
  sample: false

failed:
  description: This indicates whether the task failed
  returned: always
  type: bool
  sample: false

ext_id:
  description: The external identifier of the protected resource.
  returned: always
  type: str
  sample: "1ca2963d-77b6-453a-ae23-2c19e7a954a3"

task_ext_id:
  description: The external identifier of the task.
  returned: always
  type: str
  sample: "ZXJnb24=:af298405-1d59-4c28-9b78-f8f94a5adf2d"
"""

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.data_protection.api_client import (  # noqa: E402
    get_protected_resource_api_instance,
)
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
)


def get_module_spec():

    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        ext_id=dict(type="str", required=True),
    )
    return module_args


def promote_protected_resource(module, result):
    protected_resource = get_protected_resource_api_instance(module)
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    resp = None
    try:
        resp = protected_resource.promote_protected_resource(extId=ext_id)

    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while promoting protected resource",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        resp = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )

    remove_param_with_none_value(module.params)
    result = {
        "changed": False,
        "response": None,
        "ext_id": None,
    }
    promote_protected_resource(module, result)

    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
