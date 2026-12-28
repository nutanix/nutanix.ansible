#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_playbooks_info_v2
short_description: Fetch playbooks info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about playbooks in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific playbook.
    - If C(ext_id) is not provided, list multiple playbooks optionally filtered or paginated.
    - Playbooks are part of the xplay feature.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get a Playbook by ext_id) -
      Required Roles: Aiops Full Access With Share, Aiops Full Access Without Share, Aiops View Only, Intelligent Ops Admin, NCM Admin, NCM Viewer,
      Out Of Box Playbooks Viewer, Project Manager
    - >-
      B(List all the Playbooks) -
      Required Roles: Aiops Full Access With Share, Aiops Full Access Without Share, Aiops View Only, Intelligent Ops Admin, NCM Admin, NCM Viewer,
      Out Of Box Playbooks Viewer, Project Manager
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=devops)"
options:
    ext_id:
        description:
            - The External ID of the playbook.
            - If provided, the module fetches details of the specific playbook.
        type: str
        required: false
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
- name: Get playbook using ext_id
  nutanix.ncp.ntnx_playbooks_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
  register: result
  ignore_errors: true

- name: List all playbooks
  nutanix.ncp.ntnx_playbooks_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result
  ignore_errors: true

- name: List playbooks with filter
  nutanix.ncp.ntnx_playbooks_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    filter: "name eq 'playbook_ansible'"
  register: result
  ignore_errors: true

- name: List playbooks with limit
  nutanix.ncp.ntnx_playbooks_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    limit: 1
  register: result
  ignore_errors: true

- name: List all playbooks with fetch_all
  nutanix.ncp.ntnx_playbooks_info_v2:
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
    - The response from the Nutanix PC playbooks info v4 API.
    - It can be a single playbook if External ID is provided.
    - List of multiple playbooks if External ID is not provided with optional filter or limit.
  returned: always
  type: dict
  sample:
    {
      "actions": [
        {
          "action_payload": {
            "action_type_reference": {
              "ext_id": "b2c3d4e5-0000-1111-2222-333344445555",
              "name": "Send Email",
              "type": "ACTION_TYPE"
            },
            "display_name": "email_action",
            "input_parameters": [
              {
                "name": "recipient",
                "value": "admin@example.com"
              }
            ],
            "is_enabled": true
          },
          "ext_id": "c3d4e5f6-0000-1111-2222-333344445555",
          "max_retries": 1,
          "should_continue_on_failure": false
        }
      ],
      "check_trigger_validity": true,
      "description": "Playbook created by Ansible",
      "ext_id": "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0",
      "is_enabled": true,
      "is_valid": true,
      "name": "playbook_ansible",
      "triggers": [
        {
          "display_name": "manual_trigger",
          "ext_id": "d4e5f6a7-0000-1111-2222-333344445555",
          "trigger_type_reference": {
            "ext_id": "a1b2c3d4-0000-1111-2222-333344445555"
          }
        }
      ],
      "type": "XPLAY"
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
  description: The External ID of the playbook.
  returned: when external ID is provided
  type: str
  sample: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"

msg:
  description: This indicates the message if any message occurred
  returned: When there is an error
  type: str
  sample: "Api Exception raised while fetching playbooks info"

total_available_results:
  description: The total number of available playbooks in PC.
  returned: when all playbooks are fetched
  type: int
  sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.devops.api_client import get_playbooks_api_instance  # noqa: E402
from ..module_utils.v4.devops.helpers import get_playbook  # noqa: E402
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


def get_playbook_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_playbook(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_playbooks(module, api_instance, result):
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating playbooks info spec", **result)

    try:
        resp = list_entities(
            api_instance.get_playbooks,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching playbooks info",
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
    api_instance = get_playbooks_api_instance(module)
    if module.params.get("ext_id"):
        get_playbook_using_ext_id(module, api_instance, result)
    else:
        get_playbooks(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
