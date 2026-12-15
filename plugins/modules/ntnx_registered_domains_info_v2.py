#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_registered_domains_info_v2
short_description: Fetch registered domains info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about registered domains in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific registered domain.
    - If C(ext_id) is not provided, list multiple registered domains optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get registered domain by ext_id) -
      Required Roles: Internal Super Admin, Nutanix Central Admin, Nutanix Central User, Super Admin
    - >-
      B(List all the registered domains) -
      Required Roles: Internal Super Admin, Nutanix Central Admin, Nutanix Central User, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=multi_domain_management)"
options:
    ext_id:
        description:
            - External identifier of the registered domain.
            - If provided, the specific registered domain will be fetched.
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
- name: Get registered domain using ext_id
  nutanix.ncp.ntnx_registered_domains_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "89d47c5b-5b3d-4f5d-bbc0-ef205a2ae19e"
  register: result

- name: List all registered domains
  nutanix.ncp.ntnx_registered_domains_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result

- name: List registered domains with filter
  nutanix.ncp.ntnx_registered_domains_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    filter: "name eq 'registered_domain_ansible'"
  register: result

- name: List registered domains with limit
  nutanix.ncp.ntnx_registered_domains_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    limit: 1
  register: result

- name: List all registered domains with fetch_all
  nutanix.ncp.ntnx_registered_domains_info_v2:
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
        - The response from the Nutanix PC registered domains info v4 API.
        - It can be a single registered domain if External ID is provided.
        - List of multiple registered domains if External ID is not provided with optional filter or limit.
    returned: always
    type: dict
    sample:
        {
            "api_credential_status": "VALID",
            "created_by": "admin",
            "credential_issuer": "https://nutanix-central.example.com/issuer",
            "dns_name": "pc.example.com",
            "domain_ext_id": "3cfd93d1-c1f9-4c92-805a-a6d4453b320f",
            "ext_id": "89d47c5b-5b3d-4f5d-bbc0-ef205a2ae19e",
            "fqdn": "pc.example.com",
            "links": null,
            "location_ext_id": "8a114757-9f16-47a2-b172-2626943f7452",
            "name": "registered_domain_ansible",
            "platform_data": null,
            "registered_time": "2027-01-01T00:00:00+00:00",
            "registration_config": null,
            "registration_state": "REGISTERED",
            "tenant_id": null,
            "tunnel": null,
            "type": "PC"
        }

changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: false

ext_id:
    description: External ID of the registered domain.
    returned: when external ID is provided
    type: str
    sample: "89d47c5b-5b3d-4f5d-bbc0-ef205a2ae19e"

total_available_results:
    description: The total number of available registered domains in PC.
    returned: when all registered domains are fetched
    type: int
    sample: 5

msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Api Exception raised while fetching registered domains info"

error:
    description: This field typically holds information about if the task have errors that occurred during the task execution
    returned: when an error occurs
    type: str

failed:
    description: This field typically holds information about if the task have failed
    returned: always
    type: bool
    sample: false
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.multidomain.api_client import (  # noqa: E402
    get_registered_domains_api_instance,
)
from ..module_utils.v4.multidomain.helpers import get_registered_domain  # noqa: E402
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


def get_registered_domain_using_ext_id(module, registered_domains, result):
    ext_id = module.params.get("ext_id")
    resp = get_registered_domain(module, registered_domains, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_registered_domains(module, registered_domains, result):
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating registered domains info spec", **result)

    try:
        resp = list_entities(
            registered_domains.list_registered_domains,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching registered domains info",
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
    registered_domains = get_registered_domains_api_instance(module)
    if module.params.get("ext_id"):
        get_registered_domain_using_ext_id(module, registered_domains, result)
    else:
        get_registered_domains(module, registered_domains, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
