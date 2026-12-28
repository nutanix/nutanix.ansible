#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_action_templates_info_v2
short_description: Fetch action templates info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about action templates in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific action template.
    - If C(ext_id) is not provided, list multiple action templates optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get action template by ext_id) -
      Required Roles: Aiops Full Access With Share, Aiops Full Access Without Share, Aiops View Only, Intelligent Ops Admin, NCM Admin, NCM Viewer,
      System Action Template Viewer
    - >-
      B(List all the action templates) -
      Required Roles: Aiops Full Access With Share, Aiops Full Access Without Share, Aiops View Only, Intelligent Ops Admin, NCM Admin, NCM Viewer,
      System Action Template Viewer
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=devops)"
options:
    ext_id:
        description:
            - The external ID of the action template.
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
- name: Get action template using ext_id
  nutanix.ncp.ntnx_action_templates_info_v2:
    ext_id: "cc9b0a1f-7d9c-4b06-9c9e-0c7b1d2e3f4a"
  register: result
  ignore_errors: true

- name: List all action templates
  nutanix.ncp.ntnx_action_templates_info_v2:
  register: result
  ignore_errors: true

- name: List action templates with filter
  nutanix.ncp.ntnx_action_templates_info_v2:
    filter: "displayName eq 'ansible_action_template'"
  register: result
  ignore_errors: true

- name: List action templates with limit
  nutanix.ncp.ntnx_action_templates_info_v2:
    limit: 1
  register: result
  ignore_errors: true

- name: List all action templates with fetch_all
  nutanix.ncp.ntnx_action_templates_info_v2:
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
    - The response from the Nutanix PC action templates info v4 API.
    - It can be a single action template if External ID is provided.
    - List of multiple action templates if External ID is not provided with optional filter or limit.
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

ext_id:
  description: External ID of the action template.
  type: str
  returned: when external ID is provided
  sample: "cc9b0a1f-7d9c-4b06-9c9e-0c7b1d2e3f4a"

total_available_results:
  description: The total number of available action templates in PC.
  type: int
  returned: when all action templates are fetched
  sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.devops.api_client import (  # noqa: E402
    get_action_templates_api_instance,
)
from ..module_utils.v4.devops.helpers import get_action_template  # noqa: E402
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


def get_action_template_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_action_template(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_action_templates(module, api_instance, result):

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating action templates info spec", **result)

    try:
        resp = list_entities(
            api_instance.get_action_templates,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching action templates info",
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
    api_instance = get_action_templates_api_instance(module)
    if module.params.get("ext_id"):
        get_action_template_using_ext_id(module, api_instance, result)
    else:
        get_action_templates(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
