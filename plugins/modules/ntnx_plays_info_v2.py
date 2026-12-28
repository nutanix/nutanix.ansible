#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_plays_info_v2
short_description: Fetch plays (playbook execution results) info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about plays (playbook execution results) in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific play.
    - If C(ext_id) is not provided, list multiple plays optionally filtered, paginated, or fetched in full.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get play by ext_id) -
      Required Roles: Aiops Full Access With Share, Aiops Full Access Without Share, Aiops View Only, Intelligent Ops Admin, NCM Admin,
      NCM Viewer, Self Executed Play Viewer
    - >-
      B(List all the plays) -
      Required Roles: Aiops Full Access With Share, Aiops Full Access Without Share, Aiops View Only, Intelligent Ops Admin, NCM Admin,
      NCM Viewer, Self Executed Play Viewer
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=devops)"
options:
    ext_id:
        description:
            - The External ID of the play (playbook execution result entity).
            - If provided, the details of the specific play are fetched.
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
- name: Get play using ext_id
  nutanix.ncp.ntnx_plays_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "d85ef6d4-bd69-4c40-a77e-597a2e62751f"
  register: result
  ignore_errors: true

- name: List all plays
  nutanix.ncp.ntnx_plays_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result
  ignore_errors: true

- name: List plays with filter
  nutanix.ncp.ntnx_plays_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    filter: "executionStatus eq Schema.Enums.ExecutionStatus'SUCCEEDED'"
  register: result
  ignore_errors: true

- name: List plays with limit
  nutanix.ncp.ntnx_plays_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    limit: 1
  register: result
  ignore_errors: true

- name: List all plays with fetch_all
  nutanix.ncp.ntnx_plays_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix PC plays info v4 API.
        - It can be a single play if External ID is provided.
        - List of multiple plays if External ID is not provided with optional filter, limit, or fetch_all.
    returned: always
    type: dict
    sample:
        {
            "action_results": [
                {
                    "action_reference": {
                        "ext_id": "7b1a2c3d-4e5f-6a7b-8c9d-0e1f2a3b4c5d",
                        "name": "Send Email"
                    },
                    "execution_status": "SUCCEEDED"
                }
            ],
            "execution_end_time": "2026-12-28T06:26:51.524581+00:00",
            "execution_start_time": "2026-12-28T06:26:47.167906+00:00",
            "execution_status": "SUCCEEDED",
            "execution_user_ext_id": "00000000-0000-0000-0000-000000000000",
            "ext_id": "d85ef6d4-bd69-4c40-a77e-597a2e62751f",
            "overall_execution_status": "SUCCEEDED",
            "playbook_reference": {
                "ext_id": "f28e7475-f835-42ef-ac35-ecbc48d5421e",
                "name": "example-playbook"
            },
            "playbook_snapshot": {
                "name": "example-playbook",
                "playbook_type": "MANUAL"
            },
            "provider": "ON_PREM",
            "trigger_results": [
                {
                    "display_name": "Manual Trigger"
                }
            ]
        }
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: false
error:
    description: This field typically holds information about if the task have errors that occurred during the task execution
    type: str
    returned: when an error occurs
failed:
    description: This field typically holds information about if the task have failed
    returned: always
    type: bool
    sample: false
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Api Exception raised while fetching plays info"
ext_id:
    description: The External ID of the play.
    type: str
    returned: when external ID is provided
    sample: "d85ef6d4-bd69-4c40-a77e-597a2e62751f"
total_available_results:
    description: The total number of available plays in PC.
    type: int
    returned: when all plays are fetched
    sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.devops.api_client import get_plays_api_instance  # noqa: E402
from ..module_utils.v4.devops.helpers import get_play  # noqa: E402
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


def get_play_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_play(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_plays(module, api_instance, result):
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating plays info spec", **result)

    try:
        resp = list_entities(
            api_instance.get_plays,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching plays info",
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
    api_instance = get_plays_api_instance(module)
    if module.params.get("ext_id"):
        get_play_using_ext_id(module, api_instance, result)
    else:
        get_plays(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
