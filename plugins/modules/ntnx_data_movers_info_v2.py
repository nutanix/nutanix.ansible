#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_data_movers_info_v2
short_description: Fetch data movers info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about data movers in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific data mover.
    - If C(ext_id) is not provided, list multiple data movers optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get Data Mover by ext_id) -
      Required Roles: Backup Admin, Disaster Recovery Admin, Disaster Recovery Viewer, Prism Admin, Prism Viewer, Project Admin, Project Manager,
      Super Admin, Tenant Admin, Tenant Consumer
    - >-
      B(List all the Data Movers) -
      Required Roles: Backup Admin, Disaster Recovery Admin, Disaster Recovery Viewer, Prism Admin, Prism Viewer, Project Admin, Project Manager,
      Super Admin, Tenant Admin, Tenant Consumer
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=data_protection)"
options:
    ext_id:
        description:
            - The External ID of the data mover.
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
- name: Get data mover using ext_id
  nutanix.ncp.ntnx_data_movers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
  register: result
  ignore_errors: true

- name: List all data movers
  nutanix.ncp.ntnx_data_movers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result
  ignore_errors: true

- name: List data movers with filter
  nutanix.ncp.ntnx_data_movers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    filter: "name eq 'data_mover_ansible'"
  register: result
  ignore_errors: true

- name: List data movers with limit
  nutanix.ncp.ntnx_data_movers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    limit: 1
  register: result
  ignore_errors: true

- name: List all data movers with fetch_all
  nutanix.ncp.ntnx_data_movers_info_v2:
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
        - The response from the Nutanix PC data movers info v4 API.
        - It can be a single data mover if External ID is provided.
        - List of multiple data movers if External ID is not provided with optional filter or limit.
    returned: always
    type: dict
    sample:
        {
            "description": "Data mover created by Ansible",
            "ext_id": "773a3f5c-1447-42d4-7664-0668d2991f95",
            "links": null,
            "name": "data_mover_ansible",
            "owner_ext_id": "00000000-0000-0000-0000-000000000000",
            "preferred_protocol": "GRPC",
            "project_ext_id": "00000000-0000-0000-0000-000000000000",
            "tenant_id": null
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

msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Failed generating data movers info spec"

ext_id:
    description: External ID of the data mover.
    returned: when external ID is provided
    type: str
    sample: "773a3f5c-1447-42d4-7664-0668d2991f95"

total_available_results:
    description: The total number of available data movers in PC.
    returned: when all data movers are fetched
    type: int
    sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.data_protection.api_client import (  # noqa: E402
    get_data_mover_api_instance,
)
from ..module_utils.v4.data_protection.helpers import get_data_mover  # noqa: E402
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


def get_data_mover_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_data_mover(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_data_movers(module, api_instance, result):
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating data movers info spec", **result)

    try:
        resp = list_entities(
            api_instance.list_data_movers,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching data movers info",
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
    api_instance = get_data_mover_api_instance(module)
    if module.params.get("ext_id"):
        get_data_mover_using_ext_id(module, api_instance, result)
    else:
        get_data_movers(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
