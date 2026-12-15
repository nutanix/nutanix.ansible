#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_connected_domain_managers_info_v2
short_description: Fetch connected domain managers info
version_added: "2.7.0"
description:
    - This module allows you to fetch information about connected domain managers in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific connected domain manager.
    - If C(ext_id) is not provided, list multiple connected domain managers optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get connected Domain Manager summary by ID) -
      Required Roles: Cluster Admin, Cluster Viewer, Disaster Recovery Admin, Disaster Recovery Viewer,
      Domain Manager Admin, Domain Manager Viewer, Internal Super Admin, Prism Admin, Prism Viewer, Project Admin,
      Project Manager, Service Provider Admin, Super Admin, Tenant Admin, Tenant Consumer, Virtual Machine Admin
    - >-
      B(List local and connected Domain Manager summaries) -
      Required Roles: Cluster Admin, Cluster Viewer, Disaster Recovery Admin, Disaster Recovery Viewer,
      Domain Manager Admin, Domain Manager Viewer, Internal Super Admin, Prism Admin, Prism Viewer, Project Admin,
      Project Manager, Service Provider Admin, Super Admin, Tenant Admin, Tenant Consumer, Virtual Machine Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=prism)"
options:
    ext_id:
        description:
            - The external identifier of the domain manager (Prism Central) resource.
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
- name: Get connected domain manager using ext_id
  nutanix.ncp.ntnx_connected_domain_managers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "00000000-0000-0000-0000-000000000000"
  register: result
  ignore_errors: true

- name: List all connected domain managers
  nutanix.ncp.ntnx_connected_domain_managers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result
  ignore_errors: true

- name: List connected domain managers with filter
  nutanix.ncp.ntnx_connected_domain_managers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    filter: "name eq 'domain_manager_name'"
  register: result
  ignore_errors: true

- name: List connected domain managers with limit
  nutanix.ncp.ntnx_connected_domain_managers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    limit: 1
  register: result
  ignore_errors: true

- name: List all connected domain managers with fetch_all
  nutanix.ncp.ntnx_connected_domain_managers_info_v2:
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
        - The response from the Nutanix PC connected domain managers info v4 API.
        - It can be a single connected domain manager if External ID is provided.
        - List of multiple connected domain managers if External ID is not provided with optional filter or limit.
    returned: always
    type: dict
    sample:
        {
            "connectivity_status": "CONNECTED",
            "domain_manager_uuid": "e0df8d6c-cca8-4c58-a48b-8f161cd373cb",
            "ext_id": "e0df8d6c-cca8-4c58-a48b-8f161cd373cb",
            "is_shared_with_all_projects": true,
            "links": null,
            "name": "PC_10.37.160.52",
            "tenant_id": null,
            "type": "PC",
            "version": "pc.7.5.1"
        }
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: false
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Api Exception raised while fetching connected domain managers info"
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
    description: External ID of the connected domain manager
    type: str
    returned: when external ID is provided
    sample: "e0df8d6c-cca8-4c58-a48b-8f161cd373cb"
total_available_results:
    description: The total number of available connected domain managers in PC.
    type: int
    returned: when all connected domain managers are fetched
    sample: 2
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.prism.helpers import get_connected_domain_manager  # noqa: E402
from ..module_utils.v4.prism.pc_api_client import (  # noqa: E402
    get_domain_manager_api_instance,
)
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


def get_connected_domain_manager_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_connected_domain_manager(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_connected_domain_managers(module, api_instance, result):
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating connected domain managers info spec", **result
        )

    try:
        resp = list_entities(
            api_instance.list_connected_domain_managers,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching connected domain managers info",
        )

    resp = strip_internal_attributes(resp.to_dict())
    total_available_results = resp.get("metadata", {}).get("total_available_results")
    result["total_available_results"] = total_available_results
    data = resp.get("data") or []
    result["response"] = data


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
    api_instance = get_domain_manager_api_instance(module)
    if module.params.get("ext_id"):
        get_connected_domain_manager_using_ext_id(module, api_instance, result)
    else:
        get_connected_domain_managers(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
