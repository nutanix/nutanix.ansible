#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_trigger_types_info_v2
short_description: Fetch trigger types info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about trigger types in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific trigger type.
    - If C(ext_id) is not provided, list multiple trigger types optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get trigger type by ext_id) -
      Required Roles: Action Service User, Intelligent Ops Admin, NCM Admin, NCM Viewer
    - >-
      B(List all the trigger types) -
      Required Roles: Action Service User, Intelligent Ops Admin, NCM Admin, NCM Viewer
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=devops)"
options:
    ext_id:
        description:
            - External ID to uniquely identify a trigger type entity object.
            - If provided, the module fetches details of the specific trigger type.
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
- name: Get trigger type using ext_id
  nutanix.ncp.ntnx_trigger_types_info_v2:
    ext_id: "9f5aec7e-afbd-4970-9f11-cb82d8f0b38f"
  register: result
  ignore_errors: true

- name: List all trigger types
  nutanix.ncp.ntnx_trigger_types_info_v2:
  register: result
  ignore_errors: true

- name: List trigger types with filter
  nutanix.ncp.ntnx_trigger_types_info_v2:
    filter: "isEnabled eq true"
  register: result
  ignore_errors: true

- name: List trigger types with limit
  nutanix.ncp.ntnx_trigger_types_info_v2:
    limit: 1
  register: result
  ignore_errors: true

- name: List all trigger types with fetch_all
  nutanix.ncp.ntnx_trigger_types_info_v2:
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
      - The response from the Nutanix trigger types info v4 API.
      - It can be a single trigger type if External ID is provided.
      - List of multiple trigger types if External ID is not provided with optional filter, limit, or fetch_all.
  returned: always
  type: dict
  sample:
    {
      "description": "Triggers the playbook on a schedule.",
      "display_name": "Schedule",
      "ext_id": "9f5aec7e-afbd-4970-9f11-cb82d8f0b38f",
      "help_message": null,
      "help_message_severity": null,
      "input_parameters": null,
      "is_enabled": true,
      "is_hidden": false,
      "labels": [
          "Scheduling"
      ],
      "name": "schedule",
      "output_parameters": null,
      "trigger_mechanism": null,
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
  description: External ID of the trigger type.
  returned: when external ID is provided
  type: str
  sample: "9f5aec7e-afbd-4970-9f11-cb82d8f0b38f"
msg:
  description: This indicates the message if any message occurred
  returned: When there is an error
  type: str
  sample: "Api Exception raised while fetching trigger types info"
total_available_results:
  description: The total number of available trigger types in PC.
  returned: when all trigger types are fetched
  type: int
  sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.devops.api_client import (  # noqa: E402
    get_trigger_types_api_instance,
)
from ..module_utils.v4.devops.helpers import get_trigger_type  # noqa: E402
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


def get_trigger_type_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_trigger_type(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_trigger_types(module, api_instance, result):

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating trigger types info spec", **result)

    try:
        resp = list_entities(
            api_instance.get_trigger_types,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching trigger types info",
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
    api_instance = get_trigger_types_api_instance(module)
    if module.params.get("ext_id"):
        get_trigger_type_using_ext_id(module, api_instance, result)
    else:
        get_trigger_types(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
