#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_action_types_info_v2
short_description: Fetch action types info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about action types in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific action type.
    - If C(ext_id) is not provided, list multiple action types optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get the action type by ext_id) -
      Required Roles: Action Service User, Intelligent Ops Admin, NCM Admin, NCM Viewer
    - >-
      B(List all the action types) -
      Required Roles: Action Service User, Intelligent Ops Admin, NCM Admin, NCM Viewer
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=devops)"
options:
    ext_id:
        description:
            - The external ID of the action type.
            - If provided, the module fetches the details of the specific action type.
        type: str
extends_documentation_fragment:
    - nutanix.ncp.ntnx_credentials
    - nutanix.ncp.ntnx_info_v2
    - nutanix.ncp.ntnx_logger
    - nutanix.ncp.ntnx_proxy_v2
author:
    - Abhinav Bansal (@abhinavbansal29)
    - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Get action type using ext_id
  nutanix.ncp.ntnx_action_types_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "2e40ff57-20aa-4d2b-b179-298db969c20d"
  register: result

- name: List all action types
  nutanix.ncp.ntnx_action_types_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result

- name: List action types with filter
  nutanix.ncp.ntnx_action_types_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    filter: "name eq 'VM_Action'"
  register: result

- name: List action types with limit
  nutanix.ncp.ntnx_action_types_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    limit: 1
  register: result

- name: List all action types with fetch_all
  nutanix.ncp.ntnx_action_types_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    fetch_all: true
  register: result
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix action types info v4 API.
        - The host for this API is Prism Central.
        - It can be a single action type if external ID is provided.
        - List of multiple action types if external ID is not provided with optional filter, limit, or fetch_all.
    returned: always
    type: dict
    sample:
        {
            "capability": "NONE",
            "description": "Executes a shell script on the target VM.",
            "display_name": "Execute Shell Command",
            "ext_id": "a1b2c3d4-1111-2222-3333-444455556666",
            "help_message": "Ensure the guest agent is installed on the target VM.",
            "help_message_severity": "INFO",
            "input_parameters": [
                {
                    "display_name": "Script",
                    "is_primary": true,
                    "name": "script"
                }
            ],
            "is_enabled": true,
            "is_hidden": false,
            "is_restricted_to_cvm_execution": false,
            "is_retriable": false,
            "labels": [
                "VM"
            ],
            "name": "ExecuteShellCommand",
            "output_parameters": [
                {
                    "display_name": "Exit Code",
                    "is_primary": false,
                    "name": "exitCode"
                }
            ],
            "rate_control": {
                "type": "NONE",
                "value": 0
            },
            "supported_hypervisors": [
                "AHV"
            ],
            "version": 1
        }
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: false
error:
    description: This field typically holds information about if the task have errors that occurred during the task execution
    returned: when an error occurs
    type: str
failed:
    description: This field typically holds information about if the task have failed
    returned: always
    type: bool
    sample: false
ext_id:
    description: The external ID of the action type.
    returned: when external ID is provided
    type: str
    sample: "a1b2c3d4-1111-2222-3333-444455556666"
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Api Exception raised while fetching action types info"
total_available_results:
    description: The total number of available action types in PC.
    returned: when all action types are fetched
    type: int
    sample: 25
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.devops.api_client import (  # noqa: E402
    get_action_types_api_instance,
)
from ..module_utils.v4.devops.helpers import get_action_type  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    list_entities,
    raise_api_exception,
    strip_internal_attributes,
)

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        ext_id=dict(type="str"),
    )
    return module_args


def get_action_type_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_action_type(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_action_types(module, api_instance, result):
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating action types info spec", **result)

    try:
        resp = list_entities(
            api_instance.get_action_types,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching action types info",
        )

    resp = strip_internal_attributes(resp.to_dict())
    total_available_results = resp.get("metadata").get("total_available_results")
    result["total_available_results"] = total_available_results
    resp = resp.get("data")

    if not resp:
        resp = []
    result["response"] = resp


def run_module():
    module = BaseInfoModule(
        argument_spec=get_module_spec(),
        supports_check_mode=False,
        mutually_exclusive=[
            ("ext_id", "filter"),
        ],
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    api_instance = get_action_types_api_instance(module)
    if module.params.get("ext_id"):
        get_action_type_using_ext_id(module, api_instance, result)
    else:
        get_action_types(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
