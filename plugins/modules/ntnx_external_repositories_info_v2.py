#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_external_repositories_info_v2
short_description: Fetch external repositories info from Nutanix Prism Central using v4 APIs
version_added: "2.7.0"
description:
    - This module allows you to fetch information about external repositories in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific external repository.
    - If C(ext_id) is not provided, list multiple external repositories optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(View External Repository) -
      Required Roles: Backup Admin, Cluster Admin, Disaster Recovery Admin, Disaster Recovery Viewer, Internal Super Admin,
      Prism Admin, Prism Viewer, Project Admin, Project Manager, Super Admin, Tenant Admin, Tenant Consumer
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=multi_domain_management)"
options:
    ext_id:
        description:
            - The External ID of the external repository.
            - If provided, fetches details of the specific external repository.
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
- name: Get external repository using ext_id
  nutanix.ncp.ntnx_external_repositories_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "2e40ff57-20aa-4d2b-b179-298db969c20d"
  register: result
  ignore_errors: true

- name: List all external repositories
  nutanix.ncp.ntnx_external_repositories_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result
  ignore_errors: true

- name: List external repositories with filter
  nutanix.ncp.ntnx_external_repositories_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    filter: "name eq 'external_repository_ansible'"
  register: result
  ignore_errors: true

- name: List external repositories with limit
  nutanix.ncp.ntnx_external_repositories_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    limit: 1
  register: result
  ignore_errors: true

- name: List all external repositories with fetch_all
  nutanix.ncp.ntnx_external_repositories_info_v2:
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
        - The response from the Nutanix PC external repositories info v4 API.
        - It can be a single external repository if External ID is provided.
        - List of multiple external repositories if External ID is not provided with optional filter or limit.
    returned: always
    type: dict
    sample:
        {
            "ext_id": "24f60873-c073-43ef-63b3-43bc80633327",
            "links": null,
            "location": {
                "addresses": [
                    {
                        "address": {
                            "fqdn": null,
                            "ipv4": {
                                "prefix_length": null,
                                "value": "10.44.76.100"
                            },
                            "ipv6": null
                        },
                        "port": 2049
                    }
                ],
                "export_name": "/export/ansible"
            },
            "name": "external_repository_ansible",
            "owner_ext_id": null,
            "tenant_id": null
        }

changed:
    description: This indicates whether the task resulted in any changes.
    returned: always
    type: bool
    sample: false

error:
    description: This field typically holds information about if the task have errors that occurred during the task execution.
    returned: When an error occurs
    type: str

failed:
    description: This indicates whether the task failed.
    returned: always
    type: bool
    sample: false

ext_id:
    description:
        - The external ID of the external repository when a specific repository is fetched.
    returned: when external ID is provided
    type: str
    sample: "24f60873-c073-43ef-63b3-43bc80633327"

msg:
    description: This indicates the message if any message occurred.
    returned: When there is an error
    type: str
    sample: "Api Exception raised while fetching external repositories info"

total_available_results:
    description: The total number of available external repositories in PC.
    returned: when all external repositories are fetched
    type: int
    sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.multidomain.api_client import (  # noqa: E402
    get_external_repositories_api_instance,
)
from ..module_utils.v4.multidomain.helpers import get_external_repository  # noqa: E402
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


def get_external_repository_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_external_repository(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_external_repositories(module, api_instance, result):
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating external repositories info spec", **result
        )

    try:
        resp = list_entities(
            api_instance.list_external_repositories,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching external repositories info",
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
    api_instance = get_external_repositories_api_instance(module)
    if module.params.get("ext_id"):
        get_external_repository_using_ext_id(module, api_instance, result)
    else:
        get_external_repositories(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
